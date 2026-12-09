/* F&O tax calculator: futures and options on a recognised exchange are a non-speculative business. The profit is
   taxed at slab rates; a loss offsets intraday profit and then any other income except salary, in the order that
   leaves the least tax, and the rest carries forward eight years. Also the ICAI turnover (premium on options sold is
   not added again), the tax-audit test, ITR-3 and advance tax. The shared sums are in trade-lib.js. */
(function () {
  var L = TB.trade;
  TB.tool({
    init: function (ctx) { L.mode(ctx, "fo"); },
    render: function (r, v, ctx) { L.mode(ctx, "fo"); },
    calc: function (v) {
      var bk = L.book(v, { mode: "mode", win: "fprof", lose: "floss", rep: "fo" });
      if (!bk.win && !bk.lose) return { empty: true, emptySub: bk.row ?
        "Enter what each trade was bought and sold for. Leave one side blank for an option that expired." :
        "Enter the profit on your winning F&O trades, the loss on your losing ones, or both." };
      var ex = L.expenses(v);
      var o = L.inputs(v, { biz: bk.gross - ex.total, spec: v.intra });
      return L.report({ kind: "biz", what: "F&O", bk: bk, ex: ex, v: v, o: o, prem: v.prem, run: L.run(o, "biz") });
    }
  });
})();
