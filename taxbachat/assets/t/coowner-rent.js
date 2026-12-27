/* Co-owned rental: one let-out property, one sheet per owner (section 24(1) of the Income-tax Act, 2025). The annual
   value and the property tax come from TB.calc["rental-income-tax-calculator"] (rent-let.js, loaded by this page), run
   once on the whole property; this script splits them by share, takes each owner's 30% and own interest, and compares
   the money each owner holds with their share. The flat 30% is page data (tools/rent_arrears.py RATES). */
(function () {
  var T = TB.T, M = T.money, R = Math.round, L = TB.tax.L;
  var RENTAL = "rental-income-tax-calculator", D = (T.data() || {}).r || {};
  var pos = function (x) { return Math.max(0, +x || 0); };
  var pc = function (w) { return R(w * 10000) / 100 + "%"; };
  var signed = function (x) { return x < 0 ? "Loss " + M(-x) : x; };
  var stop = function (t) { return { empty: true, emptySub: t }; };

  TB.tool({
    calc: function (v) {
      if (!pos(v.rent) && !pos(v.exp)) return { empty: true };
      var all = T.list(v, "ro"), given = all.some(function (o) { return pos(o.rsh) > 0; });
      var os = given ? all.filter(function (o) { return pos(o.rsh) > 0; }) : all;
      if (os.length < 2) return stop("Add at least two owners with a share each.");
      if (given && all.some(function (o) { return !pos(o.rsh) && (pos(o.rint) || pos(o.rmt) || pos(o.rgot)); }))
        return stop("Enter a share for every owner who has other figures.");
      var tot = os.reduce(function (a, o) { return a + pos(o.rsh); }, 0);
      if (given && Math.abs(tot - 100) > 0.05) return stop("The shares add up to " + R(tot * 100) / 100 + "%. Enter shares that add up to 100%, or leave them all blank for equal shares.");
      var W = os.map(function (o) { return given ? pos(o.rsh) / tot : 1 / os.length; });
      var add = function (k) { return os.reduce(function (a, o) { return a + pos(o[k]); }, 0); };

      var mt = add("rmt"), g = v._given || {}, months = g.months ? v.months : 12, unreal = pos(v.unreal);
      var h = TB.calc[RENTAL]({ rent: pos(v.rent), months: months, exp: pos(v.exp), unreal: unreal, mtax: mt, "int": 0, salary: 0, other: 0, ded: 0, bf: 0, pre: 0, age: 0,
        _given: { months: true, exp: pos(v.exp) > 0 } });
      if (h.empty) return stop(h.emptySub);
      var av = h.n.av, nav = h.n.nav, taxOff = av - nav, rentIn = R(pos(v.rent) * months - unreal), jint = pos(v.jint);

      var per = os.map(function (o, k) {
        var w = W[k], myNav = R(nav * w), off = R(myNav * D.ded), intr = R(jint * w + pos(o.rint)), inc = myNav - off - intr, old = o.rreg === "old";
        return { i: k + 1, w: w, av: R(av * w), tx: R(taxOff * w), nav: myNav, off: off, intr: intr, inc: inc, old: old,
          use: inc < 0 && old ? Math.min(-inc, L.hpLoss) : 0, rent: rentIn * w, got: pos(o.rgot), paid: pos(o.rmt),
          extra: R(pos(o.rgot) - pos(o.rmt) - (rentIn - mt) * w) };
      });
      var sum = function (k) { return per.reduce(function (a, p) { return a + p[k]; }, 0); };
      var gotAll = sum("got"), settle = gotAll > 0 && Math.abs(gotAll - rentIn) <= Math.max(2, per.length);

      var verdict = per.length <= 3
        ? per.map(function (p) { return "Owner " + p.i + " reports " + (p.inc < 0 ? "a loss of " : "") + "<em>" + M(Math.abs(p.inc)) + "</em>"; }).join(", ")
        : "The rent is reported by <em>" + per.length + " owners</em>, each on their own share";
      var sub = "Income from house property for the year, each owner in their own return" + (given ? "" : ", on equal shares as none were entered") + ". Together: " + (sum("inc") < 0 ? "a loss of " + M(-sum("inc")) : M(sum("inc"))) + ".";

      var head = ["", "Share", "Annual value", "Property tax", "30%", "Interest", "To report"];
      var rowsT = per.map(function (p) { return { cells: ["Owner " + p.i, pc(p.w), p.av, p.tx, p.off, p.intr, signed(p.inc)] }; });
      var foot = ["All owners", "100%", sum("av"), sum("tx"), sum("off"), sum("intr"), signed(sum("inc"))];

      var work = [["Annual value, whole property", "Worked out as on the rental income tax calculator", av]];
      if (taxOff) work.push(["Less property tax paid by the owners", "Off the whole property’s value first, then split", -taxOff]);
      per.forEach(function (p) {
        var who = "Owner " + p.i;
        work.push([who + ": value after property tax", pc(p.w) + " of " + M(nav), p.nav], [who + ": less 30%", "Of their own part; no bills needed", -p.off]);
        if (p.intr) work.push([who + ": less interest", "Their part of the joint loan and any loan of their own", -p.intr]);
        work.push([who + ": to report", p.inc < 0 ? "A minus sign is a loss" : "Income from house property", p.inc]);
      });

      var hint = [], notes = [];
      if (v.deed === "no") hint.push("<b>Settle the shares first.</b> Separate reporting needs a definite and ascertainable share. Without one, the owners could be taxed together as an association of persons. The split here is only an example.");
      if (settle) {
        per.forEach(function (p) {
          if (p.extra > 1) hint.push("<b>Owner " + p.i + " holds " + M(p.extra) + " more than their share</b> of the rent less property tax.");
          if (p.extra < -1) hint.push("<b>Owner " + p.i + " is " + M(-p.extra) + " short of their share.</b>");
        });
        if (per.some(function (p) { return Math.abs(p.extra) > 1; })) hint.push("Who holds the money doesn’t change who reports it.");
      } else if (gotAll > 0) hint.push("<b>The rent received doesn’t add up.</b> The owners’ amounts come to " + M(gotAll) + ", but the rent is " + M(rentIn) + ". Enter amounts before any TDS to see who owes whom.");
      per.forEach(function (p) {
        if (p.inc >= 0) return;
        hint.push("<b>Owner " + p.i + "’s loss.</b> " + (p.old
          ? "Up to " + M(p.use) + " can reduce their other income this year in the old regime" + (-p.inc > p.use ? "; " + M(-p.inc - p.use) + " carries forward" : "") + ". The yearly limit is counted for each owner."
          : "In the new regime it can’t reduce their other kinds of income or carry forward."));
      });
      if (months < 12 && pos(v.exp) * 12 > pos(v.rent) * 12 - unreal) notes.push("The property was empty for part of the year and its rent was also below what it could fetch. The annual value here is the rent you got; the vacancy and unpaid rent checker shows the stricter reading.");
      if (unreal) notes.push("The unpaid rent is left out on your word. It has to meet every condition of rule 21.");
      if (mt > av) notes.push("Property tax is counted only up to the annual value.");
      notes.push("Property tax is taken off the property’s value and then split by share, even if one owner paid it all. The Act does not deal with one owner paying another’s part, so check a large difference with an adviser.");
      notes.push("Interest follows the borrower: an owner with no loan has none to deduct. If one owner repays another’s part of a joint loan, check who can claim it.");

      var n = { owners: per.length, av: av, nav: nav, total: sum("inc"), settle: settle ? 1 : 0 };
      per.forEach(function (p) { n["o" + p.i] = p.inc; n["o" + p.i + "off"] = p.off; n["o" + p.i + "int"] = p.intr; n["o" + p.i + "use"] = p.use; n["o" + p.i + "extra"] = p.extra; });
      var strip = function (c) { return typeof c === "number" ? c : T.strip(String(c)); };
      return {
        verdict: verdict, sub: sub, table: { head: head, rows: rowsT, foot: foot }, hint: hint.join("<br>"), work: work, notes: notes, n: n,
        csv: [["Owner"].concat(head.slice(1))].concat(rowsT.map(function (r) { return r.cells.map(strip); })).concat([foot.map(strip)]),
        next: "<div class=\"nx\"><p><b>Next steps</b></p><ul><li>Each owner enters their own share, not the whole rent, in the house property part of their return, with the co-owners’ details it asks for.</li>" +
          "<li>See the tax on one owner’s share with the <a href=\"../" + RENTAL + "/\">rental income tax calculator</a>.</li>" +
          (v.deed === "no" ? "<li>See how a group is taxed with the <a href=\"../aop-boi-member-tax-calculator/\">AOP and BOI calculator</a>.</li>" : "") + "</ul></div>"
      };
    }
  });
})();
