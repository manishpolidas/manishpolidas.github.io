/* Startup tax holiday planner: section 140 of the Income-tax Act, 2025 (old 80-IAC). A company or LLP incorporated
   from 1 April 2016 to 31 March 2030, with the Inter-Ministerial Board certificate, deducts 100% of the profit of its
   eligible business for any three consecutive tax years out of the ten beginning with the year it was incorporated
   (section 140(1)-(2), (16)(b)), in each year its turnover is within the limit (three hundred crore from 1 April 2026,
   Finance Act, 2026, section 46). Blocks are tried from 2026-27 on (earlier years can't be chosen now), or run on from
   an 80-IAC block already started. A loss in the block is set off against the block's later years (section 140(7)).
   Tax with and without the deduction: a company at TB.tax.ENTITY.company, with minimum alternate tax on book profit
   (taken as the profit) at TB.tax.STARTUP.mat and no credit (section 206(1) as amended); an LLP at
   TB.tax.ENTITY.firm, with alternate minimum tax at TB.tax.AMT.rate on the profit with the deduction added back
   (section 206(2)), the excess being credit for later years. Surcharge with marginal relief, then cess. */
(function () {
  var T = TB.T, M = T.money;
  var NOW = 2026;
  var yr = function (y) { return y + "-" + String(y + 1).slice(2); };
  var span = function (a, b) { return a === b ? yr(a) : yr(a) + " to " + yr(b); };

  // base(x) plus surcharge by the highest line passed, with marginal relief at each line, then cess (as amt.js).
  function withSur(x, base, sur) {
    if (!(x > 0)) return 0;
    var surAt = function (y) { var s = 0; sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = base(x) * (1 + surAt(x));
    sur.forEach(function (l) { if (l[0] > 0 && x > l[0]) tot = Math.min(tot, base(l[0]) * (1 + surAt(l[0])) + (x - l[0])); });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }

  TB.tool({
    calc: function (v) {
      var S = TB.tax.STARTUP, A = TB.tax.AMT, E = TB.tax.ENTITY;
      var ent = v.ent === "llp" ? "llp" : v.ent === "other" ? "other" : "co";
      var inc = v.inc === "pre" ? S.incFrom - 1 : v.inc === "post" ? S.incBefore : +v.inc || 0;
      var cert = v.cert === "applied" ? "applied" : v.cert === "no" ? "no" : "yes";
      var top = S.incBefore - 1 + S.window - 1, years = [], y;
      for (y = NOW; y <= top; y++) years.push(y);
      var prof = {}, any = false;
      years.forEach(function (y) { prof[y] = Math.round(+v["p" + y] || 0); if (v._given && v._given["p" + y]) any = true; });
      if (!any) return { empty: true, emptySub: "Enter the expected profit for each tax year." };
      var over = +v.over || 0, prior = +v.prior || 0;
      var s200 = ent === "co" && !!v.s200;

      var winFrom = inc, winTo = inc + S.window - 1;
      var why = [];
      if (ent === "other") why.push("only a company or an LLP can claim it (section 140(16)(b))");
      if (inc < S.incFrom || inc >= S.incBefore) why.push("it must be incorporated on or after 1 April " + S.incFrom + " and before 1 April " + S.incBefore + " (section 140(16)(b)(i))");
      if (v.split) why.push("a business formed by splitting up or reconstructing one that existed, or with used plant over 20%, is left out (section 140(3))");
      if (s200) why.push("the 22% rate of section 200 is worked out without this deduction");
      var ok = !why.length;

      // Tax on income x: a company's normal tax, a firm's (LLP) tax, MAT and AMT.
      var co = E.company, fm = E.firm;
      var normal = function (x) { return ent === "llp" ? withSur(x, function (z) { return z * fm.rate; }, fm.sur) : withSur(x, function (z) { return z * co.rate; }, co.sur); };
      var minTax = function (x) { return ent === "llp" ? withSur(x, function (z) { return z * A.rate; }, fm.sur) : withSur(x, function (z) { return z * S.mat; }, co.sur); };
      var turnOk = function (y) { return !over || y < over; };

      // One block from start s: deductions with the block's losses set off, and the tax each way.
      function block(s) {
        var carry = 0, rows = [], ded = 0, without = 0, withH = 0, credit = 0, minPaid = 0;
        for (var y = s; y < s + S.years; y++) {
          var p = prof[y] || 0, d = 0, note = "";
          if (y < NOW) { rows.push({ y: y, p: null, d: 0, note: "Claimed under 80-IAC", t0: 0, t1: 0 }); continue; }
          if (y > winTo) break;
          if (!turnOk(y)) note = "Turnover over the limit";
          if (p < 0) { carry += -p; note = note || "Loss: set off in the block"; }
          else { var net = Math.max(0, p - carry); carry = Math.max(0, carry - p); if (turnOk(y)) d = net; }
          var t0 = normal(p), reg = normal(p - d), mt = d > 0 ? minTax(p) : 0;
          var t1 = Math.max(reg, mt);
          if (mt > reg) { minPaid += mt - reg; if (ent === "llp") credit += mt - reg; }
          ded += d; without += t0; withH += t1;
          rows.push({ y: y, p: p, d: d, note: note, t0: t0, t1: t1 });
        }
        return { s: s, rows: rows, ded: ded, without: without, withH: withH, saved: without - withH, credit: credit, minPaid: minPaid };
      }

      var blocks = [], fixed = prior && prior >= inc && prior <= winTo - S.years + 1;
      if (fixed) blocks.push(block(prior));
      else for (var s = Math.max(NOW, winFrom); s <= winTo - S.years + 1; s++) blocks.push(block(s));
      var best = null;
      blocks.forEach(function (b) { if (!best || b.saved + b.credit > best.saved + best.credit) best = b; });

      var cap = T.lakh(S.turnover), minName = ent === "llp" ? "alternate minimum tax (AMT)" : "minimum alternate tax (MAT)";
      var verdict, sub, hints = [], notes = [];
      if (!ok) {
        verdict = "This business <em>can’t claim</em> the startup deduction";
        sub = "Because " + why.join("; and ") + ".";
      } else if (!best || !best.rows.some(function (r) { return r.y >= NOW; })) {
        verdict = "<em>No three-year block</em> is left to choose";
        sub = prior ? "Your block that began in " + yr(prior) + " ended before 2026-27." :
          "Your ten years run from " + span(winFrom, winTo) + ", and a block starting in 2026-27 or later would run past them. Years before 2026-27 can’t be claimed now unless you claimed them in those years’ returns.";
      } else {
        var end = best.s + S.years - 1;
        verdict = (fixed ? "Your block: " : "Best block: ") + "<em>" + span(best.s, end) + "</em>, saving " + M(best.saved);
        sub = "A deduction of " + M(best.ded) + " in those years. Tax falls from " + M(best.without) + " to " + M(best.withH) +
          (best.minPaid ? ", because " + minName + " of " + M(best.minPaid) + " is still due" : "") + "." +
          (best.credit ? " The " + M(best.credit) + " of AMT is credit for later years." : "");
        if (cert !== "yes") hints.push("<b>Certificate first.</b> The deduction needs the Inter-Ministerial Board’s certificate of eligible business (section 140(16)(b)(iii)). " + (cert === "applied" ? "Yours is pending: this plan holds only if it is granted." : "Apply on the Startup India portal: without it there is no deduction."));
        if (ent === "co" && best.minPaid) hints.push("<b>MAT takes back much of it.</b> A company pays " + T.pct(S.mat) + " of book profit, plus surcharge and cess, when its normal tax is lower (section 206(1)). The Finance Act, 2026 made MAT a final tax in the old regime, with no credit: this plan counts it as a cost. Book profit is taken as your profit; yours may differ.");
        if (ent === "llp" && best.credit) hints.push("<b>AMT comes back later.</b> An LLP pays " + T.pct(A.rate) + " of its profit with the deduction added back (section 206(2)). The excess over regular tax is credit, set off in later years when regular tax is more than AMT, for up to " + A.carryYears + " tax years.");
      }
      if (ok && over && over <= winTo) notes.push("Turnover over " + cap + " from " + yr(over) + ": those years get no deduction but still count as part of a block.");
      if (ok && !fixed && winFrom < NOW) notes.push("Your window began in " + yr(winFrom) + ". Years before 2026-27 can’t be chosen now; if you already claimed 80-IAC, say so under “Already claiming under 80-IAC?”.");
      if (ok && prior && !fixed) notes.push("The 80-IAC year you entered is outside your window, so it was ignored.");
      notes.push("The accounts must be audited and the report filed in Form No. 32 by the specified date of section 63 (section 140(8), rule 66).");
      notes.push("Tax is on this business’s profit alone, at " + (ent === "llp" ? T.pct(fm.rate) + " for an LLP" : T.pct(co.rate) + " for a company") + ", with surcharge and cess.");

      var table = null, csv = [["Tax year", "Profit", "Deduction", "Tax without", "Tax with"]];
      if (ok && best) {
        table = { head: ["Block", "Deduction", "Tax without it", "Tax with it", "Saved"], rows: blocks.map(function (b) {
          return { cls: b === best ? "hi" : "", cells: [span(b.s, b.s + S.years - 1), b.ded, b.without, b.withH, b.saved] };
        }) };
        best.rows.forEach(function (r) { csv.push([yr(r.y), r.p === null ? "" : r.p, r.d, r.t0, r.t1]); });
      }
      var work = [];
      if (ok && best) best.rows.forEach(function (r) {
        if (r.p === null) work.push([yr(r.y), "Before 2026-27: " + r.note, ""]);
        else work.push([yr(r.y) + ": profit " + M(r.p), (r.note ? r.note + ". " : "") + "Deduction " + M(r.d) + "; tax " + M(r.t0) + " without, " + M(r.t1) + " with it", r.t0 - r.t1]);
      });
      if (work.length) work.push(["Tax saved in the block", best.credit ? "Plus " + M(best.credit) + " AMT credit for later" : "", best.saved]);

      var rows = [["Ten-year window", ok ? span(winFrom, winTo) : "Not eligible"]];
      if (ok && best) {
        rows.push(["Deduction in the block", best.ded], ["Tax saved", best.saved]);
        if (best.minPaid) rows.push([ent === "llp" ? "AMT paid over regular tax" : "MAT still due", best.minPaid]);
        if (best.credit) rows.push(["AMT credit for later years", best.credit]);
      }

      return {
        verdict: verdict, sub: sub, rows: rows, table: table, work: work, hint: hints.join(" "), notes: notes,
        n: { ok: ok ? 1 : 0, start: ok && best ? best.s : 0, ded: ok && best ? best.ded : 0, saved: ok && best ? best.saved : 0,
          without: ok && best ? best.without : 0, withH: ok && best ? best.withH : 0, credit: ok && best ? best.credit : 0,
          min: ok && best ? best.minPaid : 0, blocks: ok ? blocks.length : 0 },
        share: T.strip(verdict) + ". " + T.strip(sub),
        csv: csv
      };
    }
  });
})();
