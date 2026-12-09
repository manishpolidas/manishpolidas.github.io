/* Intraday trading tax calculator: shares bought and sold the same day are a speculative business. The profit is
   taxed at slab rates with the person's other income; a loss offsets only speculative profit and carries forward four
   years. Also the ICAI turnover, the tax-audit test, ITR-3 and advance tax. The shared sums are in trade-lib.js. */
(function () {
  var L = TB.trade;
  TB.tool({
    init: function (ctx) { L.mode(ctx, "trades"); },
    render: function (r, v, ctx) { L.mode(ctx, "trades"); },
    calc: function (v) {
      var bk = L.book(v, { mode: "mode", win: "win", lose: "lose", rep: "trades" });
      if (!bk.win && !bk.lose) return { empty: true, emptySub: bk.row ?
        "Enter what each trade was bought and sold for. A trade that made nothing either way adds nothing." :
        "Enter the profit on your winning trades, the loss on your losing ones, or both." };
      var ex = L.expenses(v);
      var o = L.inputs(v, { spec: bk.gross - ex.total, biz: v.fno });
      return L.report({ kind: "spec", what: "intraday", bk: bk, ex: ex, v: v, o: o, run: L.run(o, "spec") });
    }
  });
})();
