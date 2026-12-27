/* Gold into an electronic gold receipt or back (tools/gold_egr.py). Income-tax Act, 2025: section 70(1)(y), no gain on the conversion;
   section 73(1) Table Sl. Nos. 23 and 24, cost carried over; section 2(101)(c)(B)(XI), (XII), earlier holding counted. A receipt sold is
   taken as a listed security (12 months), with the 24-month answer shown when it differs. Tax: TB.prop.extra. */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, CUT = "2024-07-23", ACT25 = "2026-04-01", START = "2023-04-01", CAP = 1e13;
  var pos = function (x) { return x > 0 && x <= CAP ? +x : 0; };
  var LT = TB.tax.SPECIAL.filter(function (s) { return s.key === "ltcg112"; })[0].rate * 100 + "%";
  var empty = function (s) { return { empty: true, emptySub: s }; };

  P.add("gold-egr-conversion-cost", {
    calc: function (v) {
      var g2e = v.dir !== "e2g", was = g2e ? "gold" : "receipt", now = g2e ? "receipt" : "gold", lots = [], bad = "", cost = 0, grams = 0, noG = false;
      T.list(v, "lt").forEach(function (r, i) {
        var c = pos(r.ltc), d = P.valid(r.ltd) ? r.ltd : "", g = pos(r.ltg);
        if (!c && !d) return;
        if (!c || !d) bad = bad || "Enter both the date and the cost for lot " + (i + 1) + ".";
        if (P.valid(v.cdate) && d > v.cdate) bad = bad || "Lot " + (i + 1) + " is dated after the conversion. Enter an earlier date.";
        if (!g) noG = true;
        cost += c; grams += g;
        lots.push({ c: c, d: d, g: g });
      });
      if (!lots.length || !P.valid(v.cdate)) return empty("Enter the conversion date, and the date and cost of what you held.");
      if (bad) return empty(bad);

      var months = g2e ? 12 : 24, sale = P.valid(v.sdate) && pos(v.sprice) > 0, notes = [], hint = [], old = v.cdate < START;
      if (sale) {
        if (v.sdate < v.cdate) return empty("The sale is dated before the conversion. Enter a later sale date.");
        if (v.sdate < CUT || P.fy(v.sdate) > P.LATEST) return empty("Enter a sale date from 23 July 2024 to 31 March " + (P.LATEST + 1) + ", the dates this preview covers.");
        if (noG && lots.length > 1) return empty("Enter the grams in each lot, to split the sale price between them.");
      }

      // Each lot's share of the sale by weight; long-term and short-term added up apart. A short-term loss comes off a long-term gain.
      function price(mo) {
        var L = 0, S = 0;
        var gains = lots.map(function (x) {
          var w = lots.length > 1 ? x.g / grams : 1, g = (v.sprice - pos(v.scost)) * w - x.c, lt = P.longer(x.d, v.sdate, mo);
          if (lt) L += g; else S += g;
          return { g: g, lt: lt };
        });
        var l = L, s = S;
        if (s < 0) { l += s; s = 0; }
        return { L: L, S: S, gains: gains, tax: P.extra(P.income(v, P.yearName(P.fy(v.sdate))), { ltcg112: Math.max(0, l), other: Math.max(0, s) }).tax };
      }

      var out = { n: { cost: Math.round(cost), old: old ? 1 : 0, gain: null, tax: null, tax24: null } }, one = lots.length === 1;
      if (old) {
        out.verdict = "Your conversion <em>may be too early</em> for the no-tax rule";
        out.sub = "As we understand it, the rule in the 1961 Act began with conversions from 1 April 2023. Check this one with a chartered accountant.";
      } else {
        out.verdict = "No tax on the conversion. Your " + now + " keeps the cost of <em>" + M(cost) + "</em>";
        out.sub = one ? "It counts as held since " + P.day(lots[0].d) + ", when you bought the " + was + "." : "Each lot keeps its own cost and date, as in the table.";
      }
      out.rows = [["Tax on the conversion", old ? "Not settled" : "None"], ["Cost of the " + now, Math.round(cost)]];
      var head = ["Lot", "Held since", "Cost carried over", "Long-term if sold after"], trows, work = [["Cost of the " + was, one ? "What you paid" : lots.length + " lots added up", Math.round(cost)]];
      trows = lots.map(function (x, i) { return { cells: [(i + 1) + (x.g ? ". " + x.g + " g" : ""), P.day(x.d), M(x.c), P.day(P.addMonths(x.d, months))] }; });

      if (sale && old) notes.push("The sale is not worked out, because the cost depends on how the conversion was treated.");
      else if (sale) {
        var a = price(months), gain = a.L + a.S;
        out.n.gain = Math.round(gain); out.n.tax = a.tax;
        head.push("Gain or loss", "Kind");
        trows.forEach(function (r, i) { var g = a.gains[i]; r.cells.push((g.g < 0 ? "−" : "") + M(Math.abs(g.g)), g.lt ? "Long-term" : "Short-term"); });
        out.rows.push([gain < 0 ? "Loss on the later sale" : "Gain on the later sale", Math.round(Math.abs(gain))], ["Extra tax on that sale, with cess", a.tax]);
        work.push(["Sale price", "", v.sprice]);
        if (pos(v.scost)) work.push(["Costs of selling", "", -v.scost]);
        work.push([gain < 0 ? "Loss" : "Gain", "Sale price less costs and the carried cost", Math.round(gain)],
          ["Extra tax", a.L > 0 && a.S > 0 ? "Long-term at " + LT + ", short-term at slab rates" : a.L > 0 ? "Long-term, " + LT : a.S > 0 ? "Short-term, slab rates" : "No taxable gain", a.tax]);
        if (g2e) {
          var b = price(24);
          out.n.tax24 = b.tax;
          if (b.tax !== a.tax) {
            out.rows.push(["Extra tax if 24 months were needed", b.tax]);
            hint.push("<b>12 or 24 months?</b> The tax above treats the receipt as a listed security, long-term after 12 months. The Act does not name receipts. If 24 months applied, the tax would be " + M(b.tax) + ".");
          }
        }
        if (gain < 0) notes.push("A long-term loss can be set off only against long-term gains, and a short-term loss against any capital gain. File your return on time to carry it forward.");
      } else notes.push("Add a sale date and price to preview the tax on a later sale.");

      if (v.cdate < ACT25 && !old) notes.push("You converted before 1 April 2026, when the 1961 Act applied. As we understand it, section 47(viid) (now section 70(1)(y)) gave the same result.");
      if (lots.some(function (x) { return x.d < "2001-04-01"; })) notes.push("Some of this was bought before 1 April 2001. Whether its value on that date can be used instead is not worked out here.");
      if (g2e) notes.push("“Long-term if sold after” uses 12 months for a receipt sold on the exchange.");
      out.hint = hint.join("<br>");
      out.table = { head: head, rows: trows };
      out.work = work;
      out.notes = notes;
      out.next = "<p><b>What to do</b></p><ul><li>Write the original date and cost on the conversion papers.</li><li>Keep the first purchase bill" + (g2e ? ", the vault manager’s deposit record and the receipt" : " or contract note and the gold release record") +
        " until after you sell.</li><li>When you sell, use this cost and date. The broker’s statement may show the conversion date instead.</li></ul>";
      out.text = T.strip(out.verdict) + ". " + out.sub;
      out.csv = [["Item", "Value"]].concat(out.rows, [head], trows.map(function (r) { return r.cells; }));
      return out;
    }
  });
})();
