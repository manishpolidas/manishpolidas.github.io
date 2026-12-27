/* Hook of april-new-tax-year-checklist (tools/april_path.py): which 1 April is meant, and the dates around it.
   January to June: 1 April of that year. July to December: 1 April of the next year. No rate or limit is held here. */
(function () {
  (TB.path = TB.path || {})["april-new-tax-year-checklist"] = function (v, U, D, today) {
    var m = +v.start.slice(5, 7), n = +v.start.slice(0, 4) + (m > 6 ? 1 : 0);
    if (n < 2027) return { empty: true, emptySub: "Choose a day from 1 July 2026 on. This list starts with the new year of April 2027." };
    if (n > 2040) return { empty: true, emptySub: "Check the date: it is too far ahead." };
    var ny = n + "-04-01", early = v.start < ny, biz = v.work === "biz" || v.work === "both", job = v.work === "sal" || v.work === "both", pen = v.work === "pen";
    var r = U.returnBy(n - 1, biz, today), before = v.start < n + "-02-01";
    return {
      vals: { ty: U.tyWords(n), oldTy: U.tyWords(n - 1), early: early, biz: biz, job: job, pen: pen, paid: job || pen, adv: biz || v.age === "u60",
        payer: pen ? "your pension bank" : "your employer", budIso: n + "-02-15", oldIso: n + "-03-31", nyIso: ny, ppfIso: n + "-04-05", slipIso: n + "-04-30", junIso: n + "-06-15",
        ret: !!r, retIso: r ? r.iso : "", retNote: r && r.late ? " The usual date has passed; this is the last date for a late return." : "" },
      verdict: early ? "The new tax year, " + U.tyWords(n) + ", starts on <em>" + U.words(ny) + "</em>" : "The new tax year, " + U.tyWords(n) + ", <em>has started</em>",
      sub: before ? "The rates for it are not known until the Budget, usually in February. Get your papers ready now, and pick a regime after that."
        : "Check what the February Budget changed before you pick a regime. This page gives no rates for the new year.",
      hint: n > 2027 ? "<b>That is far ahead.</b> This list uses today’s forms and dates. They may change before then." : "",
      n: { ny: ny, ret: r ? r.iso : "" }
    };
  };
})();
