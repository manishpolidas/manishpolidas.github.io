/* The books-of-account test of section 62 of the Income-tax Act, 2025 (the old 44AA), shared by the books of account
   checker (books-account.js) and the business limits meter (biz-limits.js), so both give one answer for the same facts.
     62(1)(a), (4)  a specified profession keeps books always;
     62(2)(a)       anyone else: income over the income limit or turnover over the turnover limit in any of the three
                    years before (62(2)(d): the higher pair for an individual or HUF);
     62(2)(b)       set up this year: what is likely this year;
     62(2)(c)       claims less than the presumptive profit (section 58(2)).
   Rule 46(2) and (3): the listed books for some professions once gross receipts pass `small` in any of those years.

   TB.booksRule(o) -> { level 2 needed | 1 read both ways | 0 not, listed, r46, lower, iLim, tLim, hitI, hitT (the years
   over each limit), over, bigR }
   o: kind "biz" | "prof" | "spec" | "med" | "itcs" | "film"; who "ind" | "oth"; pres "no" | "at" | "less";
   yrs [{inc, turn}] (the years tested); lim {ind: [income, turnover], oth: [...]} and small, from the page's data
   (tools/books_account.py LIMITS). */
(function () {
  var KINDS = ["biz", "prof", "spec", "med", "itcs", "film"];
  TB.booksRule = function (o) {
    var K = KINDS.indexOf(o.kind) >= 0 ? o.kind : "biz", who = o.who === "oth" ? "oth" : "ind";
    var lim = (o.lim || {})[who] || [0, 0], iLim = lim[0], tLim = lim[1], small = +o.small || 0;
    var pres = (K === "biz" || K === "spec" || K === "med" || K === "itcs") ? (o.pres === "at" || o.pres === "less" ? o.pres : "no") : "no";
    var listed = K === "spec" || K === "med" || K === "itcs";        // section 62(4)
    var r46 = K === "spec" || K === "med" || K === "film";           // rule 46(2)
    var yrs = o.yrs || [];
    var hitI = yrs.filter(function (x) { return x.inc > iLim; }), hitT = yrs.filter(function (x) { return x.turn > tLim; });
    var over = hitI.length || hitT.length ? 1 : 0;                     // section 62(2)(a) or (b)
    var bigR = yrs.some(function (x) { return x.turn > small; }) ? 1 : 0; // rule 46(3)
    var lower = pres === "less", level;
    if (listed) level = pres === "at" ? 1 : 2;
    else if (lower) level = 2;
    else if (over) level = pres === "at" ? 1 : 2;
    else if (K === "film" && bigR) level = 2;
    else level = 0;
    return { level: level, kind: K, who: who, pres: pres, listed: listed, r46: r46, lower: lower, iLim: iLim, tLim: tLim,
      hitI: hitI, hitT: hitT, over: over, bigR: bigR };
  };
})();
