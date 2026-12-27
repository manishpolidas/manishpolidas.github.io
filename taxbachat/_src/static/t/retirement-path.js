/* Hook of retirement-path (tools/retirement_path.py): gratuity, leave pay and PF after tax, and a plain monthly figure.
   Limits, year counting and tax are TB.leave (t/leave-lib.js). Government gratuity follows service rules, so it is left out. */
(function () {
  var T = TB.T, M = T.money, LV = TB.leave, SPREAD = 240;   // months: 20 years, this page's own choice, said on the page
  (TB.path = TB.path || {})["retirement-path"] = function (v, U, D, today) {
    var pos = function (x) { return Math.max(0, +x || 0); };
    var basic = pos(v.basic), yrs = pos(v.yrs), days = pos(v.leave), pf = pos(v.pf), pen = pos(v.pen), gov = !!v.gov;
    if (!basic && !pf) return { empty: true, emptySub: "Enter your basic pay or your PF balance." };
    if (basic && !yrs) return { empty: true, emptySub: "Enter your years with this employer." };
    var five = yrs >= 5, grat = gov || !five ? 0 : Math.round(Math.min(LV.CAP.gratuity, basic * 15 / 26 * LV.yearsCounted(yrs, true)));
    var lv = Math.round(basic * days / 30), free = gov || !lv ? lv : Math.round(LV.leaveLimits({ recv: lv, days: days, avg: basic, years: yrs }).exempt);
    var y = U.taxYear(v.last), r = U.returnBy(y, false, today), mon = (+v.last.slice(5, 7) + 8) % 12 + 1;   // April = 1 ... March = 12
    var taxed = lv - free, tax = taxed ? LV.extraTax({ regime: "new", sal: basic * mon }, taxed).tax : 0;
    var all = grat + lv + pf, net = all - tax, month = Math.floor(net / SPREAD) + pen, hint = [];
    if (gov) hint.push("<b>Your gratuity is not counted.</b> It follows your service rules. Ask your office for the figure and add it to this.");
    else if (basic && !five) hint.push("<b>No gratuity is counted.</b> The usual rule needs five years with the employer.");
    if (taxed) hint.push("<b>" + M(taxed) + " of your leave pay is taxed.</b> The tax shown counts only your basic pay and DA for the year. With your full pay it can be more.");
    return {
      vals: { ty: U.tyWords(y), retIso: r ? r.iso : "", ret: r ? "yes" : "no", retNote: r && r.late ? " The usual date has passed; this is the last date for a late return." : "",
        corpus: net, penY: pen * 12, gsec: gov ? "govt" : "cov", lsec: gov ? "govt" : "pvt", cwho: gov ? "govt" : "other" },
      verdict: net ? "You will get about <em>" + M(net) + "</em> in lump sums" + (tax ? " after tax" : "") : "Your lump sums <em>depend on your service rules</em>",
      sub: net ? "Spread over 20 years with no interest" + (pen ? ", and with your pension" : "") + ", that is about " + M(month) + " a month." : "Ask your office for the figures. The steps below are in order.",
      rows: [grat ? ["Gratuity", grat] : null, lv ? ["Pay for unused leave", lv] : null, pf ? ["PF balance", pf] : null, tax ? ["Tax on the leave pay, at least about", -tax] : null,
        { cls: "hi", cells: ["Lump sums in hand", net] }, pen ? ["Pension a month, before tax", pen] : null],
      hint: hint.join(" "),
      notes: (tax ? ["Tax uses " + TB.year() + " rates in the new regime."] : [])
        .concat(pf && !gov ? [five ? "PF is counted as tax-free, which is the usual result after five years of PF service." : "PF is counted before tax. With under five years of PF service, some of it can be taxed."] : [])
        .concat(["An earlier employer’s tax-free gratuity or leave pay lowers what is tax-free now. It is not counted here."]),
      n: { grat: grat, leave: lv, free: free, taxed: taxed, tax: tax, net: net, month: month, ret: r ? r.iso : "" }
    };
  };
})();
