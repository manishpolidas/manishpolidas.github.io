/* Hook of home-purchase-path (tools/home_purchase_path.py): total cost, the buyer's own money and the gap to savings.
   State and GST rates are the visitor's. TDS is TB.calc["property-purchase-tds-calculator"] (t/tdsp-prop.js): part of the price. */
(function () {
  var T = TB.T, M = T.money;
  (TB.path = TB.path || {})["home-purchase-path"] = function (v) {
    var pos = function (x) { return Math.max(0, +x || 0); };
    var price = pos(v.price), loan = pos(v.loan), sav = pos(v.sav), sr = pos(v.state), gr = pos(v.gst);
    if (!price) return { empty: true, emptySub: "Enter the price of the home." };
    if (sr > 100 || gr > 100) return { empty: true, emptySub: "Check the rates: each is a percentage, such as 5." };
    if (loan > price) return { empty: true, emptySub: "Check the loan: it is more than the price." };
    var chg = Math.round(price * sr / 100), gst = Math.round(price * gr / 100), total = price + chg + gst, part = price - loan, own = total - loan, gap = own - sav;
    var t = v.nri ? null : TB.calc["property-purchase-tds-calculator"]({ price: price, land: "bld", res: "res", _given: {} });
    var tds = t && !t.empty && t.n ? pos(t.n.tds) : 0, hint = [];
    if (sav && gap > 0) hint.push("<b>You are " + M(gap) + " short.</b> Do not pay a booking amount until you know where it will come from.");
    if (!sr) hint.push("<b>Stamp duty and registration are not counted yet.</b> Add your state’s rates, as they can be a big sum.");
    if (v.bld && !gr) hint.push("<b>No GST is counted.</b> Ask the builder if it is charged on this home.");
    return {
      vals: { own: part, ownW: M(part), chg: chg, chgW: M(chg), gstAmt: gst, gstW: M(gst), tds: tds, sres: v.nri ? "nri" : "res" },
      verdict: "You need about <em>" + M(own) + "</em> of your own",
      sub: "The home costs " + M(total) + " in all" + (loan ? ", and the loan pays " + M(loan) + " of it." : ".") + (sav ? gap > 0 ? " Your savings are " + M(gap) + " short." : " Your savings cover it" + (gap < 0 ? ", with " + M(-gap) + " left." : ", with nothing left.") : ""),
      rows: [["Price", price], chg ? ["Stamp duty and registration", chg] : null, gst ? ["GST to the builder", gst] : null, ["Total cost", total], loan ? ["Home loan", -loan] : null,
        { cls: "hi", cells: ["From your own pocket", own] }, sav ? ["Savings you have", sav] : null, tds ? ["Part of the price you pay as TDS, not to the seller", tds] : null],
      hint: hint.join(" "),
      notes: (v.nri ? ["The TDS for a seller who lives abroad is not worked out here. It comes out of the price, so the total does not change."] : [])
        .concat(["The state may charge duty on its own value of the home if that is higher than the price. Then the charge is more than shown."]),
      n: { total: total, chg: chg, gst: gst, part: part, own: own, gap: gap, tds: tds }
    };
  };
})();
