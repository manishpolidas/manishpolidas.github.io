/* Depreciation and sale of a business asset: one block of assets through tax year 2026-27 under the Income-tax Act,
   2025. Depreciation at the block's rate on its written-down value, half the rate for an asset bought in the year and
   used for under 180 days (section 33(3), (4)); the sale price comes off the block, not below nil (section 41(1)(c)),
   first from the value at the full rate, then from the half-rate additions (as the return's depreciation schedule);
   a sale above the block plus expenses is a short-term capital gain (section 74(2)); a block that ends gives a
   short-term gain or loss and no depreciation (section 74(3)). The 180 days, the 50% and the rates come from
   tools/business_asset_sale.py through TB.T.data(). */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, BL = {};
  D.blocks.forEach(function (b) { BL[b.k] = b; });
  var DAY = 864e5;
  function utc(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    if (!m) return NaN;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]), d = new Date(t);
    return d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] ? t : NaN;
  }
  var amt = function (x) { return Math.max(0, Math.round(+x || 0)); };

  TB.tool({
    calc: function (v) {
      var open = amt(v.open), a = [amt(v.a1), amt(v.a2)], dt = [v.d1, v.d2];
      var sale = amt(v.sale), exp = amt(v.exp), ended = v.left === "none";
      if (!open && !a[0] && !a[1] && !sale) return { empty: true, emptySub: "Enter the block’s value, an asset you bought or a sale." };
      var y0 = utc(R.yFrom), y1 = utc(R.yTo), full = 0, half = 0, used = [];
      for (var i = 0; i < 2; i++) {
        if (!a[i]) { used.push(null); continue; }
        if (!dt[i]) return { empty: true, emptySub: "Enter the date each asset you bought was first put to use." };
        var d = utc(dt[i]);
        if (isNaN(d) || d < y0 || d > y1)
          return { empty: true, emptySub: "This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027." };
        var days = Math.round((y1 - d) / DAY) + 1;
        used.push(days);
        if (days < R.halfDays) half += a[i]; else full += a[i];
      }
      var b = BL[v.block] || BL.pm15, rate = b.rate, hr = rate * R.halfPct / 100;
      var B = full + half, value = open + B;
      var dep = 0, depF = 0, depH = 0, close = 0, gain = 0, baseF = 0, baseH = 0, cut = Math.min(sale, value);
      var kind;                                  // "dep", "gain", "nil", "end"
      if (ended) { kind = "end"; gain = sale - exp - value; }
      else if (sale - exp - value > 0) { kind = "gain"; gain = sale - exp - value; }
      else if (sale >= value) kind = "nil";
      else {
        kind = "dep";
        baseF = open + full - sale; baseH = half;
        if (baseF < 0) { baseH += baseF; baseF = 0; }
        depF = Math.round(baseF * rate / 100); depH = Math.round(baseH * hr / 100);
        dep = depF + depH; close = baseF + baseH - dep;
      }

      var verdict, sub;
      if (kind === "dep") {
        verdict = "Depreciation for 2026-27: <em>" + M(dep) + "</em>";
        sub = "The block’s value on 31 March 2027 is " + M(close) + ", the start for next year.";
      } else if (gain > 0) {
        verdict = "Short-term capital gain: <em>" + M(gain) + "</em>";
        sub = kind === "end"
          ? "Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3))."
          : "The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).";
      } else if (gain < 0) {
        verdict = "Short-term capital loss: <em>" + M(-gain) + "</em>";
        sub = "Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).";
      } else if (kind === "end") {
        verdict = "No gain or loss: the block ends";
        sub = "Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).";
      } else {
        verdict = "No depreciation and no gain for 2026-27";
        sub = "The sale price used up the block’s value, but not its value and the selling expenses together.";
      }

      var rows = [["Rate for this block", rate + "%"]];
      if (kind === "dep") rows.push(["Depreciation for 2026-27", dep]);
      rows.push(["Written-down value on 31 March 2027", close]);
      if (gain > 0) rows.push(["Short-term capital gain", gain]);
      if (gain < 0) rows.push(["Short-term capital loss", -gain]);

      var work = [["Written-down value on 1 April 2026", "As you entered", open]];
      ["First asset bought", "Second asset bought"].forEach(function (l, j) {
        if (used[j] !== null) work.push([l, used[j] + (used[j] < R.halfDays ? " days in use: half rate" : " days in use: full rate"), a[j]]);
      });
      if (kind === "dep") {
        if (sale) work.push(["Less: sale price", "Section 41(1)(c)", -cut]);
        work.push(["Depreciation at the full rate", M(baseF) + " × " + rate + "%", depF]);
        if (baseH) work.push(["Depreciation at half the rate", M(baseH) + " × " + hr + "%", depH]);
        work.push(["Written-down value on 31 March 2027", "Section 41(1)(c)", close]);
      } else {
        work.push(["Sale price", "As you entered", sale]);
        work.push(["Less: selling expenses", "Section 74(2)(a)", -exp]);
        work.push(["Less: the block’s value with the assets bought", kind === "end" ? "Section 74(3)(a)" : "Section 74(2)(b) and (c)", -value]);
        work.push([gain < 0 ? "Short-term capital loss" : "Short-term capital gain", "", gain]);
      }

      var notes = [];
      if (kind === "dep") notes.push("Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).");
      if (kind === "dep" && half) notes.push("The sale price is taken first from the value at the full rate, then from the assets used under " + R.halfDays + " days, as the return’s depreciation schedule has done.");
      if (kind === "gain" || kind === "nil") notes.push("The block stays, at nil: it gets depreciation again only once you buy assets of this kind.");
      if (gain) notes.push("A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).");
      if (kind === "nil") notes.push("Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).");

      return {
        verdict: verdict, sub: sub, rows: rows, work: work, notes: notes,
        n: { dep: dep, close: close, gain: gain > 0 ? gain : 0, loss: gain < 0 ? -gain : 0, full: full, half: half,
             depF: depF, depH: depH, rate: rate, ended: ended ? 1 : 0 },
        csv: [["Item", "Value"]].concat(rows.map(function (r) { return [r[0], r[1]]; }))
      };
    }
  });
})();
