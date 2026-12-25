/* Business limits meter: how close this year's receipts (so far plus the rest expected) are to the limits of the
   presumptive scheme (section 58(2)), the tax audit (section 63), books of account (section 62) and GST registration
   (CGST Act section 22). Nothing here decides a limit itself: the rules are the shared ones, so the answer matches
   the tax audit checker, the books of account checker and the GST registration checker for the same facts.
     TB.auditRule (audit-rule.js)    the presumptive scheme's limit and profit, and the audit test;
     TB.booksRule (books-rule.js)    the books test, with this year's figures as one of the three years it looks at;
     TB.gstb.regLimit (gstb-lib.js)  the GST registration limit for the kind of supply and the state. */
(function () {
  var T = TB.T, B = TB.biz, G = TB.gstb, D = T.data() || {};
  var KINDS = ["goods", "svc", "mixed", "spec", "prof"];
  var pos = function (x) { return Math.max(0, +x || 0); };

  TB.tool({
    render: function (r, v, ctx) { B.show(ctx.form, KINDS.indexOf(v.kind) >= 0 ? v.kind : "goods"); },
    calc: function (v) {
      var K = KINDS.indexOf(v.kind) >= 0 ? v.kind : "goods", prof = K === "spec" || K === "prof";
      var sofar = pos(v.sofar), rest = pos(v.rest), total = sofar + rest;
      if (!total) return { empty: true, emptySub: "Enter your receipts so far this year and what you expect for the rest of it." };
      var share = Math.min(100, pos(v.cashp)) / 100, cash = Math.round(total * share);
      var lowP = prof || !v.cpay, ex = B.basic("new", 0, true), oth = pos(v.oth);
      var hasP = !!(v._given && v._given.profit);

      // Section 58(2) and 63: TB.auditRule, as the tax audit checker calls it.
      var base = { kind: prof ? "prof" : "biz", turnover: total, cash: cash, lowP: lowP, used: !prof && !!v.used,
        listed: K === "spec", basic: ex };
      var A0 = TB.auditRule(base), deemed = A0.deemed, scope = A0.scope;
      var profit = hasP ? +v.profit || 0 : deemed, known = hasP || scope;
      var ti = oth + Math.max(0, profit);
      var A = TB.auditRule(Object.assign({}, base, { profit: profit, ti: ti }));
      var lower = A.lower;

      // Section 62: TB.booksRule, with this year's figures as the year it looks at (they decide the next three years),
      // and the presumptive profit decides 62(2)(c) for this year.
      var Bk = D.books || {};
      var R = TB.booksRule({ kind: K === "spec" ? "spec" : prof ? "prof" : "biz", who: "ind",
        pres: scope ? (lower ? "less" : "at") : "no", yrs: [{ inc: known ? Math.max(0, profit) : 0, turn: total }],
        lim: Bk.lim, small: Bk.small });

      // GST registration (CGST Act section 22): TB.gstb.regLimit, as the GST registration checker calls it.
      var gKind = K === "goods" ? "goods" : K === "mixed" ? "both" : "services", GL = G.regLimit(gKind, v.state);

      // One line per limit: level 2 crossed, 1 close or read both ways, 0 within; fig null when the limit has no figure.
      var crossSt = function (lim, fig, so) {
        return fig > lim ? (so > lim ? [2, "Crossed already"] : [2, "Expected to cross this year"]) :
          fig > 0.9 * lim ? [1, "Close: within 10%"] : [0, "Within"];
      };
      var L = [];
      if (K === "prof") L.push({ name: "Presumptive scheme (section 58)", lim: null, fig: null, lv: 0, st: "Not open to this work" });
      else { var s1 = crossSt(A.plim, total, sofar); L.push({ name: "Presumptive scheme (section 58)", lim: A.plim, fig: total, lv: s1[0], st: s1[0] === 2 ? (s1[1] === "Crossed already" ? "Crossed already: out of the scheme" : "Expected to cross: out of the scheme") : s1[1] }); }
      var aSt = A.level === 2 ? "Audit needed" : A.level === 1 ? "Audit probably needed" :
        A.overT ? "Over, but excused while you declare the presumptive profit" : crossSt(A.lim, total, sofar)[1];
      L.push({ name: "Tax audit (section 63)", lim: A.lim, fig: total, lv: A.level ? 2 : A.overT ? 1 : crossSt(A.lim, total, sofar)[0], st: aSt });
      if (R.listed) L.push({ name: "Books of account (section 62)", lim: null, fig: null, lv: R.level,
        st: R.level === 2 ? "Always needed for a profession on the section 62(4) list" : "Probably needed: the Act doesn’t clearly excuse the presumptive scheme" });
      else {
        var bT = crossSt(R.tLim, total, sofar), bI = known ? crossSt(R.iLim, Math.max(0, profit), 0) : null;
        var bSt = function (s) { return s[0] === 2 ? (R.level === 1 ? "Crossed: books probably needed from 2027-28" : "Crossed: books from 2027-28") : s[1]; };
        L.push({ name: "Books: turnover (section 62)", lim: R.tLim, fig: total, lv: bT[0], st: bSt(bT) });
        L.push(known ? { name: "Books: income (section 62)", lim: R.iLim, fig: Math.max(0, profit), lv: bI[0], st: bSt(bI) } :
          { name: "Books: income (section 62)", lim: R.iLim, fig: null, lv: 0, st: "Enter your profit to check" });
        if (lower) L.push({ name: "Books this year (section 62(2)(c))", lim: null, fig: null, lv: 2, st: "Needed: you declare less than the presumptive profit" });
      }
      var g = crossSt(GL.limit, total, sofar);
      L.push({ name: "GST registration (CGST Act section 22)", lim: GL.limit, fig: total, lv: g[0], st: g[0] === 2 ? (g[1] === "Crossed already" ? "Crossed already: register within 30 days" : "Expected to cross: register within 30 days of crossing") : g[1] });

      var withFig = L.filter(function (x) { return x.lim != null && x.fig != null; });
      var nOver = withFig.filter(function (x) { return x.fig > x.lim; }).length, m = withFig.length;
      var verdict = nOver ? "<em>" + nOver + " of " + m + "</em> limits crossed" : "<em>No</em> limit crossed";
      var sub = "Receipts for 2026-27: " + T.money(total) + " (" + T.money(sofar) + " so far and " + T.money(rest) + " expected), " + T.pct(share) + " in cash.";

      var closest = withFig.filter(function (x) { return x.fig <= x.lim; }).sort(function (a, b) { return (a.lim - a.fig) - (b.lim - b.fig); })[0];
      var rows = [["Receipts for the year", total]];
      if (closest) rows.push(["Next limit", closest.name], ["Room left before it", closest.lim - closest.fig]);

      var meter = '<div class="blm">' + withFig.map(function (x) {
        var w = Math.max(0, Math.min(100, Math.round(x.fig / x.lim * 100)));
        return '<div class="blm-r"><div class="blm-t"><b>' + x.name + "</b><span>" + Math.round(x.fig / x.lim * 100) + "%</span></div>" +
          '<div class="bar2 blm-' + x.lv + '"><i style="width:' + w + '%"></i></div><small>' + x.st + "</small></div>";
      }).join("") + "</div>";

      // On screen: limit and room left (the meter below shows each status); the CSV has every column.
      var full = { head: ["Limit", "Limit amount", "Your figure", "Room left", "Status"],
        rows: L.map(function (x) { return [x.name, x.lim == null ? "" : x.lim, x.fig == null ? "" : x.fig, x.lim == null || x.fig == null ? "" : x.lim - x.fig, x.st]; }) };
      var table = { head: ["Limit", "Limit amount", "Room left"], rows: full.rows.map(function (r) { return [r[0], r[1], r[4] && r[3] === "" ? r[4] : r[3]]; }) };

      var hints = [];
      if (A.level === 1) hints.push("<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.");
      if (GL.grp !== "normal") hints.push("<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.");
      if (!v.state) hints.push("<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.");

      var notes = ["Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.",
        "Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).",
        "GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.",
        "A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b))."];

      var work = [["Receipts for the year", "So far plus expected", total], ["Received in cash", T.pct(share) + " of receipts", cash]];
      if (scope) work.push(["Presumptive profit", prof ? "50% of receipts" : "6% of receipts by bank or UPI, 8% of cash", deemed]);
      if (known) work.push(["Profit for the year", hasP ? "As you entered" : "Taken as the presumptive profit", profit]);
      work.push(["Total income", "Profit plus other income", known ? ti : ""], ["Basic exemption", "New regime", ex]);
      work.push(["Result", T.strip(verdict), ""]);

      return {
        verdict: verdict, sub: sub, rows: rows, html: meter, table: table, hint: hints.join(" "), notes: notes, work: work,
        n: { crossed: nOver, limits: m, total: total, plim: K === "prof" ? 0 : A.plim, alim: A.lim, audit: A.level,
          tlim: R.listed ? 0 : R.tLim, ilim: R.listed ? 0 : R.iLim, books: R.level, glim: GL.limit, deemed: scope ? deemed : 0,
          gst: g[0] === 2 ? 1 : 0 },
        share: "Business limits for 2026-27: " + nOver + " of " + m + " crossed.",
        csv: [full.head].concat(full.rows.map(function (r) { return r.map(function (c) { return typeof c === "number" ? c : T.strip(String(c)); }); }))
      };
    }
  });
})();
