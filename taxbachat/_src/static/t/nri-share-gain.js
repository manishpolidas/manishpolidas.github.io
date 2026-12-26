/* NRI gain on Indian shares in foreign currency (tools/nri_share_gain.py, English only). Income-tax Act, 2025,
   section 72(6): a non-resident's gain on shares in or debentures of an Indian company (other than equity shares
   referred to in section 198) is worked out by converting the cost, the costs of the transfer and the sale price into
   the foreign currency first used to buy them, and the gain is converted back into rupees. Rates: Income-tax Rules,
   2026, Rule 52 Table: cost at the average of SBI's TT buying and selling rates on the date of acquisition (item 1);
   costs of the transfer and the sale price at that average on the date of transfer (items 2, 3); the gain at the TT
   buying rate on the date of transfer (item 4). Left out: long-term STT-paid listed equity (section 198), long-term
   unlisted shares (section 197(4)), unlisted debentures and bonds and market linked debentures (section 76, always
   short-term, in rupees). Short-term: held not more than 24 months, 12 for a listed security (section 2(101)).
   The rates on the gain come from static/tax.js (TB.tax.SPECIAL). TB.nsg.compute(v) is pure. */
(function () {
  var T = TB.T, money = T.money;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var RATE = {};
  TB.tax.SPECIAL.forEach(function (s) { RATE[s.key] = s.rate; });
  var EX = TB.tax.L.ltcgExempt;
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 1950 && +m[1] <= 2200;
  };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  // The date n months after iso, on the same day or the month's last day if it has fewer days.
  var addMonths = function (iso, n) {
    var m = iso.split("-"), y = +m[0], mo = +m[1] - 1 + n, d = +m[2];
    y += Math.floor(mo / 12); mo = ((mo % 12) + 12) % 12;
    var last = new Date(Date.UTC(y, mo + 1, 0)).getUTCDate();
    return y + "-" + p2(mo + 1) + "-" + p2(Math.min(d, last));
  };
  var pos = function (x) { return typeof x === "number" && isFinite(x) && x > 0 ? x : 0; };
  var fc = function (x) {
    var s = Math.abs(x).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    return (x < 0 && s !== "0.00" ? "−" : "") + s;
  };
  var per = function (x) { return "₹" + x.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 4 }); };
  var pc = function (r) { return Math.round(r * 1000) / 10 + "%"; };
  var tyOf = function (iso) { var m = iso.split("-"), y = +m[1] >= 4 ? +m[0] : +m[0] - 1; return y + "-" + p2((y + 1) % 100); };

  var KIND = {
    eq: "Listed equity shares, STT paid on the sale",
    lst: "Listed debentures, or listed shares sold without STT",
    unl: "Unlisted shares",
    deb: "Unlisted debentures or bonds, or market linked debentures"
  };

  var SHORT = { eq: "Listed equity", lst: "Listed, no STT", unl: "Unlisted shares", deb: "Unlisted debentures" };

  // The matching fields of the NRI tax on shares and mutual funds calculator (tools/nri_share_fund.py).
  var FLD = { st: "Short-term gains: listed shares and equity funds", lt: "Long-term gains: listed shares and equity funds",
    lto: "Other long-term gains", sts: "Short-term gains taxed at slab rates" };

  // How the gain is worked out and taxed: method "fc" (section 72(6)) or "inr"; why; rate text; field on the NRI tax page.
  function rule(kind, lt) {
    if (kind === "deb") return { m: "inr", why: "section 76: unlisted debentures and bonds and market linked debentures are always short-term and worked out in rupees", rate: "Slab rates", sec: "76", fld: "sts" };
    if (kind === "eq" && lt) return { m: "inr", why: "section 198: long-term gains on listed equity shares with STT paid when bought and sold are outside section 72(6)", rate: pc(RATE.ltcg112a) + " over " + T.lakh(EX), sec: "198", fld: "lt" };
    if (kind === "unl" && lt) return { m: "inr", why: "section 197(4): a non-resident’s long-term gain on unlisted shares is worked out without section 72(6)", rate: pc(RATE.ltcg112), sec: "197", fld: "lto" };
    if (kind === "eq") return { m: "fc", rate: pc(RATE.stcg111a), sec: "196", fld: "st" };
    if (lt) return { m: "fc", rate: pc(RATE.ltcg112), sec: "197", fld: "lto" };
    return { m: "fc", rate: "Slab rates", sec: "", fld: "sts" };
  }

  function compute(v) {
    var kind = KIND[v.kind] ? v.kind : "lst";
    if (!valid(v.bdt) || !valid(v.sdt)) return { err: "dates" };
    if (v.sdt < v.bdt) return { err: "order" };
    var months = kind === "unl" || kind === "deb" ? 24 : 12;
    var lt = kind !== "deb" && v.sdt > addMonths(v.bdt, months);
    var r = rule(kind, lt);
    var cost = pos(v.cost), sale = pos(v.sale), exp = pos(v.exp);
    var plain = Math.round(sale - exp - cost);
    var b1 = pos(v.b1), s1 = pos(v.s1), b2 = pos(v.b2), s2 = pos(v.s2);
    var out = { kind: kind, lt: lt, months: months, rule: r, cost: cost, sale: sale, exp: exp, plain: plain,
      ty: tyOf(v.sdt), oldAct: v.sdt < "2026-04-01", ratesOk: false };
    if (r.m === "inr") { out.gain = plain; return out; }
    if (!(b1 && s1 && b2 && s2)) return out;
    var a1 = (b1 + s1) / 2, a2 = (b2 + s2) / 2;
    var cFc = cost / a1, xFc = exp / a2, vFc = sale / a2, gFc = vFc - xFc - cFc;
    out.ratesOk = true;
    out.a1 = a1; out.a2 = a2; out.b2 = b2; out.cFc = cFc; out.xFc = xFc; out.vFc = vFc; out.gFc = gFc;
    out.gain = Math.round(gFc * b2);
    out.odd = b1 > s1 || b2 > s2;
    return out;
  }

  function calc(v) {
    var gv = v._given || {};
    if (!gv.cost && !gv.sale) return { empty: true };
    var r = compute(v);
    if (r.err === "dates") return { empty: true, emptySub: "Enter the date you bought them and the date you sold them." };
    if (r.err === "order") return { empty: true, emptySub: "The sale date is before the purchase date. Check the dates." };
    var R = r.rule, term = r.lt ? "Long-term" : "Short-term";
    var held = r.kind === "deb" ? "Short-term whatever the holding period (section 76)" :
      term + ": held " + (r.lt ? "more than " : "not more than ") + r.months + " months (section 2(101))";
    var notes = [KIND[r.kind] + ". " + held + "."], work = [], rows, verdict, sub;
    var rateLbl = "Rate on this gain" + (R.sec ? " (section " + R.sec + ")" : "");
    var loss = function (g) { return g < 0; };

    if (R.m === "inr") {
      verdict = (loss(r.gain) ? "A loss of <em>" + money(-r.gain) + "</em>" : "Your gain: <em>" + money(r.gain) + "</em>") + ", in rupees";
      sub = "No foreign currency step: " + R.why + ".";
      rows = [
        ["What you sold", SHORT[r.kind]], ["Held", r.kind === "deb" ? "Short-term" : term], ["Tax year of the sale", r.ty],
        ["Sale price", r.sale], r.exp ? ["Costs of selling", -r.exp] : null, ["Cost", -r.cost],
        [loss(r.gain) ? "Loss" : "Gain", r.gain], [rateLbl, R.rate]
      ];
      work.push(["Gain in rupees", money(r.sale) + " − " + money(r.exp) + " − " + money(r.cost), r.gain]);
    } else if (!r.ratesOk) {
      verdict = "Type SBI’s TT rates to work out the gain";
      sub = "Section 72(6) applies: the gain is worked out in the currency you bought them with. You need SBI’s TT buying and selling rates for " +
        fmt(v.bdt) + " and " + fmt(v.sdt) + ".";
      rows = [["What you sold", SHORT[r.kind]], ["Held", r.kind === "deb" ? "Short-term" : term], ["Tax year of the sale", r.ty],
        ["Plain rupee gain (not the taxable one)", r.plain], [rateLbl, R.rate]];
    } else {
      verdict = (loss(r.gain) ? "A loss of <em>" + money(-r.gain) + "</em>" : "Your gain: <em>" + money(r.gain) + "</em>") +
        ", worked out in foreign currency";
      var diff = r.plain - r.gain;
      sub = "In the currency you bought them with: " + fc(r.gFc) + ". " + (Math.abs(diff) < 1 ? "The same as the plain rupee gain." :
        diff > 0 ? "That is " + money(diff) + " less than the plain rupee gain of " + money(r.plain) + ", because the rupee fell while you held them." :
          "That is " + money(-diff) + " more than the plain rupee gain of " + money(r.plain) + ", because the rupee rose while you held them.");
      rows = [
        ["What you sold", SHORT[r.kind]], ["Held", r.kind === "deb" ? "Short-term" : term], ["Tax year of the sale", r.ty],
        ["Cost, in the foreign currency", fc(r.cFc)], ["Sale price, in the foreign currency", fc(r.vFc)],
        r.exp ? ["Costs of selling, in the foreign currency", fc(r.xFc)] : null,
        [loss(r.gain) ? "Loss, in the foreign currency" : "Gain, in the foreign currency", fc(r.gFc)],
        [loss(r.gain) ? "Loss in rupees, for your return" : "Gain in rupees, for your return", r.gain],
        ["Plain rupee gain, for comparison", r.plain],
        [rateLbl, R.rate]
      ];
      work.push(["Average rate on " + fmt(v.bdt), "(TT buying + TT selling) ÷ 2 (Rule 52, item 1)", per(r.a1)]);
      work.push(["Average rate on " + fmt(v.sdt), "(TT buying + TT selling) ÷ 2 (Rule 52, items 2 and 3)", per(r.a2)]);
      work.push(["Cost in the foreign currency", money(r.cost) + " ÷ " + per(r.a1), fc(r.cFc)]);
      work.push(["Sale price in the foreign currency", money(r.sale) + " ÷ " + per(r.a2), fc(r.vFc)]);
      if (r.exp) work.push(["Costs of selling in the foreign currency", money(r.exp) + " ÷ " + per(r.a2), fc(r.xFc)]);
      work.push(["Gain in the foreign currency", fc(r.vFc) + (r.exp ? " − " + fc(r.xFc) : "") + " − " + fc(r.cFc), fc(r.gFc)]);
      work.push(["Back into rupees", fc(r.gFc) + " × TT buying rate " + per(r.b2) + " (Rule 52, item 4)", r.gain]);
      if (r.odd) notes.push("A TT buying rate you typed is above the selling rate. SBI’s buying rate is normally the lower one: check you have them the right way round.");
      if (r.kind === "eq") notes.push("Section 72(6) leaves out “equity shares referred to in section 198”, which covers long-term gains only, so a short-term " +
        "sale is worked out in foreign currency here, as the words read. Ask a chartered accountant if a lot turns on it.");
      notes.push("If SBI published no rate on either day (a Sunday or a bank holiday), Rule 52 doesn’t say which day’s to use. Ask a chartered accountant.");
      notes.push("The rule is for shares bought with foreign currency. If you paid in rupees from an NRO account, ask a chartered accountant whether it applies.");
    }
    if (r.kind === "eq" && r.lt) notes.push("This assumes STT was paid when you bought them as well as when you sold. If it wasn’t, choose “Listed debentures, or listed shares sold without STT”.");
    if (r.oldAct) notes.push("A sale before 1 April 2026 fell under the Income-tax Act, 1961 (section 48, first proviso) and Rule 115A of the 1962 Rules. This page follows the 2025 Act and the 2026 Rules.");
    notes.push("For the tax on it with your other gains and the TDS, enter " + (loss(r.gain || 0) ? "the loss" : "the gain") +
      " in the NRI tax on shares and mutual funds calculator, as “" + FLD[R.fld] + "”.");

    return {
      verdict: verdict, sub: sub, rows: rows, work: work, notes: notes,
      n: { gain: r.gain == null ? 0 : r.gain, plain: r.plain, gainFc: r.gFc == null ? 0 : Math.round(r.gFc * 100) / 100,
        lt: r.lt ? 1 : 0, fc: R.m === "fc" ? 1 : 0, rates: r.ratesOk ? 1 : 0 },
      share: r.gain == null ? "Section 72(6) applies to my sale: the gain is worked out in foreign currency." :
        "My gain on Indian shares as a non-resident: " + money(r.gain) + (R.m === "fc" ? ", worked out in foreign currency (section 72(6))." : ".")
    };
  }

  TB.nsg = { compute: compute, addMonths: addMonths };
  TB.tool({ calc: calc });
})();
