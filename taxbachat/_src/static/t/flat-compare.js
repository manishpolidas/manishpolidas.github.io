/* Flat price comparer: up to three flats, the full cost of each (price, GST, charges, stamp duty) over its carpet area.
   Every price, charge and GST rate is the visitor's. Results say "Flat 1"; the visitor's own names go on the page
   through TB.labelSwap (label-swap.js). */
(function () {
  var T = TB.T, M = T.money, IDS = ["a", "b", "c"];
  var pos = function (x) { return Math.max(0, +x || 0); };
  var stop = function (t) { return { empty: true, emptySub: t }; };
  var area = function (x) { return (Math.round(x * 10) / 10).toLocaleString("en-IN") + " sq ft"; };
  var pc = function (x) { return Math.round(x * 10) / 10 + "%"; };
  var BASIS = { sup: "super built-up", blt: "built-up", cpt: "carpet" };

  // One flat: null if untouched, {miss} if something is still to be typed, {bad} if the figures can't be right.
  function flat(v, p, k) {
    var g = function (f) { return pos(v[p + "_" + f]); };
    var name = "Flat " + (k + 1), price = g("price"), quoted = g("area"), cpt = g("cpt"), load = g("load"), bas = v[p + "_bas"] || "sup", per = v[p + "_pm"] === "sqft";
    if (!price && !quoted && !cpt) return null;
    if (!price) return { miss: "Enter the price of " + name + "." };
    var how = "as you entered it";
    if (bas === "cpt") {
      if (quoted && cpt && Math.abs(quoted - cpt) > 0.5) return { bad: "Check " + name + ": its quoted area is marked as carpet area, but the carpet area you entered is different. Enter one of them, or change what the quoted area is." };
      quoted = cpt = quoted || cpt;
    } else if (!cpt && quoted && v._given[p + "_load"]) {
      if (load > 200) return { bad: "Check " + name + ": a loading of " + pc(load) + " would make the quoted area more than three times the carpet area." };
      cpt = quoted / (1 + load / 100);
      how = area(quoted) + " ÷ (1 + " + pc(load) + " loading)";
    }
    if (!cpt) return { miss: "Enter the carpet area of " + name + ", or its quoted area and loading." };
    if (quoted && cpt > quoted + 0.5) return { bad: "Check " + name + ": the carpet area is larger than the " + BASIS[bas] + " area. Carpet area is the smaller one." };
    if (per && !quoted) return { miss: "Enter the area the price of " + name + " is quoted on." };
    if (g("gst") > 100 || g("cgst") > 100) return { bad: "Check " + name + ": GST is a per cent, such as 5, not an amount in rupees." };
    var base = per ? price * quoted : price, gst = base * g("gst") / 100, chg = g("chg"), cg = chg * g("cgst") / 100, reg = g("reg");
    var total = base + gst + chg + cg + reg;
    return { k: k + 1, name: name, per: per, price: price, quoted: quoted, bas: bas, cpt: cpt, how: how, base: base, gst: gst, gp: g("gst"), chg: chg, cg: cg, cp: g("cgst"), reg: reg,
      total: total, rate: total / cpt, ask: quoted ? base / quoted : null, load: quoted && bas !== "cpt" ? (quoted / cpt - 1) * 100 : null };
  }

  TB.tool({
    calc: function (v) {
      var all = IDS.map(function (p, k) { return flat(v, p, k); }).filter(Boolean);
      if (!all.length) return stop("Enter the price and area of at least two flats to compare them.");
      var bad = all.filter(function (f) { return f.bad; })[0];
      if (bad) return stop(bad.bad);
      var miss = all.filter(function (f) { return f.miss; }), fs = all.filter(function (f) { return !f.miss; });
      if (!fs.length) return stop(miss[0].miss);

      var rank = fs.slice().sort(function (x, y) { return x.rate - y.rate; }), best = rank[0], next = rank[1];
      var low = fs.slice().sort(function (x, y) { return x.total - y.total; })[0];
      var tied = rank.filter(function (f) { return Math.round(f.rate) === Math.round(best.rate); });
      var verdict, sub;
      if (fs.length === 1) {
        verdict = "Flat " + best.k + " really costs <em>" + M(best.rate) + "</em> per carpet sq ft";
        sub = M(best.total) + " in all, for " + area(best.cpt) + " of carpet area. Add another flat to compare.";
      } else if (tied.length > 1) {
        var nm = tied.map(function (f) { return f.name; });
        verdict = nm.slice(0, -1).join(", ") + " and " + nm[nm.length - 1] + " <em>cost the same</em>: " + M(best.rate) + " per carpet sq ft";
        sub = "Every cost you entered is counted. Choose on location, layout and the builder’s record.";
      } else {
        verdict = "<em>" + best.name + "</em> is the cheapest for the space you can use: " + M(best.rate) + " per carpet sq ft";
        sub = "That is " + M(next.rate - best.rate) + " a sq ft less than " + next.name + ". " +
          (low === best ? "It also has the lowest total, " + M(best.total) + "." : low.name + " has the lowest total, " + M(low.total) + ", but gives you less space for the money.");
      }

      var head = [""].concat(rank.map(function (f) { return f.name; }));
      var row = function (label, fn) { return [label].concat(rank.map(fn)); };
      var tbl = [
        row("Rank", function (f) { return String(rank.filter(function (o) { return Math.round(o.rate) < Math.round(f.rate); }).length + 1); }),
        { cls: "hi", cells: row("Real price per carpet sq ft", function (f) { return f.rate; }) },
        row("Price you were quoted per sq ft", function (f) { return f.ask == null ? "Not given" : M(f.ask) + " (" + BASIS[f.bas] + ")"; }),
        row("Carpet area", function (f) { return area(f.cpt); }),
        row("Loading over carpet area", function (f) { return f.load == null ? "Not given" : pc(f.load); }),
        row("Price", function (f) { return f.base; }),
        row("GST on the price", function (f) { return f.gst; }),
        row("Extra charges and GST on them", function (f) { return f.chg + f.cg; }),
        row("Stamp duty, registration, other costs", function (f) { return f.reg; }),
        row("Full cost", function (f) { return f.total; })
      ];
      if (fs.length > 1) tbl.push(row("Extra paid, against the cheapest rate", function (f) { return Math.max(0, f.total - best.rate * f.cpt); }));

      var work = [];
      rank.forEach(function (f) {
        if (f.per) work.push([f.name + ": price", M(f.price) + " × " + area(f.quoted), f.base]);
        work.push([f.name + ": full cost", M(f.base) + " price + " + M(f.gst) + " GST (" + pc(f.gp) + ") + " + M(f.chg) + " charges + " + M(f.cg) + " GST on them (" + pc(f.cp) + ") + " + M(f.reg) + " stamp duty and the rest", f.total]);
        work.push([f.name + ": carpet area", f.how, area(f.cpt)]);
        work.push([f.name + ": real price", M(f.total) + " ÷ " + area(f.cpt), f.rate]);
      });
      var csv = [head].concat(tbl.map(function (r) { return (r.cells || r).map(function (c) { return typeof c === "number" ? Math.round(c) : c; }); }));
      var hints = miss.map(function (f) { return f.miss; });
      if (fs.some(function (f) { return f.how !== "as you entered it"; })) hints.push("A carpet area worked out from loading is an estimate. Ask for the carpet area in writing.");
      return {
        verdict: verdict, sub: sub,
        table: { head: head, rows: tbl },
        hint: hints.length ? hints.join(" ") : null,
        work: work,
        notes: ["Every price, charge and GST rate is what you entered. A blank counts as zero, so check that each flat has the same costs filled in.",
          "Leave out deposits you will get back. Monthly maintenance, loan interest and doing up the flat are not counted unless you add them."],
        n: { count: fs.length, best: best.k, low: low.k, tie: tied.length > 1 ? 1 : 0, rate: fs.map(function (f) { return Math.round(f.rate); }), total: fs.map(function (f) { return Math.round(f.total); }),
          cpt: fs.map(function (f) { return Math.round(f.cpt * 10) / 10; }), extra: fs.map(function (f) { return Math.round(Math.max(0, f.total - best.rate * f.cpt)); }) },
        csv: csv
      };
    },
    render: function (r, v) { TB.labelSwap("Flat", IDS.map(function (p) { return v[p + "_name"]; })); }
  });
})();
