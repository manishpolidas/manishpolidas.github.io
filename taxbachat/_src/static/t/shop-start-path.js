/* Hook of shop-start-path (tools/shop_start_path.py): when a new shop's sales cross the GST limit, and its first-year dates.
   Limits: TB.gstb.regLimit (gstb-lib.js) and TB.auditRule (audit-rule.js). Sales are added by whole months, from April to March. */
(function () {
  var T = TB.T;
  (TB.path = TB.path || {})["shop-start-path"] = function (v, U, D, today) {
    var mo = Math.max(0, v.mo || 0), p = Math.max(0, v.cashp || 0);
    if (!mo) return { empty: true, emptySub: "Enter the sales you expect in a month." };
    if (p > 100) return { empty: true, emptySub: "Check the cash share: it cannot be more than 100%." };
    var y = U.taxYear(v.open), n = y + 1, biz = v.act === "svc" ? "services" : v.act === "food" ? "both" : "goods";
    var lim = TB.gstb.regLimit(biz, v.state).limit, m = +v.open.slice(5, 7), left = m > 3 ? 16 - m : 4 - m;   // months to March, the opening month included
    var first = mo * left, full = mo * 12, k = Math.floor(lim / mo) + 1;   // the month whose sales take the total above the limit
    var opened = v.open.slice(0, 7) + "-01", iso = k <= left ? U.addMonths(opened, k - 1) : k <= 12 ? U.addMonths(n + "-04-01", k - 1) : "";
    var gst = iso && iso < v.open ? v.open : iso;
    var must = !!v.inter && biz !== "services", may = !must && !!v.app, gst0 = must || may, cross = !gst0 && !!iso;
    var csh = Math.round(first * p / 100), A = TB.auditRule({ kind: "biz", turnover: first, cash: csh });
    var r = U.returnBy(y, true, today), adv = n + "-03-15", micro = full <= D.micro[1];
    return {
      vals: { biz: biz, full: full, limW: T.lakh(lim), gst0: gst0, cross: cross, gstIso: gst0 ? v.open : gst, compAsk: cross || may, hasGst: gst0 || (!!gst && gst <= n + "-03-31"),
        dig: first - csh, csh: csh, adv: v.open <= adv, febIso: U.add(adv, -14) < v.open ? v.open : U.add(adv, -14), advIso: adv, yeIso: n + "-03-31",
        ty: U.tyWords(y), ret: r ? "yes" : "no", retIso: r ? r.iso : "", retNote: r && r.late ? " The usual date has passed; this is the last date for a late return." : "" },
      verdict: must ? "You need GST <em>before you sell to another state</em>" : may ? "You <em>may need GST</em> before you sell on an app" :
        cross ? "You may need GST from about <em>" + U.month(gst) + "</em>" : "<em>No GST needed yet</em> at these sales",
      sub: must ? "Sending goods to other states usually needs a GST number from the first sale." : may ? "Some small sellers within one state are let off. Check with the app and your GST office." :
        cross ? "That is when your sales, added up from April to March, go above " + T.lakh(lim) + "." : "A full year of " + T.lakh(full) + " is not above the " + T.lakh(lim) + " limit. Keep adding up your sales.",
      rows: [["Sales up to 31 March " + n, first], ["Sales in a full year", full], ["GST limit for you", lim],
        A.scope ? ["Least profit counted for income tax, up to 31 March " + n, A.deemed] : null,
        ["Size class, if equipment costs " + T.lakh(D.micro[0]) + " or less", micro ? "Micro" : "Above micro"]],
      hint: v.state ? "" : "<b>Choose your state.</b> The usual limit is used here, but it is lower in some states.",
      notes: ["If everything you sell is free of GST, you usually need no GST number, whatever your sales."].concat(A.scope ? ["If you earn more than the least profit, you may declare more. Your other income is added before tax."] : []),
      n: { lim: lim, first: first, full: full, gst: gst0 ? v.open : gst, deemed: A.scope ? A.deemed : 0, ret: r ? r.iso : "" }
    };
  };
})();
