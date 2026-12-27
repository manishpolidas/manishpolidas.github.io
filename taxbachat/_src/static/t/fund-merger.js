/* Mutual fund merger (tools/fund_merger.py): Income-tax Act, 2025, sections 70(1)(zj), (zk), 73(1) Table Sl. No. 8 and 10, 2(101)(c), 76.
   Each old lot x units ratio = new units, with the old cost and date; or, for an equity scheme merged with one that is not, a taxed swap.
   Dates and fund rules from TB.eq (eq-common.js). */
(function () {
  var T = TB.T, Q = TB.eq, M = T.money, SLUG = "mutual-fund-merger-cost-calculator";
  var stop = function (m) { return { empty: true, emptySub: m, n: { st: -1 } }; };
  var num = function (x) { return (Math.round(x * 1000) / 1000).toLocaleString("en-IN", { maximumFractionDigits: 3 }); };
  var per = function (x) { return "₹" + x.toLocaleString("en-IN", { maximumFractionDigits: 4 }); };
  var taxed = function (v) { return v.mt !== "plan" && (v.ot === "eq") !== (v.nt === "eq"); };

  // When a new unit turns long-term: a date, "" for never, null when the Act does not settle it.
  function longFrom(kind, bd, md, carried) {
    if (kind === "debt") return !Q.before(carried ? bd : md, Q.DEBT) ? "" : carried && !Q.before(md, Q.DEBT) ? null : Q.longFrom(bd, 24);
    return Q.longFrom(bd, kind === "other" ? 24 : 12);
  }

  function calc(v) {
    var g = v._given || {}, tx = taxed(v), nt = v.mt === "plan" ? v.ot : v.nt, how = v.how || "nav", notes = [], lots = [], miss = 0, late = 0;
    T.list(v, "lot").forEach(function (r) {
      if (!r.bd && !g["un_" + r._i] && !g["am_" + r._i]) return;
      if (!Q.valid(r.bd) || !(r.un > 0) || !g["am_" + r._i]) { miss++; return; }
      lots.push({ no: r._i, bd: r.bd, u: +r.un, c: Math.max(0, +r.am || 0) });
    });
    if (!Q.valid(v.md)) return stop("Enter the date of the merger.");
    var md = v.md;
    if (!lots.length) return stop("Enter at least one lot: the date you bought it, the units and what you paid.");
    lots = lots.filter(function (l) { if (Q.before(md, l.bd)) { late++; return false; } return true; });
    if (!lots.length) return stop("Enter a lot bought on or before the merger date.");
    lots.sort(function (a, b) { return Q.day(a.bd) - Q.day(b.bd) || a.no - b.no; });
    if (how === "nav" && !(v.ov > 0 && v.nn > 0)) return stop("Enter the NAV of both schemes on the merger date.");
    if (how === "units" && !(v.tu > 0)) return stop("Enter how many new units you got.");
    if (how === "ratio" && !(v.rr > 0)) return stop("Enter how many new units you got for each old unit.");
    if (tx && !(v.nn > 0)) return stop("Enter the NAV of the new scheme on the merger date. This merger is taxed, so that value is needed.");
    if (tx && Q.before(md, Q.NEWRATES)) return stop("Enter a merger date on or after 23 July 2024. This page does not cover the older rates on a taxed merger.");
    var sd = Q.valid(v.sd) ? v.sd : Q.today(), sell = v.nv > 0;
    if (sell && Q.before(sd, md)) return stop("Enter a sale date on or after the merger date.");
    if (sell && Q.before(sd, Q.NEWRATES)) return stop("Enter a sale date on or after 23 July 2024. Today’s rates began that day.");

    var U = Q.sum(lots.map(function (l) { return l.u; })), ratio = how === "nav" ? v.ov / v.nn : how === "units" ? v.tu / U : +v.rr;
    var n = { st: tx ? 0 : 1, ratio: ratio, units: 0, cost: 0, gain: 0, glt: 0, gst: 0, plt: 0, pst: 0, pun: 0, open: 0 };
    lots.forEach(function (l) {
      l.nu = l.u * ratio; l.nc = l.c; l.from = l.bd;
      if (tx) {
        l.val = l.nu * v.nn; l.gain = l.val - l.c; l.f = Q.fund(v.ot, l.bd, md); l.nc = l.val; l.from = md;
        n.gain += l.gain; n[l.f.long ? "glt" : "gst"] += l.gain;
      }
      l.pu = l.nc / l.nu; l.lf = longFrom(nt, l.from, md, !tx);
      if (l.lf === null) n.open++;
      n.units += l.nu; n.cost += l.nc;
      if (sell) {
        l.pg = l.nu * v.nv - l.nc;
        l.pl = l.lf === null ? "pun" : l.lf && !Q.before(sd, l.lf) ? "plt" : "pst";
        n[l.pl] += l.pg;
      }
    });
    n.first = lots[0].lf; n.pu = lots[0].pu;

    var lots_ = lots.length === 1 ? "Your lot keeps its" : "Your " + lots.length + " lots keep their", verdict, sub;
    if (tx) {
      verdict = "This merger is <em>taxed</em>: a " + (n.gain < 0 ? "loss" : "gain") + " of <em>" + M(Math.abs(n.gain)) + "</em>";
      sub = "An equity scheme and one that is not were merged, so the relief in section 70(1)(zj) does not apply. Your new units start afresh on " + Q.words(md) + ".";
    } else {
      verdict = "The merger is <em>not taxed</em>. " + lots_ + " cost and date";
      sub = "You now hold " + num(n.units) + " new units that cost " + M(n.cost) + " in all.";
    }
    var rows = [["New units for each old unit", num(ratio)], ["New units", num(n.units)], [tx ? "Cost of the new units" : "Cost carried over", n.cost]];
    if (tx) rows.push(["Long-term " + (n.glt < 0 ? "loss" : "gain") + " on the merger", n.glt], ["Short-term " + (n.gst < 0 ? "loss" : "gain") + " on the merger", n.gst]);
    if (sell) {
      rows.push(["If you sell on " + Q.words(sd) + ": long-term " + (n.plt < 0 ? "loss" : "gain"), n.plt], ["Short-term " + (n.pst < 0 ? "loss" : "gain"), n.pst]);
      if (n.open) rows.push(["Gain or loss whose type is not settled", n.pun]);
    }

    var when = function (l) { return l.lf === null ? "Not settled" : l.lf ? Q.words(l.lf) : "Never: slab rate"; };
    var head = ["Bought", "Old units", "New units", "Cost", "Cost a new unit", "Held from", "Long-term from"].concat(sell ? ["Gain if sold"] : []);
    var trs = lots.map(function (l) {
      return { cls: "", cells: [Q.words(l.bd), num(l.u), num(l.nu), Math.round(l.nc), per(l.pu), Q.words(l.from), when(l)].concat(sell ? [Math.round(l.pg)] : []) };
    });
    var work = [["New units for each old unit", how === "nav" ? per(+v.ov) + " ÷ " + per(+v.nn) : how === "units" ? num(+v.tu) + " new units ÷ " + num(U) + " old units" : "As you entered", num(ratio)]];
    lots.forEach(function (l) {
      work.push(["Lot of " + Q.words(l.bd), num(l.u) + " × " + num(ratio) + " = " + num(l.nu) + " new units. " + (tx ? "Worth " + M(l.val) + ", less cost " + M(l.c) + ". " + (l.f.long ? "Long-term" : "Short-term") + "."
        : M(l.c) + " ÷ " + num(l.nu) + " = " + per(l.pu) + " a unit."), Math.round(tx ? l.gain : l.c)]);
    });

    if (miss) notes.push(miss + (miss === 1 ? " lot is" : " lots are") + " left out: each needs a date, the units and what you paid.");
    if (late) notes.push(late + (late === 1 ? " lot" : " lots") + " bought after the merger date " + (late === 1 ? "is" : "are") + " left out. Those were bought in the new scheme and need no change.");
    if (how === "units" && (miss || late)) notes.push("The new units you entered are shared over the lots shown only, so check that they belong to these lots.");
    if (n.open) notes.push("Debt fund units acquired from 1 April 2023 are always short-term (section 76). You bought " + (n.open === 1 ? "a lot" : "lots") + " before that date and the merger came after it. The Act does not say which date counts, so ask a chartered accountant before you sell.");
    if (!tx && nt === "eq" && lots.some(function (l) { return Q.before(l.bd, Q.GF); })) notes.push("Equity fund units bought before 1 February 2018 can use their 31 January 2018 value as the cost (section 90(7)). The Act does not say how that works for units got later in a merger, so this page uses what you paid.");
    if (!tx && v.mt !== "plan") notes.push("The Act asks for a merger under SEBI’s mutual fund regulations, and names those of 1996. The fund house’s letter should say the merger is not treated as a transfer.");
    if (tx) notes.push("Taking the merger-day value as the cost of the new units is the usual reading for a swap. The Act has no line for this case.");
    if (tx && v.ot === "eq") notes.push("The special rates for equity funds need securities transaction tax to be paid on the way out. Check with the fund house if it was.");
    if (Q.before(md, "2026-04-01")) notes.push("The merger was before 1 April 2026, when the 2025 Act began. The earlier Act had the same relief in sections 47(xviii) and 47(xix) (now 70(1)(zj) and (zk)).");
    var next = ["Download the list and keep it with the fund house’s merger letter.", "Compare the total cost with your next account statement."];
    if (tx) next.unshift("Report the gain or loss in your return for " + Q.taxYear(md) + ".");
    if (sell && n.pst > 0) {
      var w = lots.filter(function (l) { return l.pl === "pst" && l.lf; });
      if (w.length) next.push("The next lot turns long-term on " + Q.words(w[0].lf) + ".");
    }
    return {
      verdict: verdict, sub: sub, rows: rows, work: work, notes: notes, n: n, table: { head: head, rows: trs },
      next: "<p><b>Next steps</b></p><ul><li>" + next.join("</li><li>") + "</li></ul>",
      text: T.strip(verdict) + ". " + sub,
      csv: [head].concat(lots.map(function (l) { return [l.bd, l.u, Math.round(l.nu * 1000) / 1000, Math.round(l.nc * 100) / 100, Math.round(l.pu * 1e4) / 1e4, l.from, l.lf || when(l)].concat(sell ? [Math.round(l.pg)] : []); }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc, render: function (r, v, ctx) {
    if (!ctx || !ctx.form) return;
    var on = [v.how || "nav", v.mt === "plan" ? "plan" : "scheme", taxed(v) ? "taxed" : ""];
    ctx.form.querySelectorAll(".mm-k").forEach(function (el) {
      el.hidden = !el.getAttribute("data-k").split(" ").some(function (x) { return on.indexOf(x) >= 0; });
    });
  } });
})();
