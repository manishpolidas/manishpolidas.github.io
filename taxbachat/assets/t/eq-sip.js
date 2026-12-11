/* SIP capital gains calculator: instalments as lots, units sold first-in first-out, each lot's own holding
   period, the short and long-term split, and the tax. */
(function () {
  var T = TB.T, Q = TB.eq;
  var NAME = { eq: "equity-oriented fund", debt: "debt fund", etf: "listed ETF", other: "other fund" };

  function stop(msg) { return { empty: true, emptySub: msg }; }

  // Lots from the rows and from pasted lines: date, amount, NAV (or units).
  function readLots(v) {
    var lots = [], notes = [], bad = 0;
    var add = function (dt, am, nv, un, tag) {
      if (!am && nv > 0 && un > 0) am = un * nv;
      var units = un > 0 ? un : nv > 0 ? am / nv : 0;
      if (!dt || !(am > 0) || !(units > 0)) return false;
      lots.push({ dt: dt, am: am, units: units, nv: units ? am / units : 0, tag: tag, k: lots.length });
      return true;
    };
    T.list(v, "i").forEach(function (r, k) {
      var g = function (key) { return !!v._given[key + "_" + r._i]; };
      if (!(r.dt || g("am") || g("nv") || g("un"))) return;
      if (!add(r.dt, r.am, r.nv, r.un, "Row " + (k + 1))) {
        var miss = [];
        if (!r.dt) miss.push("the date");
        if (!(r.am > 0) && !(r.nv > 0 && r.un > 0)) miss.push("the amount");
        if (!(r.nv > 0) && !(r.un > 0)) miss.push("the NAV or the units");
        notes.push("Instalment " + (k + 1) + " is not counted yet: add " + Q.and(miss) + ".");
      }
    });
    String(v.paste || "").split(/\r?\n/).forEach(function (line, k) {
      line = line.trim();
      if (!line) return;
      var p = line.split(/\t|;|\s{2,}|,\s+/.test(line) ? /,\s+|[;\t]|\s{2,}/ : /[,;\t]|\s{2,}/).map(function (x) { return x.trim(); }).filter(Boolean);
      var dt = Q.parseDate(p[0]);
      var am = TB.tax.parse(p[1] || "", { dec: true }), nv = TB.tax.parse(p[2] || "", { dec: true });
      if (!dt || !(am > 0) || !(nv > 0) || !add(dt, am, nv, 0, "Line " + (k + 1))) bad++;
    });
    if (bad) notes.push(bad + (bad === 1 ? " pasted line was" : " pasted lines were") + " skipped: each needs a date, an amount and a NAV, like 2025-01-05, 10000, 100.");
    return { lots: lots, notes: notes };
  }

  TB.tool({
    calc: function (v) {
      var ty = NAME[v.ty] ? v.ty : "eq";
      var rl = readLots(v), lots = rl.lots, notes = rl.notes;
      if (!lots.length) return stop(notes.length ? notes[0] : "Add your instalments: the date, the amount and the NAV for each, or paste them.");
      if (!v.rd) return stop("Add the date you redeemed.");
      var rn = v.rn || 0;
      if (!(rn > 0)) return stop("Add the NAV on the day you redeemed.");
      var R = v.rm === "amount" ? (v.rq || 0) / rn : (v.rq || 0);
      if (!(R > 0)) return stop(v.rm === "amount" ? "Add the amount you redeemed." : "Add the number of units you redeemed.");
      if (Q.before(v.rd, Q.NEWRATES)) return stop("The redemption is before 23 July 2024, when today’s capital gains rates began. This calculator covers redemptions on or after that date.");

      lots.sort(function (a, b) { return Q.day(a.dt) - Q.day(b.dt) || a.k - b.k; });
      var avail = lots.filter(function (l) { return !Q.before(v.rd, l.dt); }), later = lots.length - avail.length;
      if (!avail.length) return stop("Every instalment is dated after the redemption. Check the dates.");
      var held = Q.sum(avail.map(function (l) { return l.units; }));
      if (R > held + 1e-6) return stop("You redeem " + +R.toFixed(3) + " units but the instalments dated on or before the redemption add up to " + +held.toFixed(3) + ". Add the missing instalments or lower the units.");

      var year = Q.yearOf(v.rd), beyond = Q.taxYear(v.rd) !== year;
      var left = R, used = [], g = { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 }, stGain = 0, ltGain = 0, stUnits = 0, ltUnits = 0;
      for (var i = 0; i < avail.length && left > 1e-9; i++) {
        var l = avail[i], u = Math.min(l.units, left);
        left -= u;
        var f = Q.fund(ty, l.dt, v.rd), S = u * rn, X = (v.rx || 0) * u / R, B = l.am * u / l.units, cost = B, gf = false;
        if (ty === "eq" && Q.before(l.dt, Q.GF) && v.n18 > 0) { cost = Q.floorCost(B, u * v.n18, S); gf = cost !== B; }
        var gain = S - X - cost;
        g[f.bucket] += gain;
        if (f.long) { ltGain += gain; ltUnits += u; } else { stGain += gain; stUnits += u; }
        used.push({ l: l, u: u, S: S, X: X, B: B, cost: cost, gf: gf, gain: gain, f: f, held: Q.held(l.dt, v.rd), left: l.units - u });
      }
      var gain = stGain + ltGain;
      var rest = Q.rest(v);
      var d = Q.delta(v, rest, Q.plus(rest, g), year);
      var free = Math.min(d.n1.b.lt112a, Q.EXEMPT), cf = d.n1.cfST + d.n1.cfLT;

      var hl = Q.headline(d, gain, "redemptions"), sub = hl.sub;
      sub.unshift("Your " + +R.toFixed(3) + " units come from " + used.length + (used.length === 1 ? " instalment" : " instalments") + ": " + +ltUnits.toFixed(3) + " long-term and " + +stUnits.toFixed(3) + " short-term.");
      if (beyond) sub.push("This redemption falls after tax year " + year + "; the figures use the " + year + " slabs.");

      var table = { head: ["Instalment", "Units sold", "Held", "Taxed as", "Cost", "Value", "Gain or loss"],
        rows: used.map(function (x) { return [Q.words(x.l.dt), +x.u.toFixed(3) + "", x.held, x.f.label, x.cost, x.S - x.X, x.gain]; }),
        foot: ["Total", +R.toFixed(3) + "", "", "", Q.sum(used.map(function (x) { return x.cost; })), Q.sum(used.map(function (x) { return x.S - x.X; })), gain] };

      // what is left, and when the oldest remaining units turn long-term
      var remain = [], units = 0, cost = 0;
      var last = used[used.length - 1];
      avail.forEach(function (l) {
        var u = l.units;
        if (last && l === last.l) u = last.left;
        else if (used.some(function (x) { return x.l === l; })) u = 0;
        if (u > 1e-9) { remain.push({ l: l, u: u }); units += u; cost += l.am * u / l.units; }
      });
      lots.slice(avail.length).forEach(function (l) { units += l.units; cost += l.am; remain.push({ l: l, u: l.units }); });
      var hint = [];
      var firstShort = remain.filter(function (x) { return !Q.isLong(x.l.dt, v.rd, ty === "eq" || ty === "etf" ? 12 : 24) && !(ty === "debt" && !Q.before(x.l.dt, Q.DEBT)); })[0];
      if (firstShort && ty !== "debt") hint.push("<b>Next time:</b> the oldest units you would still hold are from " + Q.words(firstShort.l.dt) + ". They turn long-term after " + Q.words(Q.longFrom(firstShort.l.dt, ty === "eq" || ty === "etf" ? 12 : 24)) + ".");
      if (ty === "debt" && used.some(function (x) { return !Q.before(x.l.dt, Q.DEBT); })) hint.push("<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you held them, so the holding period makes no difference to them (section 76 of the Income-tax Act, 2025).");
      if (ty === "eq" && used.some(function (x) { return Q.before(x.l.dt, Q.GF); }) && !(v.n18 > 0)) hint.push("<b>Some instalments are from before 1 February 2018.</b> Add the NAV on 31 January 2018 and your cost may rise, which cuts the gain.");
      if (later) hint.push(later + (later === 1 ? " instalment is" : " instalments are") + " dated after the redemption and left out of the matching.");
      notes.forEach(function (x) { hint.push(x); });

      var rows = Q.typeRows(d, { st111a: "Short-term gains, equity fund (20%)", stSlab: "Slab rate", lt112a: "Long-term gains, equity fund", lt112: "Long-term gains (12.5%)" });
      rows.unshift(["Short-term gain or loss", stGain], ["Long-term gain or loss", ltGain]);
      rows.splice(rows.length - 3, 0, ["Left in your folio", +units.toFixed(3) + " units"], ["What those units cost you", cost]);

      var work = [["Units sold", "First in, first out: oldest instalments go first (section 67(7) of the Income-tax Act, 2025). " + +R.toFixed(3) + " units at " + T.money(rn) + " = " + T.money(R * rn), R * rn]];
      used.forEach(function (x) {
        work.push(["Instalment of " + Q.words(x.l.dt), +x.u.toFixed(3) + " of " + +x.l.units.toFixed(3) + " units: value " + T.money(x.S) + (x.X ? ", less " + T.money(x.X) + " exit load" : "") +
          ", cost " + T.money(x.cost) + (x.gf ? " (raised for 31 January 2018)" : "") + ". Held " + x.held + ": " + x.f.label.toLowerCase() + ".", x.gain]);
      });
      work = work.concat(Q.workTail(d));

      var csv = [["Instalment", "Units sold", "Held", "Taxed as", "Cost", "Value less exit load", "Gain or loss"]].concat(used.map(function (x) {
        return [x.l.dt, +x.u.toFixed(3), x.held, x.f.label, Math.round(x.cost), Math.round(x.S - x.X), Math.round(x.gain)];
      }), [["Extra tax", "", "", "", "", "", Math.round(d.extra)]]);

      return {
        verdict: hl.verdict, sub: sub.join(" "), table: table, rows: rows, hint: hint.join("<br>"), work: work, csv: csv,
        notes: ["Units are matched first in, first out, as fund houses report them in capital gains statements. Check the result against your statement from the registrar (CAMS or KFintech) or your platform."],
        n: { gain: gain, stGain: stGain, ltGain: ltGain, tax: d.extra, units: R, left: units, lots: used.length, free: free, cf: cf,
          st111a: d.n1.b.st111a, stSlab: d.n1.b.stSlab, lt112a: d.n1.b.lt112a, lt112: d.n1.b.lt112 },
        share: "Tax on my SIP redemption for " + year + ": " + T.money(d.extra) + " on a gain of " + T.money(gain) + "."
      };
    }
  });
})();
