/* Demat FIFO lot picker (tools/demat_lots.py). Section 67(7) of the Income-tax Act, 2025 (old 45(2A)): shares held in demat are matched
   first in, first out. Takes one company's lots, uses up the oldest in the account sold from, and taxes the gain through
   TB.eq (eq-common.js). Also: the same sale from another demat, and the same sale once every lot used is long-term. */
(function () {
  var T = TB.T, Q = TB.eq, M = T.money, SLUG = "demat-fifo-lot-picker";
  var stop = function (m) { return { empty: true, emptySub: m, n: { tax: 0 } }; };
  var num = function (x) { return String(Math.round(x * 1000) / 1000); };
  var sh = function (x) { return num(x) + (Math.abs(x - 1) < 1e-9 ? " share" : " shares"); };

  // Lots of one account bought by the sale date, oldest first, and how much of each a sale of q shares takes.
  function pick(lots, acc, date, q) {
    var left = q, l = lots.filter(function (x) { return x.ac === acc && !Q.before(date, x.bd); })
      .sort(function (x, y) { return Q.day(x.bd) - Q.day(y.bd) || x.no - y.no; })
      .map(function (x) { var t = Math.min(left, x.q); left = Math.max(0, left - t); return { l: x, take: t, rest: x.q - t }; });
    return { rows: l, short: left > 1e-9 ? left : 0, have: Q.sum(l.map(function (r) { return r.l.q; })) };
  }

  function calc(v) {
    var g = v._given || {}, un = v.ty === "unlisted", months = un ? 24 : 12, notes = [], lots = [], miss = 0;
    T.list(v, "lot").forEach(function (r) {
      var has = Q.valid(r.bd), c = g["bp_" + r._i];
      if (!r.bd && !g["qt_" + r._i] && !c) return;
      if (!has || !(r.qt > 0) || !c) { miss++; return; }
      lots.push({ no: r._i, bd: r.bd, q: +r.qt, p: Math.max(0, +r.bp || 0), fm: r.fm > 0 ? +r.fm : 0, ac: r.ac || "A" });
    });
    if (!lots.length) return stop("Enter at least one lot: the date you bought it, the number of shares and the cost a share.");
    if (!(v.sq > 0)) return stop("Enter how many shares you want to sell.");
    if (!g.sp) return stop("Enter the sale price a share.");
    var sd = Q.valid(v.sd) ? v.sd : Q.today(), acc = v.sa || "A", X = Q.pos(v.sc);
    if (Q.before(sd, Q.NEWRATES)) return stop("Enter a sale date on or after 23 July 2024. Today’s rates began that day.");
    if (miss) notes.push(miss + (miss === 1 ? " lot is" : " lots are") + " left out: each needs a date, a number of shares and a cost.");

    // The gain on each lot used, on a given day, and the tax it adds.
    function value(pk, date) {
      var b = { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 }, rows = pk.rows.filter(function (r) { return r.take > 0; }).map(function (r) {
        var S = r.take * v.sp, B = r.take * r.l.p, cost = B, old = !un && Q.before(r.l.bd, Q.GF), long = Q.isLong(r.l.bd, date, months);
        if (old && r.l.fm) cost = Q.floorCost(B, r.take * r.l.fm, S);
        var gain = S - X * r.take / v.sq - cost, k = un ? (long ? "lt112" : "stSlab") : long ? "lt112a" : "st111a";
        b[k] += gain;
        return { r: r, long: long, gain: gain, cost: cost, up: cost > B, old: old && !r.l.fm };
      });
      var year = Q.yearOf(date), rest = Q.rest(v);
      return { rows: rows, b: b, year: year, d: Q.delta(v, rest, Q.plus(rest, b), year), lt: b.lt112a + b.lt112, st: b.st111a + b.stSlab,
        lq: Q.sum(rows.map(function (x) { return x.long ? x.r.take : 0; })), gain: Q.sum(rows.map(function (x) { return x.gain; })) };
    }

    var pk = pick(lots, acc, sd, v.sq);
    if (pk.short) return stop("Enter " + (pk.have ? "a sale of " + sh(pk.have) + " or fewer, or add more lots: that is all you held" : "a lot for Demat " + acc + ": you held no shares") + " in Demat " + acc + " on " + Q.words(sd) + ".");
    var R = value(pk, sd), tax = R.d.extra, sq = v.sq - R.lq, n = { tax: tax, gain: R.gain, lt: R.lt, st: R.st, lq: R.lq, sq: sq, lots: R.rows.length, wait: -1, free: 0 };

    // Shares that can go before the first short-term lot is reached, and the next lot left to turn long-term.
    var run = true;
    pk.rows.forEach(function (r) { if (run && Q.isLong(r.l.bd, sd, months)) n.free += r.l.q; else run = false; });
    var nextLot = pk.rows.filter(function (r) { return r.rest > 1e-9 && !Q.isLong(r.l.bd, sd, months); })[0];
    var last = R.rows[R.rows.length - 1].r.l, waitOn = sq > 1e-9 ? Q.longFrom(last.bd, months) : "";

    var verdict = R.lq > 1e-9 && sq > 1e-9 ? "<em>" + num(R.lq) + " long-term</em> and <em>" + num(sq) + " short-term</em> shares go"
      : "All " + sh(v.sq) + " that go are <em>" + (sq > 1e-9 ? "short-term" : "long-term") + "</em>";
    var sub = R.gain < 0 ? "Together they make a loss of " + M(-R.gain) + "." : tax > 0 ? "The sale adds about " + M(tax) + " of tax on a gain of " + M(R.gain) + "." : "The gain is " + M(R.gain) + ", and it adds no tax.";
    if (waitOn) sub += " Every share in this sale is long-term from " + Q.words(waitOn) + ".";

    var rows = [["Long-term " + (R.lt < 0 ? "loss" : "gain"), R.lt], ["Short-term " + (R.st < 0 ? "loss" : "gain"), R.st], ["Extra tax", tax]];
    if (waitOn) {
      if (Q.taxYear(waitOn) === Q.taxYear(sd)) {
        n.wait = value(pk, waitOn).d.extra;
        rows.push(["Extra tax if sold on " + Q.words(waitOn) + " at the same price", n.wait]);
        if (n.wait < tax - 0.5) notes.push("Waiting saves tax only if the price holds. A fall of about " + M((tax - n.wait) / v.sq) + " a share would wipe out the saving.");
      } else notes.push(Q.words(waitOn) + " falls in the next tax year, which has its own tax-free amount and rates, so the tax for that day is not shown.");
    }
    rows.push(["Shares you can sell before a short-term lot is reached", num(n.free)]);
    if (nextLot) { n.next = Q.longFrom(nextLot.l.bd, months); rows.push(["Next lot left to turn long-term", sh(nextLot.rest) + " on " + Q.words(n.next)]); }
    ["A", "B", "C"].forEach(function (k) {
      if (k === acc || !lots.some(function (l) { return l.ac === k; })) return;
      var o = pick(lots, k, sd, v.sq);
      if (o.short) { notes.push("Demat " + k + " held only " + sh(o.have) + " on that day, so the same sale can’t come from there."); return; }
      n["tax" + k] = value(o, sd).d.extra;
      rows.push(["Extra tax if sold from Demat " + k, n["tax" + k]]);
    });
    if (lots.some(function (l) { return l.ac === acc && Q.before(sd, l.bd); })) notes.push("Lots bought after " + Q.words(sd) + " are not used.");
    if (lots.some(function (l) { return l.ac !== acc; })) notes.push("Each demat account is matched on its own, as brokers usually do. The Act does not spell this out.");
    R.rows.forEach(function (x) {
      if (x.old) notes.push("The lot of " + Q.words(x.r.l.bd) + " was bought before 1 February 2018. Add its 31 January 2018 price: the cost may rise and the gain fall.");
      if (x.up) notes.push("The cost of the lot of " + Q.words(x.r.l.bd) + " is raised to " + M(x.cost) + " by the 31 January 2018 price (section 90(7)).");
      if (x.r.l.bd === sd) notes.push("Shares bought and sold on the same day are usually an intraday trade, taxed as business income. Leave them out here.");
    });
    if (un) notes.push("If you sell unlisted shares below their fair market value, that value can count as the price (section 79).");
    if (Q.taxYear(sd) !== R.year) notes.push("The sale date is outside the tax years on this site, so the figures use " + R.year + " rates.");
    if (R.d.n1.cfST + R.d.n1.cfLT > 0) notes.push("A loss that is left carries forward for 8 years if you file your return on time.");

    var used = {};
    R.rows.forEach(function (x) { used[x.r.l.no] = x; });
    var trs = pk.rows.map(function (r) {
      var x = used[r.l.no], L = Q.isLong(r.l.bd, sd, months);
      return { cls: x ? "hi" : "", cells: [Q.words(r.l.bd), num(r.l.q), num(r.take), num(r.rest), L ? "Long-term" : "Short-term until " + Q.words(Q.addMonths(r.l.bd, months)), x ? x.gain : "Not sold"] };
    });
    var work = R.rows.map(function (x) {
      return ["Lot of " + Q.words(x.r.l.bd), num(x.r.take) + " × " + M(v.sp) + (X ? ", less " + M(X * x.r.take / v.sq) + " charges" : "") + ", less cost " + M(x.cost) + ". Held " + Q.held(x.r.l.bd, sd) + ": " + (x.long ? "long-term" : "short-term") + ".", x.gain];
    }).concat(Q.workTail(R.d));
    var steps = ["Match this with your broker’s tax statement for the year before you file."];
    if (n.wait >= 0 && n.wait < tax - 0.5) steps.unshift("If you can wait, sell the short-term shares on or after " + Q.words(waitOn) + ".");
    else if (n.free > 1e-9 && sq > 1e-9) steps.unshift("To stay long-term, sell " + sh(n.free) + " or fewer for now.");
    if (tax > 0) steps.push('<a href="../capital-gain-advance-tax-catchup/">See the date to pay advance tax on this gain</a>');
    return {
      verdict: verdict, sub: sub, rows: rows, work: work, notes: notes, n: n,
      table: { head: ["Bought", "Shares", "Sold now", "Left", "On the sale date", "Gain or loss"], rows: trs },
      next: "<p><b>Next steps</b></p><ul><li>" + steps.join("</li><li>") + "</li></ul>",
      text: T.strip(verdict) + ". Extra tax about " + M(tax) + ".",
      csv: [["Bought", "Shares", "Sold now", "Left", "On the sale date", "Gain or loss"]].concat(trs.map(function (t) { return t.cells.map(function (c) { return typeof c === "number" ? Math.round(c) : c; }); }), [["Extra tax", "", "", "", "", Math.round(tax)]])
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
