/* Co-owned property sale splitter: one sale, owner by owner. No tax or TDS sums of its own: for each owner it calls the
   calculators of four other pages, whose scripts this page loads (see tools/co_owned_sale.py), on that owner's share:
     TB.calc["property-capital-gains-calculator"]   the gain and the tax, with the 23 July 2024 indexation choice
     TB.calc["capital-gains-exemption-calculator"]  the tax left after the owner's own new house or 54EC bonds
     TB.calc["property-purchase-tds-calculator"]    the 1% TDS and the ₹50 lakh test, on the whole price (Note 1)
     TB.calc["nri-property-tds-calculator"]         the TDS on a non-resident owner's share
   The split itself: every amount of the property (price, stamp duty value, cost, 2001 values, improvements, selling
   costs) times the owner's share. */
(function () {
  var T = TB.T, P = TB.prop, M = T.money;
  var SALE = "property-capital-gains-calculator", EX = "capital-gains-exemption-calculator",
    TDSR = "property-purchase-tds-calculator", TDSN = "nri-property-tds-calculator";
  var pos = function (x) { return Math.max(0, +x || 0); };
  var link = function (slug, text) { return P.link(slug, text); };
  var pc = function (w) { return (Math.round(w * 10000) / 100) + "%"; };

  function copy(v, extra) {
    var o = {}, k;
    for (k in v) o[k] = v[k];
    o._given = {};
    for (k in (v._given || {})) o._given[k] = v._given[k];
    for (k in extra) { o[k] = extra[k]; o._given[k] = extra[k] !== "" && extra[k] != null; }
    return o;
  }

  // The owner's view of the form: every amount of the property times the share, and the owner's own income and regime.
  function ownerV(v, o, w, cost) {
    var x = { pcost: pos(v.pcost) * w, sprice: pos(v.sprice) * w, stamp: pos(v.stamp) * w, fmv01: pos(v.fmv01) * w,
      stamp01: pos(v.stamp01) * w, tcost: cost * w, tds: 0, res: o.ores === "nr" ? "nr" : "res",
      regime: o.oreg === "old" ? "old" : "new", salary: pos(o.osal), other: pos(o.ooth), ded: 0, age: 0 };
    T.list(v, "imp").forEach(function (r) { x["impa_" + r._i] = pos(r.impa) * w; });
    return copy(v, x);
  }

  // The exemption page's answer for one way of taxing the gain ("flat" or "idx").
  function exempt(vo, o, gain, rate, net) {
    return TB.calc[EX](copy(vo, { gain: gain, rate: rate, asset: vo.asset === "land" ? "land" : "house", net: net,
      newhouse: pos(o.ohouse), bonds: pos(o.obonds), cgas: 0, owned: o.oown ? "2" : "0", two: false }));
  }

  function calc(v) {
    var owners = T.list(v, "ow");
    // With shares entered, a row left at 0% is not a seller.
    if (owners.some(function (o) { return pos(o.osh) > 0; })) owners = owners.filter(function (o) { return pos(o.osh) > 0; });
    if (owners.length < 2) return { empty: true, emptySub: "Add at least two owners. For a property you own alone, use the " + link("home-sale-net-proceeds-calculator", "home sale net proceeds calculator") + "." };
    var given = owners.filter(function (o) { return pos(o.osh) > 0; }).length, tot = owners.reduce(function (s, o) { return s + pos(o.osh); }, 0);
    var equal = given === 0;
    if (!equal && Math.abs(tot - 100) > 0.01)
      return { empty: true, emptySub: "The shares add up to " + (Math.round(tot * 100) / 100) + "%. Make them add up to 100%, or leave every share blank for equal shares." };
    var W = owners.map(function (o) { return equal ? 1 / owners.length : pos(o.osh) / 100; });

    var price = pos(v.sprice), stamp = pos(v.stamp), cost = pos(v.scost);
    var anyNr = owners.some(function (o) { return o.ores === "nr"; }), anyRes = owners.some(function (o) { return o.ores !== "nr"; });

    // The resident sellers' TDS: one test on the whole price and stamp duty value (Note 1), then split by share.
    var tr = anyRes && price ? TB.calc[TDSR]({ price: price, sdv: stamp, land: "bld", res: "res", basis: "high", _given: {} }) : null;
    var resApplies = !!(tr && !tr.empty && tr.n.applies), resBase = resApplies ? tr.n.base : 0, resRate = resApplies ? tr.n.rate : 0;

    var per = [], first = null;
    for (var k = 0; k < owners.length; k++) {
      var o = owners[k], w = W[k], vo = ownerV(v, o, w, cost);
      var s = TB.calc[SALE](vo);
      if (!s || s.empty) {
        first = s && s.emptySub ? s.emptySub.replace(/ to see the tax\.$/, " to see the split.") : "Enter the purchase and sale details to see the split.";
        break;
      }
      var lt = s.n.lt === 1, nr = o.ores === "nr";
      var taxNoEx = pos(s.n.tax), tax = taxNoEx, ex = null, inv = pos(o.ohouse) + pos(o.obonds);
      var net0 = pos(s.n.consideration) - cost * w;
      if (inv && lt && s.n.gain > 0) {
        ex = exempt(vo, o, s.n.gain, "flat", net0);
        if (s.n.taxIdx != null && s.n.gainIdx > 0) {
          var ei = exempt(vo, o, s.n.gainIdx, "idx", net0);
          if (!ei.empty && (ex.empty || ei.n.tax < ex.n.tax)) ex = ei;
        }
        if (ex.empty) ex = null;
        else tax = Math.min(taxNoEx, pos(ex.n.tax));
      }
      var tds = 0;
      if (nr) {
        var tn = TB.calc[TDSN]({ price: price * w, term: lt ? "lt" : "st", sreg: o.oreg === "old" ? "old" : "new", sdv: stamp * w, pd: v.sdate, buyer: "ind", _given: {} });
        tds = tn && !tn.empty ? pos(tn.n.tds) : 0;
      } else if (resApplies) {
        tds = Math.min(Math.round(resBase * w * resRate), Math.round(price * w));
      }
      var gainShown = ex && ex.n ? pos(ex.n.gain) : s.n.method === "idx" ? pos(s.n.gainIdx) : s.n.gain;
      per.push({ i: k + 1, w: w, nr: nr, lt: lt, s: s, ex: ex, gain: gainShown, exempt: ex && tax < taxNoEx ? pos(ex.n.exempt) : 0,
        taxNoEx: taxNoEx, tax: tax, tds: tds, due: tax - tds, price: price * w, inv: inv });
    }
    if (first) return { empty: true, emptySub: first };

    var sum = function (key) { return per.reduce(function (a, p) { return a + p[key]; }, 0); };
    var totTax = sum("tax"), totTds = sum("tds"), totDue = totTax - totTds;

    // ---- The owner-by-owner table.
    var head = ["", "Share", "Share of the price", "Gain", "Exempt", "Tax, with cess", "Buyer’s TDS", "Left to pay"];
    var rowsT = per.map(function (p) {
      return { cells: ["Owner " + p.i + (p.nr ? " (non-resident)" : ""), pc(p.w), Math.round(p.price),
        p.gain < 0 ? "Loss " + M(-p.gain) : Math.round(p.gain), p.exempt, p.tax, p.tds,
        p.due >= 0 ? p.due : "Refund " + M(-p.due)] };
    });
    var foot = ["All owners", "100%", price, "", sum("exempt"), totTax, totTds, totDue >= 0 ? totDue : "Net refund " + M(-totDue)];

    var rows = [["Sale price, whole property", price]];
    if (stamp > price) rows.push(["Stamp duty value", stamp]);
    rows.push(["Tax on the sale, all owners", totTax]);
    rows.push(["Buyer’s TDS, all owners", totTds]);
    rows.push(totDue >= 0 ? ["Left to pay after TDS, all owners", totDue] : ["Refund after TDS, all owners", -totDue]);

    // ---- How it was worked out.
    var work = [["Split", (equal ? "Equal shares, " + owners.length + " owners" : "Shares as entered") + ": price, stamp duty value, cost, improvements and selling costs each times the share", price]];
    if (anyRes) work.push(["TDS test (resident owners)", resApplies ? "The whole price or stamp duty value is ₹50 lakh or more (Note 1: what all buyers pay all sellers), so 1% of the higher on each resident’s share" : "The whole price and stamp duty value are both under ₹50 lakh: no TDS for resident owners", resBase || Math.max(price, stamp)]);
    per.forEach(function (p) {
      var who = "Owner " + p.i;
      work.push([who + ": gain", (p.lt ? "Long-term" : "Short-term") + (p.s.n.method === "idx" ? ", with indexation (the lower tax)" : p.lt ? ", 12.5% without indexation" + (p.s.n.taxIdx != null ? " (the lower tax)" : "") : ", at slab rates") + ", on a " + pc(p.w) + " share", Math.round(p.gain)]);
      if (p.exempt) work.push([who + ": exemption", (p.ex.n.e54 ? "Section 54 (now 82), a new house" : p.ex.n.e54f ? "Section 54F (now 86), a new house" : "") + (p.ex.n.e54ec ? ((p.ex.n.e54 || p.ex.n.e54f) ? ", and " : "") + "54EC (now 85) bonds" : ""), -p.exempt]);
      work.push([who + ": tax", "Extra tax on their own income with the gain, with cess", p.tax]);
      work.push([who + ": buyer’s TDS", p.nr ? "Section 195 (now 393(2)) on their share of the price, from the NRI property TDS calculator" : resApplies ? "1% of their share of the " + (stamp > price ? "stamp duty value" : "price") : "None", p.tds]);
    });

    // ---- Notes.
    var notes = [];
    // A resident's share that would pass no TDS test on its own: the same TDS page, asked about the share alone.
    var alone = function (p) { var t = TB.calc[TDSR]({ price: p.price, sdv: stamp * p.w, land: "bld", res: "res", basis: "high", _given: {} }); return !(t && !t.empty && t.n.applies); };
    if (resApplies && per.some(function (p) { return !p.nr && alone(p); }))
      notes.push("<b>A share under ₹50 lakh still has TDS.</b> The limit is tested on what all the buyers pay all the sellers together (Note 1 to section 393(1) Table item 3), so the buyer deducts 1% from every resident owner’s share.");
    if (anyNr && anyRes) notes.push("<b>A mixed sale.</b> The non-resident owner’s share has TDS at the capital gains rate (section 195, now 393(2)); the resident owners’ 1% test is made here on the whole price. How the ₹50 lakh test counts a non-resident’s share is not spelt out in Note 1: check with a chartered accountant.");
    if (anyNr) notes.push("A non-resident owner can apply for a lower deduction certificate (Form 128) before the sale: see the " + link(TDSN, "NRI property TDS calculator") + ". Non-residents get no indexation choice.");
    per.forEach(function (p) {
      if (p.inv && !p.lt) notes.push("Owner " + p.i + "’s reinvestment doesn’t cut the tax: the gain is short-term (held 24 months or less).");
    });
    if (v.asset === "land" && per.some(function (p) { return p.inv; })) notes.push("For a plot, section 54F (now 86) needs the net sale price to be invested: each owner’s share of it is the price share less their share of the selling costs.");
    if (equal) notes.push("No shares entered, so each owner is taken to own an equal share. Use the shares in the deed if it names them.");
    notes.push("Each owner’s gain is their share of the whole. Section 24 of the Income-tax Act, 2025 says co-owners with definite shares are taxed separately, not as a group, for rent; splitting the gain the same way is our reading. If one owner paid for another’s share, clubbing can apply: see the " + link("whose-income-is-it-clubbing-checker", "clubbing checker") + ".");
    notes.push("The buyer deposits the 1% TDS with Form 141 (rule 218(5)(b)) within 30 days from the end of the month of the sale. Whether that is one Form 141 for each buyer and seller pair is not in the rule: check on the e-filing portal.");
    notes.push("Every tax and TDS figure is from the " + link(SALE, "property capital gains calculator") + ", the " + link(EX, "capital gains exemption calculator") + " and the TDS calculators, run once per owner. Information, not advice.");

    var verdict = "Tax on the sale, all owners: <em>" + M(totTax) + "</em>";
    var sub = per.map(function (p) { return "Owner " + p.i + " " + M(p.tax); }).join(", ") + ". The buyer deducts " + M(totTds) + " TDS in all" + (totTds ? ", on each owner’s PAN." : ".");

    var csv = [head.map(function (h) { return h || "Owner"; })].concat(rowsT.map(function (r) { return r.cells.map(function (c) { return typeof c === "number" ? c : T.strip(String(c)); }); }))
      .concat([foot.map(function (c) { return typeof c === "number" ? c : String(c); })]);

    var n = { owners: per.length, tax: totTax, tds: totTds, due: totDue, tdsApplies: resApplies ? 1 : 0, exempt: sum("exempt") };
    per.forEach(function (p) {
      n["o" + p.i + "_gain"] = Math.round(p.gain); n["o" + p.i + "_tax"] = p.tax; n["o" + p.i + "_tds"] = p.tds;
      n["o" + p.i + "_exempt"] = p.exempt; n["o" + p.i + "_due"] = p.due; n["o" + p.i + "_lt"] = p.lt ? 1 : 0;
      n["o" + p.i + "_taxNoEx"] = p.taxNoEx; n["o" + p.i + "_price"] = Math.round(p.price);
    });

    return {
      verdict: verdict,
      sub: sub,
      rows: rows,
      table: { head: head, rows: rowsT, foot: foot },
      work: work,
      notes: notes,
      csv: csv,
      n: n,
      share: "Our co-owned property sale: tax " + M(totTax) + " across " + per.length + " owners.",
      text: "Co-owned property sale: " + per.map(function (p) { return "owner " + p.i + " (" + pc(p.w) + ") tax " + M(p.tax) + ", TDS " + M(p.tds); }).join("; ") + "."
    };
  }

  TB.tool({ calc: calc });
})();
