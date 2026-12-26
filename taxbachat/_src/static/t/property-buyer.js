/* Property buyer tax checklist: the buyer's tax steps for a house, flat or plot. No tax sums of its own: it calls the
   calculators of four other pages, whose scripts this page loads (see tools/property_buyer.py):
     TB.calc["property-purchase-tds-calculator"]  1% of the higher of the price and the stamp duty value (20% with no PAN)
     TB.calc["nri-property-tds-calculator"]       the TDS for a non-resident seller, and the buyer's dates
     TB.calc["property-deal-value-gap-checker"]   the buyer's stamp duty value gap test and its extra tax
     TB.calc["cash-rules-checker"]                section 185: a specified sum taken in cash
   The deposit date for a resident seller is TB.tdsp.due (30 days from the end of the month); the certificate is due 15
   days after it. Limits and the return due date come from the page data; none are typed here. */
(function () {
  var T = TB.T, M = T.money;
  var TDSR = "property-purchase-tds-calculator", TDSN = "nri-property-tds-calculator",
    GAP = "property-deal-value-gap-checker", CASH = "cash-rules-checker", SLUG = "property-buyer-checklist";
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
    "November", "December"];
  var pos = function (x) { return Math.max(0, +x || 0); };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
  };
  var day = function (iso) { return +iso.slice(8, 10) + " " + MON[+iso.slice(5, 7) - 1] + " " + iso.slice(0, 4); };
  var addDays = function (iso, n) { return new Date(Date.parse(iso + "T00:00:00Z") + n * 864e5).toISOString().slice(0, 10); };
  var num = function (iso) { return iso ? +iso.replace(/-/g, "") : 0; };
  var pct = function (r) { return String(Math.round(r * 10000) / 100) + "%"; };
  var yearOf = function (iso) { var y = +iso.slice(0, 4), m = +iso.slice(5, 7), f = m >= 4 ? y : y - 1; return f + "-" + String(f + 1).slice(2); };

  function calc(v) {
    var D = T.data() || {};
    var price = pos(v.price);
    if (!price) return { empty: true, emptySub: "Enter the price you pay to see your checklist." };
    var pd = v.pd || "";
    if (pd && !valid(pd)) return { empty: true, emptySub: "Check the date you pay." };
    if (pd && pd < D.start) return { empty: true, emptySub: "This checklist follows the Income-tax Act, 2025, for payments from " + day(D.start) + "." };
    var sdv = pos(v.sdv), nri = v.sres === "nri", nopan = !!v.nopan, cash = pos(v.cash);
    var regime = v.regime === "old" ? "old" : "new";
    var steps = [], rows = [], notes = [], ev = [];
    rows.push(["Seller", nri ? "Non-resident (NRI)" : "Resident in India"]);

    // ---- 1. PAN
    if (nopan && !nri) steps.push("The seller has not given a PAN, so TDS is 20% (section 397(2)). Ask for it before you pay.");
    else if (nopan) steps.push("The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.");
    else steps.push("Check the seller’s PAN before the first payment.");

    // ---- 2. TDS, from the TDS pages
    var tds = 0, rate = 0, dep = "", cert = "", stmt = "", simple = 1, high = sdv > price;
    if (!nri) {
      var t = TB.calc[TDSR]({ price: price, sdv: sdv, land: "bld", res: "res", sp: nopan ? "n" : "", _given: {} });
      tds = t && !t.empty && t.n ? pos(t.n.tds) : 0;
      rate = tds && t.n.rate ? t.n.rate : 0;
      if (tds) {
        steps.push("Deduct " + M(tds) + " as TDS from what you pay, the token and advances included.");
        if (high) steps.push("TDS is on the stamp duty value, as it is higher than the price.");
        if (pd) {
          dep = TB.tdsp.due(+pd.slice(0, 4), +pd.slice(5, 7) - 1).toISOString().slice(0, 10);
          cert = addDays(dep, 15);
        }
      } else steps.push("No TDS: the price and the stamp duty value are both under ₹50 lakh.");
    } else {
      var tn = TB.calc[TDSN]({ price: price, term: v.term === "st" ? "st" : "lt", sreg: "new", sdv: sdv, pd: pd, buyer: "ind",
        nopan: nopan, _given: {} });
      tds = tn && !tn.empty ? pos(tn.n.tds) : 0;
      rate = tds ? tn.n.rate : 0;
      if (tds) steps.push("Deduct " + M(tds) + " as TDS (" + pct(rate) + " of the whole price): the seller is a non-resident, so the capital gains rate applies, not 1%.");
      if (tds && pd && tn.n.deposit) {
        dep = tn.n.deposit; cert = tn.n.cert; stmt = tn.n.stmt || ""; simple = tn.n.simple;
      }
    }
    if (tds) {
      rows.push(["TDS rate", pct(rate)], ["TDS to deduct", tds], ["You pay the seller", price - tds]);
      if (dep && simple) {
        steps.push(nri ? "Pay the TDS with Form 141 (Schedule E) on the e-filing portal by " + day(dep) + "."
          : "Pay the TDS with Form 141 on the e-filing portal by " + day(dep) + ". No TAN is needed.");
        steps.push("Give the seller Form 132 by " + day(cert) + ".");
        rows.push(["Deposit the TDS by", day(dep)], ["Give the seller Form 132 by", day(cert)]);
        ev.push({ iso: dep, slug: SLUG, name: "Deposit TDS on the property (Form 141)", line: "Pay the TDS you deducted on the property with Form 141." },
          { iso: cert, slug: SLUG, name: "Give the seller Form 132", line: "Download Form 132 from the e-filing portal and give it to the seller." });
      } else if (dep) {
        steps.push("Get a TAN, deposit the TDS by " + day(dep) + " and file Form 144 by " + day(stmt) + ".");
        steps.push("Give the seller Form 131 by " + day(cert) + ".");
        rows.push(["Deposit the TDS by", day(dep)], ["File Form 144 by", day(stmt)], ["Give the seller Form 131 by", day(cert)]);
        ev.push({ iso: dep, slug: SLUG, name: "Deposit TDS on the property", line: "Deposit the TDS you deducted on the property." },
          { iso: stmt, slug: SLUG, name: "File Form 144", line: "File the TDS statement in Form 144." },
          { iso: cert, slug: SLUG, name: "Give the seller Form 131", line: "Give the seller the TDS certificate in Form 131." });
      } else steps.push("Enter the date you pay to see the deposit dates.");
    } else rows.push(["TDS to deduct", 0], ["You pay the seller", price]);

    // ---- 3. The stamp duty value gap, from the gap checker
    var g = null, fy = pd ? yearOf(pd) : D.year;
    if (v.rel) steps.push("Bought from a relative: a stamp duty value gap is not your income (section 92(3)).");
    else if (!sdv && !(v.early && v.bank && pos(v.sdvagr))) steps.push("Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.");
    else {
      g = TB.calc[GAP]({ side: "buyer", held: "cap", price: price, sdvreg: sdv || price, sdvagr: pos(v.sdvagr), early: !!v.early,
        bank: !!v.bank, rel: false, inc: pos(v.inc), regime: regime, _given: {} });
      if (g && g.empty) g = null;
    }
    if (g) {
      if (g.n.agr) steps.push("The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.");
      if (!(g.n.gap > 0)) steps.push("The stamp duty value is not above the price: no income to declare.");
      else {
        rows.push(["Stamp duty value above the price", g.n.gap], ["Limit for the gap", g.n.thr], ["Income to declare", g.n.income]);
        if (g.n.taxed) {
          rows.push(["Estimated extra tax, with cess", pos(g.n.tax)]);
          steps.push("The stamp duty value is " + M(g.n.gap) + " above the price, more than the limit of " + M(g.n.thr) + ": declare " + M(g.n.income) + " as income from other sources in your return for " + fy + " (section 92(2)(m)).");
          steps.push("When you sell, your cost is the stamp duty value, " + M(g.n.sdv) + ".");
          notes.push("The extra tax is an estimate at slab rates, from the other income you entered.");
          if (fy === D.year && D.itr) {
            steps.push("Return due " + day(D.itr) + ": report the gap as income from other sources.");
            ev.push({ iso: D.itr, slug: SLUG, name: "Income tax return due", line: "Report the stamp duty value gap as income from other sources." });
          }
        } else steps.push("The stamp duty value is " + M(g.n.gap) + " above the price, within the limit of " + M(g.n.thr) + ": no income to declare.");
      }
    }

    // ---- 4. Cash, from the cash rules checker
    var lim = (D.law || {}).take, ok = 1;
    if (cash) {
      var c = TB.calc[CASH]({ kind: "take", amt: cash, unpaid: 0, party: "other", mode: "cash", agri: false, mem: false, _given: {} });
      ok = c && c.n ? c.n.ok : 1; lim = c && c.n ? c.n.lim : lim;
      rows.push(["Paid in cash", cash], ["Cash limit (section 185)", lim]);
      steps.push(ok ? M(cash) + " in cash is under " + M(lim) + " (section 185). Pay the rest by account payee cheque, draft or bank transfer."
        : M(cash) + " in cash is not allowed: the seller may not take " + M(lim) + " or more in cash for a property, the advance included (section 185). Pay by account payee cheque, draft or bank transfer.");
      if (cash > price) notes.push("The cash is more than the price: check the figures.");
    } else steps.push("Pay by account payee cheque, draft or bank transfer: the seller may not take " + M(lim) + " or more in cash for a property (section 185).");

    if (tds && pd) notes.push("TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.");
    if (nri) notes.push("A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.");
    notes.push("Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.");

    ev.sort(function (a, b) { return a.iso < b.iso ? -1 : a.iso > b.iso ? 1 : 0; });
    var html = '<p class="pbc-h"><b>Your checklist</b></p><ol class="pbc-ck">' + steps.map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ol>" +
      (ev.length ? '<p class="pbc-ics"><button type="button" class="btn ghost small" id="pbc-ics">Download calendar file (.ics)</button></p>' : "");

    var verdict = !tds ? "No TDS to deduct"
      : dep ? "TDS to deduct: <em>" + M(tds) + "</em>, deposit by " + day(dep)
      : "TDS to deduct: <em>" + M(tds) + "</em>";
    var issues = (g && g.n.taxed ? 1 : 0) + (ok ? 0 : 1);
    var sub = !issues ? "You pay the seller " + M(price - tds) + "."
      : issues === 1 ? "You pay the seller " + M(price - tds) + ". One more point needs action: see the checklist."
      : "You pay the seller " + M(price - tds) + ". Two more points need action: see the checklist.";
    return {
      verdict: verdict, sub: sub, rows: rows, html: html, notes: notes, ev: ev,
      n: { tds: tds, net: price - tds, rate: rate, dep: num(dep), cert: num(cert), stmt: num(stmt), nri: nri ? 1 : 0,
        gap: g ? pos(g.n.gap) : 0, income: g ? pos(g.n.income) : 0, tax: g ? pos(g.n.tax) : 0, taxed: g && g.n.taxed ? 1 : 0,
        cashOk: ok ? 1 : 0, steps: steps.length, events: ev.length }
    };
  }

  TB.tool({
    calc: calc,
    init: function (ctx) {
      document.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("#pbc-ics");
        if (!b || !ctx.last || !ctx.last.ev || !ctx.last.ev.length) return;
        TB.ics(ctx.last.ev, "property-purchase-dates.ics");
      });
    }
  });
})();
