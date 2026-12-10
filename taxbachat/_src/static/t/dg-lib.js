/* TaxBachat quizzes: the share card both use. The card and the WhatsApp text carry only the score or the verdict,
   never a salary, a band or any answer. */
(function () {
  var TB = window.TB;
  var D = TB.dg = {};

  // The card options for the tax gap score: just the score and a plain word for it.
  D.gapCard = function (score, word) {
    var text = "My tax gap score is " + score + " out of 100 (" + word + ")";
    return { title: "My tax gap score", big: score + " / 100", sub: word + ". Check yours, free and private.", regime: "new", text: text };
  };

  // The card options for the which-regime quiz: just the verdict.
  D.regimeCard = function (verdict) {
    var big = verdict === "old" ? "Old regime" : verdict === "new" ? "New regime" : "Too close to call";
    var text = verdict === "close" ? "The which-regime quiz says my two regimes are too close to call"
      : "The which-regime quiz says the " + (verdict === "old" ? "old" : "new") + " regime suits me";
    return { title: "Which tax regime?", big: big, sub: verdict === "close" ? "Time to check with real numbers." : "Checked free and private.", regime: verdict === "old" ? "old" : "new", text: text };
  };

  // A button inside the result; clicking it opens the card for the last result (r.card).
  D.cardHtml = function () {
    return '<div class="dg-btns"><button type="button" class="btn" data-dgcard="1">Make a share card</button>' +
      '<button type="button" class="btn ghost" data-dgwa="1">Share on WhatsApp</button></div>' +
      '<p class="small">The card and the message show only your result, never your salary or answers.</p>';
  };

  // Call from the tool's init(ctx): wires the two buttons to ctx.last.card.
  D.wire = function (ctx) {
    document.addEventListener("click", function (e) {
      var c = e.target.closest("[data-dgcard]"), w = e.target.closest("[data-dgwa]");
      if (!c && !w) return;
      e.preventDefault();
      var o = ctx.last && ctx.last.card;
      if (!o) return;
      if (c) TB.card(o);
      else TB.whatsapp(TB.card.text(o, "wa"));
    });
  };
})();
