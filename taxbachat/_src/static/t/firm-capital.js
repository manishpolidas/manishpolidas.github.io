/* Property or shares put into a firm as capital (tools/firm_capital.py): Income-tax Act, 2025, section 67(9) (old 45(3)): the
   amount recorded in the firm's books is the full value of consideration. Land and buildings: gain and tax from
   TB.calc["property-capital-gains-calculator"] (prop-sale.js), with the book value as the price. Others: TB.prop.extra. */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, pos = P.pos, CAP = 1e13, NIL = 1e-12;   // prop-sale needs a cost above zero; this one is lost in rounding
  var HOW = { flat: "Long-term, 12.5% without indexation", idx: "Long-term, 20% with indexation", slab: "Short-term, at your slab rates", none: "No taxable gain" };

  P.add("securities-capital-to-firm-or-llp", {
    calc: function (v) {
      var given = v._given || {}, need = [], fail = function (s) { return { empty: true, emptySub: s }; };
      if (!P.valid(v.pdate)) need.push("the date you got the asset");
      if (!(v.pcost > 0) && !given.pcost) need.push("what it cost you (0 if nothing)");
      if (!P.valid(v.sdate)) need.push("the date you put it into the firm");
      if (!(v.book > 0)) need.push("the value recorded in the firm’s books");
      if (need.length) return fail("Enter " + need.join(", ") + ".");
      if (v.sdate < v.pdate) return fail("Enter a date for the firm after the date you got the asset.");
      if (P.yearName(P.fy(v.sdate)) !== TB.tax.YEAR) return fail("Enter a date in tax year " + TB.tax.YEAR + " for the firm. This page uses that year’s rates.");
      var kind = v.kind || "un", prop = kind === "prop", book = Math.round(v.book), mkt = Math.round(pos(v.mkt)), sell = Math.round(pos(v.tcost));
      if (Math.max(book, mkt, sell, pos(v.pcost), pos(v.fmv01)) > CAP) return fail("Enter smaller amounts. One of these is too large to work with.");
      var lt = P.longer(v.pdate, v.sdate, kind === "ls" ? 12 : 24), pre01 = v.pdate < "2001-04-01";
      var cost = Math.round(pos(v.pcost)), used01 = false, base = P.income(v, TB.tax.YEAR);
      if (pre01 && !prop && pos(v.fmv01) > cost) { cost = Math.round(v.fmv01); used01 = true; }

      function at(value) {   // gain and tax if the firm records this value
        if (prop) {
          var o = {}, k;
          for (k in v) o[k] = v[k];
          o.acq = "buy"; o.idate = ""; o.tds = 0; o.stamp = 0; o.sprice = value; o.pcost = pos(v.pcost) || NIL;
          var r = TB.calc["property-capital-gains-calculator"](o);
          return r.empty ? { bad: r.emptySub } : { gain: r.n.idx ? r.n.gainIdx : r.n.gain, tax: r.n.tax, how: r.n.method, cost: Math.round(r.n.cost), imp: r.n.improvements, idx: r.n.idx ? r.n.idxCost : 0 };
        }
        var g = value - cost - sell;
        return { gain: g, tax: g > 0 ? P.extra(base, lt ? { ltcg112: g } : { other: g }).tax : 0, how: g > 0 ? (lt ? "flat" : "slab") : "none", cost: cost, imp: 0, idx: 0 };
      }
      var a = at(book);
      if (a.bad) return fail(a.bad);
      cost = a.cost;
      if (prop && pre01 && cost > Math.round(pos(v.pcost))) used01 = true;
      var m = mkt ? at(mkt) : null, loss = a.gain < 0, word = loss ? "Loss" : "Gain";

      var verdict = a.tax ? "Tax on putting it in: <em>" + M(a.tax) + "</em>" : "No tax on putting it in";
      var sub = "The firm recorded it at " + M(book) + ", so you have " + (a.gain ? (loss ? "a loss of " : "a gain of ") + M(Math.abs(a.gain)) : "no gain") + " in " + TB.tax.YEAR + (a.tax ? ". No money comes to you, but the tax is still due." : ".");
      var hint = [], notes = [], todo = [];
      if (m && mkt > book) hint.push("<b>Recorded below market value.</b> Section 67(9) uses the firm’s figure, but a low one can be questioned, and the firm could be asked about the gap. At market value your tax would be " + M(m.tax) + ". Get advice before you fix the figure.");
      if (m && mkt < book) hint.push("<b>Recorded above market value.</b> Your gain follows the higher figure in the books. At market value your tax would be " + M(m.tax) + ".");
      if (loss) notes.push("Section 67(9) speaks of “profits or gains”. Whether this loss can be set off is not something the section says, so get advice before you claim it.");
      if (kind === "ls") notes.push("Listed shares moved to a firm off the exchange carry no securities transaction tax, so as we read sections 196 and 198 the special rates and the yearly tax-free amount for listed shares do not apply. Short-term gains are at slab rates here.");
      if (used01) notes.push("The 1 April 2001 value is used as your cost, because it is higher than what you paid.");
      else if (pre01) notes.push("You got it before 1 April 2001. Its value on that date can replace the cost if higher: add it in the optional box.");
      if (prop && a.how === "idx") notes.push("Indexation gives the lower tax here, so it is used.");
      if (v.res === "nr") notes.push("You are a non-resident: foreign exchange rules, currency conversion and a tax treaty may change this.");

      var rows = [["Value that counts as your price", book], ["Your cost" + (a.idx ? ", indexed" : ""), (a.idx || cost + a.imp) + sell], [word, Math.abs(a.gain)], ["Tax on the gain", a.tax]];
      var head = ["If the firm records", "Value", "Gain or loss", "Your tax"], trows = [], line = function (name, value, x, hi) {
        if (!x.bad) trows.push({ cls: hi ? "hi" : "", cells: [name, M(value), (x.gain < 0 ? "Loss of " : "") + M(Math.abs(x.gain)), M(x.tax)] });
      };
      if (cost > 0) line("Your cost", cost, at(cost));
      line("The value you entered", book, a, true);
      if (m) line("Market value", mkt, m);
      var work = [["Value in the firm’s books", "Counts as your price (section 67(9)(b))", book], [used01 ? "Cost: the 1 April 2001 value" : "Cost", a.idx ? "With improvements, indexed" : "What you paid", -(a.idx || cost)]];
      if (a.imp && !a.idx) work.push(["Improvements", "", -a.imp]);
      if (sell) work.push(["Costs of the transfer", "", -sell]);
      work.push([word, HOW[a.how], a.gain], ["Tax on the gain", "Extra tax on your income, with cess", a.tax]);

      todo.push("Show the gain in your return for " + TB.tax.YEAR + ", with " + M(book) + " as the sale value.");
      if (a.tax) todo.push("Set the tax aside now and check advance tax: the firm does not pay you for the asset.");
      todo.push("Get a copy of the firm’s capital account entry, the partnership deed or LLP agreement, and a valuation.");
      todo.push("Ask the firm to note " + M(book) + " and " + P.day(v.sdate) + ". They are normally its starting cost and date for a later sale.");
      return {
        verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: { head: head, rows: trows }, work: work, notes: notes,
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { cost: cost, gain: a.gain, tax: a.tax, lt: lt ? 1 : 0, how: a.how, taxMkt: m ? m.tax : -1 },
        text: T.strip(verdict) + ". " + T.strip(sub), csv: [["Item", "Value"]].concat(rows, [head], trows.map(function (r) { return r.cells; }))
      };
    }
  });
})();
