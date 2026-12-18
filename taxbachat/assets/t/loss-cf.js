/* Loss carry-forward register. Pure core: TB.lossCF(input). This year's own losses are set off first (house property up to
   ₹2 lakh against other heads, old regime only; in the new regime none, and no carry forward, per the e-filing portal's ITR help; business loss against any head but salary), then brought-forward losses,
   oldest first, each only against the heads the Act allows. A loss can be used in the LIFE tax years after its own year.
   Speculation: 4 years, unconfirmed for the 2025 Act. A late return stops carry forward, except house property (1961 Act
   section 80; unconfirmed for the 2025 Act, so flagged). Rows are kept in this browser by the shared autosave. */
(function () {
  var T = TB.T;
  var NAME = { hp: "House property loss", biz: "Business loss", spec: "Speculation loss", stcl: "Short-term capital loss", ltcl: "Long-term capital loss" };
  var LIFE = { hp: 8, biz: 8, spec: 4, stcl: 8, ltcl: 8 };
  var HEAD = { sal: "salary", hp: "house property", biz: "business", spec: "speculation profit", stcg: "short-term gains", ltcg: "long-term gains", oth: "other sources" };
  // Heads each loss may reduce: [this year's loss, brought-forward loss]
  var CUR = { hp: ["hp"], biz: ["biz", "spec", "hp", "oth", "stcg", "ltcg"], spec: ["spec"], stcl: ["stcg", "ltcg"], ltcl: ["ltcg"] };
  var BF = { hp: ["hp"], biz: ["biz", "spec"], spec: ["spec"], stcl: ["stcg", "ltcg"], ltcl: ["ltcg"] };
  var HP_OTHER = ["sal", "oth", "biz", "spec", "stcg", "ltcg"], HP_CAP = 200000;

  function num(x) { if (typeof x === "number") return isFinite(x) ? x : 0; var n = TB.tax && TB.tax.parse ? TB.tax.parse(String(x == null ? "" : x)) : parseFloat(String(x).replace(/[^\d.]/g, "")); return isFinite(n) ? n : 0; }
  function y0(s) { var m = /^(\d{4})-(\d{2})$/.exec(String(s || "")); return m ? +m[1] : null; }
  function fy(y) { return y + "-" + ("0" + ((y + 1) % 100)).slice(-2); }

  // inp = { rows: [{yr, typ, amt, ot}], inc: {sal,hp,...}, regime, cy }
  function compute(inp) {
    var cy = y0(inp.cy), old = inp.regime === "old", R = {}, warn = [], items = [];
    Object.keys(HEAD).forEach(function (k) { R[k] = Math.max(0, Math.round(num((inp.inc || {})[k]))); });
    var start = {}; Object.keys(R).forEach(function (k) { start[k] = R[k]; });
    (inp.rows || []).forEach(function (r, i) {
      var y = y0(r.yr), t = NAME[r.typ] ? r.typ : null, a = Math.max(0, Math.round(num(r.amt)));
      if (!t || !a || y == null) return;
      items.push({ i: i, yr: fy(y), y: y, typ: t, amt: a, ot: r.ot !== "no", used: 0, left: a, by: {}, last: fy(y + LIFE[t]), status: "" });
    });
    function take(it, heads, cap) {
      heads.forEach(function (h) {
        var room = Math.min(it.left, R[h], cap == null ? Infinity : cap.v);
        if (room <= 0) return;
        R[h] -= room; it.left -= room; it.used += room; it.by[h] = (it.by[h] || 0) + room; if (cap) cap.v -= room;
      });
    }
    var cur = items.filter(function (it) { return it.y === cy; }), bf = items.filter(function (it) { return it.y < cy; }).sort(function (a, b) { return a.y - b.y || a.i - b.i; });
    items.filter(function (it) { return it.y > cy; }).forEach(function (it) { it.status = "future"; it.left = 0; it.note = "After the current year; left out."; });
    var cap = { v: HP_CAP };
    cur.forEach(function (it) { take(it, CUR[it.typ]); if (it.typ === "hp" && old) take(it, HP_OTHER, cap); });
    bf.forEach(function (it) {
      if (cy > y0(it.last)) { it.status = "expired"; it.lost = it.left; it.left = 0; it.note = "Expired: the last year to use it was " + it.last + "."; return; }
      if (!it.ot && it.typ !== "hp") { it.status = "late"; it.lost = it.left; it.left = 0; it.note = "Lost: the return for " + it.yr + " was filed late, so it cannot be carried forward."; return; }
      take(it, BF[it.typ]);
    });
    cur.concat(bf).forEach(function (it) {
      if (it.status) return;
      var lastYr = cy === y0(it.last);
      if (it.left && it.y === cy && it.typ === "hp" && !old) { it.status = "newreg"; it.lost = it.left; it.left = 0; it.note = "New regime: cannot be set off against other heads or carried forward; the rest is lost."; return; }
      if (it.left && it.y === cy && !it.ot && it.typ !== "hp") { it.status = "late"; it.lost = it.left; it.left = 0; it.note = "Set off what this year allows; the rest cannot be carried forward if the return is filed late."; return; }
      if (it.left && lastYr) { it.status = "lapses"; it.lost = it.left; it.left = 0; it.note = cy ? "This is the last year to use it; the rest lapses after " + it.last + "." : ""; return; }
      it.status = it.left ? "carried" : "used";
      it.note = it.left ? "Carried forward; last year to use: " + it.last + (it.typ === "spec" ? " (4 years, unconfirmed)" : "") + "." : "Fully set off this year.";
    });
    var tot = { setoff: 0, carried: 0, lapsed: 0 };
    items.forEach(function (it) { tot.setoff += it.used; tot.carried += it.left; tot.lapsed += it.lost || 0; });
    // Warnings
    if (items.some(function (it) { return it.typ === "hp" && it.y === cy; }) && !old) warn.push("New regime: a house property loss cannot be set off against any other head and cannot be carried forward, as the e-filing portal's ITR help says. Only house property income of the same year absorbs it; the rest is lost. A loss on a home you live in does not arise in the new regime, as its interest is not deductible.");
    if (!old && bf.some(function (it) { return it.typ === "hp" && it.status !== "expired"; })) warn.push("New regime: the portal's page does not say whether a house property loss brought forward from an old-regime year can still be used. This page sets it off against house property income only; check before relying on it.");
    if (old && cur.some(function (it) { return it.typ === "hp" && it.left; }) && cap.v <= 0) warn.push("Old regime: only ₹2 lakh of house property loss can reduce other income in a year; the rest carries forward against house property income.");
    if (items.some(function (it) { return it.typ === "hp" && !it.ot; })) warn.push("A house property loss in a late return: under the 1961 Act it could still be carried forward. This page assumes the same under the 2025 Act; that is not confirmed here, so check before relying on it.");
    if (items.some(function (it) { return it.typ === "spec"; })) warn.push("Speculation loss: 4 years of carry forward is the 1961 Act rule; not confirmed for the 2025 Act here.");
    if (items.some(function (it) { return it.y < 2026 && it.status !== "future"; })) warn.push("Losses from tax years before 2026-27 keep their type and their original clock under the 2025 Act's saving clause, as the e-filing portal says. Check unusual cases.");
    if (items.some(function (it) { return (it.typ === "spec" || it.typ === "ltcl" || it.typ === "stcl") && it.left && start.sal > 0 && !it.used; })) warn.push("Capital and speculation losses never reduce salary or other income.");
    if (items.some(function (it) { return it.status === "late"; })) warn.push("Losses are carried forward only from a return filed by the due date.");
    if (!cy) warn.push("Pick the current tax year.");
    return { items: items, tot: tot, left: R, warn: warn, cy: cy ? fy(cy) : "" };
  }
  TB.lossCF = compute;

  var STAT = { used: "Set off in full", carried: "Carried forward", lapses: "Lapses after this year", expired: "Expired", late: "Lost: late return", newreg: "Lost: new regime", future: "Left out" };
  TB.tool({
    calc: function (v) {
      var rows = T.list(v, "lc").map(function (r) { return { yr: r.yr, typ: r.typ, amt: r.amt, ot: r.ot }; });
      var inc = {}; Object.keys(HEAD).forEach(function (k) { inc[k] = v["i_" + k]; });
      var R = compute({ rows: rows, inc: inc, regime: v.regime, cy: v.cy || TB.year() });
      if (!R.items.length) return { empty: true };
      var m = T.money, t = R.tot;
      var tr = R.items.map(function (it) {
        var how = Object.keys(it.by).map(function (h) { return m(it.by[h]) + " against " + HEAD[h]; }).join("; ");
        return [it.yr, NAME[it.typ], m(it.amt), m(it.used) + (how ? " <small>(" + how + ")</small>" : ""), m(it.left), it.last + (it.typ === "spec" ? " <small>(unconfirmed)</small>" : ""), STAT[it.status] + "<br><small>" + it.note + "</small>"];
      });
      var exp = R.items.filter(function (it) { return it.left; }).sort(function (a, b) { return a.last < b.last ? -1 : 1; })
        .map(function (it) { return [it.last, NAME[it.typ] + " of " + it.yr, m(it.left)]; });
      var html = (R.warn.length ? "<p><b>Warnings</b></p><ul class=\"lc-w\">" + R.warn.map(function (w) { return "<li>" + w + "</li>"; }).join("") + "</ul>" : "") +
        (exp.length ? "<p><b>Expiry</b>: " + exp.map(function (e) { return e[2] + " " + e[1].toLowerCase() + " must be used by " + e[0]; }).join("; ") + ".</p>" : "");
      var csv = [["Loss year", "Type", "Amount", "Set off now", "Carried forward", "Last year to use", "Status"]].concat(R.items.map(function (it) { return [it.yr, NAME[it.typ], it.amt, it.used, it.left, it.last, STAT[it.status]]; }));
      return {
        verdict: "<em>" + m(t.setoff) + "</em> set off this year, " + m(t.carried) + " carried forward",
        sub: (t.lapsed ? m(t.lapsed) + " is lost or lapses. " : "") + "Tax year " + R.cy + ", " + (v.regime === "old" ? "old" : "new") + " regime.",
        rows: [["Set off this year", m(t.setoff)], ["Carried forward", m(t.carried)], ["Lost or lapsing", m(t.lapsed)]],
        table: { head: ["Loss year", "Type", "Amount", "Set off now", "Left", "Last year to use", "Status"], rows: tr },
        html: html,
        work: Object.keys(HEAD).map(function (h) { return ["Income left: " + HEAD[h], "", m(R.left[h])]; }),
        hint: "Information, not advice. This page follows the set-off rules as summarised on it; your returns and the Act decide the real position. Your list stays in this browser.",
        notes: ["Oldest losses are used first. This year's own losses are set off before brought-forward ones.", "Unabsorbed depreciation, losses from owning race horses and other special cases are not covered."],
        n: { setoff: t.setoff, carried: t.carried, lapsed: t.lapsed },
        items: R.items, csv: csv
      };
    }
  });
})();
