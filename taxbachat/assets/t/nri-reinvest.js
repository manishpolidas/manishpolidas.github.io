/* NRI reinvestment within six months (tools/nri_reinvest.py): Income-tax Act, 2025, section 215 (old 115F). Spared gain = gain x
   cost of the new assets / net consideration, at most the whole gain; it comes back if a new asset is sold or turned into money
   within three years. Dates from TB.eq (eq-common.js), tax from TB.tax.compute with resident: false. */
(function () {
  var T = TB.T, Q = TB.eq, M = T.money, SLUG = "nri-reinvest-within-six-months", WIN = 6, LOCK = 36;   // months
  var NAME = { sh: "Shares", deb: "Debentures", dep: "Deposit", gs: "Government securities", no: "Something else" };
  var pos = function (x) { return Math.max(0, +x || 0); };
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ty = function (s) { return +s.slice(0, 4) - (+s.slice(5, 7) < 4 ? 1 : 0); };
  var tyL = function (y) { return y + "-" + String(y + 1).slice(2); };

  function calc(v) {
    var B = Math.round(pos(v.gain)), D = Math.round(pos(v.net)), none = { ok: -1, spared: 0, taxed: 0, back: 0 };
    if (!B || !D) return { empty: true, emptySub: "Enter the net sale price and the gain.", n: none };
    if (B > D) return { empty: true, emptySub: "Enter a gain no larger than the net sale price. Check the two figures.", n: none };
    var y0 = +TB.year().slice(0, 4), today = Q.today(), sold = Q.valid(v.sold) ? v.sold : "", last = sold ? Q.addMonths(sold, WIN) : "", oth = pos(v.oth);
    var no = [], notes = [], hint = [], todo = [], list = [];
    if (v.who === "no") no.push("it is only for a non-resident Indian");
    if (v.orig === "no") no.push("the asset you sold is not one of the kinds listed");
    if (v.fx === "no") no.push("the asset was not bought with convertible foreign currency");
    if (v.term === "short") no.push("it covers only long-term gains");
    if (v.route === "normal") no.push("it is not available for a year you choose the normal rules");
    var ok = !no.length;

    T.list(v, "nw").forEach(function (r) {
      var x = { no: list.length + 1, k: NAME[r.nwk] ? r.nwk : "sh", d: Q.valid(r.nwd) ? r.nwd : "", c: amt(r.nwc), s: Q.valid(r.nws) ? r.nws : "", part: 0 };
      if (!x.c) return;
      if (!ok) { x.st = "No relief"; }
      else if (x.k === "no") x.st = "Not a listed kind";
      else if (sold && x.d && Q.before(x.d, sold)) x.st = "Bought before the sale";
      else if (sold && x.d && Q.before(last, x.d)) x.st = "Too late";
      else if (sold && !x.d && Q.before(last, today)) x.st = "Last day has passed";
      else { x.in = true; x.st = !x.d ? "Planned" : sold ? "Counts" : "Counts if in time"; }
      if (x.in && sold && x.d === sold) notes.push("New investment " + x.no + " was made on the day of the sale. The Act says “within six months after the date” of the sale, so keep proof that it came after the sale.");
      if (x.d) { x.end = Q.addMonths(x.d, LOCK); x.free = Q.iso(Q.day(x.end) + 1); }
      if (x.s && (!x.d || Q.before(x.s, x.d))) { notes.push("New investment " + x.no + ": the date sold needs a date invested before it, so it is ignored."); x.s = ""; }
      x.early = !!(x.in && x.s && !Q.before(x.end, x.s));
      list.push(x);
    });
    var C = list.reduce(function (s, x) { return s + (x.in ? x.c : 0); }, 0), spared = C >= D ? B : Math.round(B * C / D), taxed = B - spared, back = 0, years = {};
    list.forEach(function (x) {
      if (!x.in) return;
      x.part = Math.round(spared * x.c / C);
      if (x.early) { back += x.part; years[ty(x.s)] = (years[ty(x.s)] || 0) + x.part; }
    });
    var tax = function (g) {
      var o = { regime: "new", age: 0, resident: false, year: TB.year(), std: 0, other: oth }, base = TB.tax.compute(o).total;
      o.ltcg112 = g;
      return Math.max(0, TB.tax.compute(o).total - base);
    };
    var tFull = ok ? tax(B) : 0, tNow = ok ? tax(taxed) : 0, tBack = back ? tax(back) : 0, save = tFull - tNow;
    var openYet = !sold || !Q.before(last, today), planned = list.some(function (x) { return x.in && !x.d; });

    var verdict, sub;
    if (!ok) {
      verdict = "This relief <em>does not apply</em> to your sale";
      sub = "Section 215 does not help because " + no.join(", and ") + ".";
      todo.push("Work out the tax under the rules that do apply before you move the money.");
    } else if (!C) {
      verdict = "The whole gain of <em>" + M(B) + "</em> is taxable for now";
      sub = !openYet ? "The last day to reinvest was " + Q.words(last) + "." : "Reinvest " + M(D) + (last ? " by " + Q.words(last) : " within six months of the sale") + " and none of it is taxed.";
    } else {
      verdict = "<em>" + M(spared) + "</em> of your gain is " + (planned ? "exempt if you invest as planned" : "exempt");
      sub = taxed ? "The other " + M(taxed) + " is taxable, because you reinvested " + M(C) + " of " + M(D) + "." : "You reinvested at least the whole net sale price, so none of the gain is taxed for the year of the sale.";
    }
    if (ok && C && C < D && openYet) hint.push("<b>You can still save more.</b> Put another " + M(D - C) + " into a listed kind of asset" + (last ? " by " + Q.words(last) : " within six months of the sale") + " and none of the gain is taxed.");
    if (back) hint.push("<b>" + M(back) + " comes back as taxable.</b> You sold or cashed a new investment within three years, so the gain it spared is a long-term gain of " +
      Object.keys(years).map(function (y) { return tyL(+y); }).join(" and ") + ".");
    if (planned && last) todo.push("Invest by " + Q.words(last) + ". Don’t count on extra days for a weekend or holiday.");
    list.forEach(function (x) { if (x.in && x.d && !x.s) todo.push("Keep new investment " + x.no + " until " + Q.words(x.free) + " or later."); });
    if (list.some(function (x) { return x.in && x.k === "dep"; })) todo.push("Check that the deposit runs for more than three years.");
    if (ok) todo.push("Keep proof of the foreign currency used for the first purchase, the sale papers and proof of each new investment.",
      "In your return for the year of the sale, don’t choose the normal rules if you want this relief.");

    if (ok && !sold) notes.push("Without the date of the sale, the six months are not checked.");
    if (sold && sold < "2026-04-01") notes.push("The sale was before 1 April 2026, when the 2025 Act began. The earlier Act’s section 115F (now section 215) covers it, so check the figures against that Act.");
    if (ok && sold && ty(sold) !== y0) notes.push("The tax shown uses " + TB.year() + " rates. The rate for the year of your sale may differ.");
    if (back) notes.push("Tax on a gain that comes back is estimated at " + TB.year() + " rates. The rates in the later year may differ.");
    if (C > D && list.filter(function (x) { return x.in; }).length > 1) notes.push("You invested more than the net sale price. The Act does not say which investment the spared gain belongs to, so it is split by cost.");
    if (list.some(function (x) { return x.in && x.k === "dep"; })) notes.push("The deposit must be with an Indian company that is not private. Whether a bank’s deposit qualifies is not spelled out in the section.");

    var head = ["New investment", "Counts?", "Cost", "Gain it spares", "Hold until", "If sold early"];
    var rows = list.map(function (x) {
      return { cls: x.in && !x.early ? "" : "hi", cells: [x.no + ". " + NAME[x.k], x.st, M(x.c), M(x.part), !x.in ? "-" : x.free ? Q.words(x.free) : "Three years from purchase",
        x.early ? M(x.part) + " taxed in " + tyL(ty(x.s)) : x.in && x.s ? "Held long enough" : x.in ? M(x.part) + " taxed that year" : "-"] };
    });
    var work = !ok ? [] : [["Net sale price", "After the costs of selling", D], ["Reinvested in time", "New investments that count", C],
      ["Gain exempt", C >= D ? "The whole gain" : M(B) + " × " + M(C) + " ÷ " + M(D), spared], ["Gain taxable", M(B) + " less the exempt part", taxed],
      ["Tax without reinvesting", "Long-term gain at " + Q.pc(Q.SP.ltcg112) + ", with any surcharge and cess", tFull], ["Tax after reinvesting", "The same on the taxable part", tNow]];
    if (back) work.push(["Tax when the gain comes back", "On " + M(back), tBack]);

    return {
      verdict: verdict, sub: sub, hint: hint.join("<br>"),
      rows: ok ? [["Gain exempt", spared], ["Gain taxable", taxed], ["Tax on the taxable part", tNow], ["Tax saved by reinvesting", save], back ? ["Gain that comes back later", back] : null, back ? ["Tax on it", tBack] : null,
        last ? ["Last day to reinvest", Q.words(last)] : null].filter(Boolean) : [["Gain with no relief here", B]],
      table: rows.length ? { head: head, rows: rows } : null, work: work, notes: notes,
      next: '<p><b>What to do</b></p><ul class="nv-l"><li>' + todo.join("</li><li>") + "</li></ul>",
      n: { ok: ok ? 1 : 0, spared: spared, taxed: taxed, tax: tNow, full: tFull, save: save, back: back, taxBack: tBack, counted: C },
      text: T.strip(verdict) + ". " + sub,
      csv: [head].concat(rows.map(function (r) { return r.cells; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
