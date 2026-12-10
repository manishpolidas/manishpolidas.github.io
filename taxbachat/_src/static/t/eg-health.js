/* Tax health card: pick a few facts, get a share card. Only what is ticked or typed here goes on the card; there is no
   field for salary. The card itself is drawn by TB.card (site.js). */
(function () {
  var T = TB.T, api = null, host = null;
  var CHECKS = [["ontime", "Filed my return on time"], ["ais", "Checked my AIS and Form 26AS"], ["d80", "Claim health insurance under 80D"]];

  // The card for these answers, or null when nothing is chosen.
  function build(v) {
    var saving = Math.round(v.saving || 0), pct = v.pct > 0 ? Math.min(100, Math.round(v.pct)) : 0;
    var regime = v.regime === "new" || v.regime === "old" ? v.regime : "";
    var rname = regime ? (regime === "new" ? "New" : "Old") + " regime" : "";
    var ticked = CHECKS.filter(function (c) { return v[c[0]]; });
    var lines = ticked.map(function (c) { return c[1]; });
    var o;
    if (saving > 0) {
      o = TB.card.saving(saving, regime ? "by choosing the " + rname : "by planning ahead", regime);
      if (pct) lines.unshift("Section 80C: " + pct + "% of the limit used");
    } else if (ticked.length) {
      o = { title: "My tax health check", big: ticked.length + " of " + CHECKS.length, sub: "good tax habits ticked", regime: regime,
        text: "My tax health check: " + ticked.length + " of " + CHECKS.length + " good tax habits ticked" };
      lines = ticked.map(function (c) { return c[1]; });
      if (pct) lines.unshift("Section 80C: " + pct + "% of the limit used");
    } else if (pct) {
      o = { title: "My tax health check", big: pct + "%", sub: "of the section 80C limit used", regime: regime,
        text: "My tax health check: " + pct + "% of the section 80C limit used" };
      lines = [];
    } else if (regime) {
      o = { title: "My tax health check", big: rname, sub: "is the regime I file in", regime: "",
        text: "My tax health check: I file in the " + rname.toLowerCase() };
      lines = [];
    } else return null;
    o.lines = lines;
    return o;
  }
  TB.eg = TB.eg || {};
  TB.eg.healthCard = build;

  TB.tool({
    calc: function (v) {
      var o = build(v);
      if (!o) return { empty: true, emptySub: "Enter the tax you saved, or pick a regime or a habit, to make a card." };
      return {
        verdict: "Your card says: <em>" + TB.esc(o.big) + "</em>",
        sub: TB.esc(o.title) + (o.sub ? ", " + TB.esc(o.sub) : "") + ". Only the words you see on the card go on it.",
        card: o,
        n: { lines: o.lines.length, saving: Math.round(v.saving || 0) },
        text: o.text + " (made with TaxBachat)"
      };
    },
    init: function () {
      host = document.createElement("div");
      host.className = "eg-host"; host.hidden = true;
      var tx = document.getElementById("tx");
      tx.parentNode.insertBefore(host, tx);
    },
    render: function (r) {
      if (!host) return;
      host.hidden = !!r.empty || !r.card;
      if (host.hidden) return;
      if (!api) api = TB.card.mount(host, r.card); else api.set(r.card);
    }
  });
})();
