/* Unused Capital Gains Account money (tools/cgas_unused.py). Income-tax Act, 2025: section 82(4) (house sold), 83(4)
   (farmland) and 86(4) (another long-term asset, X - Y): what a deposit left unused brings back into tax, and in which
   tax year. 82(7), (8) and 86(8), (9): only ten crore rupees counts. Tax: TB.tax. Money and dates come from the form;
   today comes from TB.todayIST. */
(function () {
  var T = TB.T, M = T.money, SLUG = "cgas-unused-balance-tax";
  var CAP = 1e8;   // sections 82(7), 82(8), 86(8), 86(9)
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var pos = function (x) { return Math.max(0, +x || 0); };
  var a = function (s, t) { return "<li><a href=\"../" + s + "/\">" + t + "</a></li>"; };
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCMonth() === +m[2] - 1 && +m[1] >= 1990 && +m[1] <= 2200;
  };
  var fmt = function (s) { var m = s.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  // The same date n years on; 29 February becomes 28 February.
  var addY = function (s, n) {
    var m = s.split("-"), y = +m[0] + n, last = new Date(Date.UTC(y, +m[1], 0)).getUTCDate();
    return y + "-" + m[1] + "-" + p2(Math.min(+m[2], last));
  };
  var ty = function (s) { var m = s.split("-"); return +m[1] >= 4 ? +m[0] : +m[0] - 1; };
  var tyL = function (y) { return y + "-" + p2((y + 1) % 100); };
  var SEC = { house: ["82(4)", "82", "54"], other: ["86(4)", "86", "54F"], farm: ["83(4)", "83", "54B"] };

  function calc(v) {
    var kind = SEC[v.kind] ? v.kind : "house", S = SEC[kind], farm = kind === "farm", oth = kind === "other";
    var G = pos(v.gain), N = pos(v.nsp), spent = pos(v.spent), dep = pos(v.dep), used = Math.min(pos(v.used), dep), over = pos(v.used) > dep;
    var none = { unused: 0, before: 0, after: 0, taxed: 0, tax: 0 };
    var empty = function (s) { return { empty: true, emptySub: s, n: none }; };
    if (!valid(v.sdate)) return empty("Enter the date of the sale: the tax year of the charge is counted from it.");
    if (!G) return empty("Enter the long-term gain on the sale.");
    if (!dep) return empty("Enter the amount you put in the Capital Gains Account.");
    if (oth && !N) return empty("Enter the net sale price: section 86 works on the share of it you spend.");

    var capped = function (c) { return farm ? c : Math.min(c, CAP); };
    var free = function (cost) { return oth ? G * Math.min(N, capped(cost)) / N : Math.min(G, capped(cost)); };
    var X = free(spent + dep), Y = free(spent + used), unused = dep - used;
    var taxed = Math.round(X - Y), before = Math.round(X), after = before - taxed;

    var today = TB.todayIST(), end = addY(v.sdate, farm ? 2 : 3), buyBy = addY(v.sdate, 2), buildBy = addY(v.sdate, 3);
    var y = ty(end), label = tyL(y), nowY = ty(today), late = end < today, past = y < nowY;
    var canBuy = buyBy >= today, canBuild = !farm && buildBy >= today, yr = TB.year();
    var rg = v.rg === "old" ? "old" : "new", o = { regime: rg, year: yr, other: pos(v.ti), age: pos(v.age), resident: v.res !== "nri" };
    var t0 = TB.tax.compute(o).total, t1 = TB.tax.compute(Object.assign({}, o, { ltcg112: taxed })).total, tax = Math.max(0, t1 - t0);

    var work = [["Gain on the sale", "", G]];
    if (oth) work.push(["Net sale price", "After selling costs", N]);
    work.push(["Counted as spent when you filed", M(spent) + " paid + " + M(dep) + " deposited", spent + dep],
      ["Gain left untaxed then", oth ? "Gain × counted cost ÷ net sale price, up to the whole gain (X in section 86(4))" : "The lower of the gain and that cost", before],
      ["Really spent", M(spent) + " + " + M(used) + " from the account", spent + used],
      ["Gain that spending covers", oth ? "The same share on the real cost (Y in section 86(4))" : "The lower of the gain and the real cost", after],
      ["Taxed now", oth ? "X − Y" : "The difference", taxed],
      ["Tax year it falls in", (farm ? "Two" : "Three") + " years from the sale end on " + fmt(end), label],
      ["Extra tax", (rg === "new" ? "New" : "Old") + " regime, " + yr + " rates, on top of " + M(o.other) + " other income", tax]);

    var notes = [];
    if (!unused) notes.push("The whole deposit has gone into the new " + (farm ? "land" : "house") + ", so nothing comes back into tax.");
    else if (!late) {
      notes.push("Still open: money spent " + (canBuy ? "on buying by " + fmt(buyBy) : "") + (canBuy && canBuild ? " or " : "") + (canBuild ? "on building by " + fmt(buildBy) : "") + " counts as used. Only what is left after that is taxed.");
      if (!canBuy && canBuild) notes.push("The two years to buy a house ended on " + fmt(buyBy) + ". Until " + fmt(buildBy) + " only money spent on building counts.");
    } else notes.push("The time to use the deposit ended on " + fmt(end) + ". Money spent on the " + (farm ? "land" : "house") + " after that is not counted, so leave it out of the used figure.");
    if (unused && !oth && taxed < unused) notes.push("Section " + S[0] + " taxes the unutilised amount. " + M(unused) + " is unused, but only " + M(taxed) + " of it had kept gain out of tax, so this page taxes that part. Read word for word, the section could be taken to cover more; ask your adviser.");
    if (oth && unused) notes.push("You are taxed on a share of the gain, not on the whole " + M(unused) + " you withdraw.");
    if (!farm && (spent + dep > CAP || (oth ? N : G) > CAP)) notes.push("Only ₹10 crore of cost or deposit counts, so the rest gave no relief in the first place.");
    if (over) notes.push("The amount used is more than the deposit, so it is held to the deposit. Put other money you spent before filing in its own box.");
    if (v.sdate < "2026-04-01") notes.push("You sold before 1 April 2026, so relief came from the 1961 Act (section " + S[2] + ", now " + S[1] + "). " +
      (y >= 2026 ? "Section 536(2)(h) of the 2025 Act carries the charge over: it is income of the later tax year, under the same head." : "The charge also falls in a year before 1 April 2026, so the 1961 Act and that year's rates apply; the tax here is only a guide."));
    if (y !== parseInt(yr, 10)) notes.push("The rates are those of " + yr + ". Tax year " + label + " may have its own.");
    if (past && taxed) notes.push("Tax year " + label + " is over. If its return left this gain out, check whether it can still be corrected.");
    if (/-04-01$/.test(end)) notes.push((farm ? "Two" : "Three") + " years from a sale on 1 April end right at the turn of the tax year. Ask your adviser which of the two years to use.");
    notes.push("Interest the account earned is not in these figures. It is income of its own, separate from this gain.");

    var nx = [];
    if (past && taxed) nx.push(a("updated-return-calculator", "Left it out of an old return? The cost of an updated return"));
    if (tax) nx.push(a("advance-tax-calculator", "Add this gain to your advance tax"));
    nx.push(a("reinvestment-clawback-checker", "Selling the new house or bonds early? What comes back into tax"));
    var csv = [["Item", "Value"], ["Deposit unused", unused], ["Gain untaxed when filed", before], ["Gain still untaxed", after], ["Taxed", taxed], ["Tax year", label], ["Extra tax", tax]];
    return {
      verdict: taxed ? "<em>" + M(taxed) + "</em> is taxed in tax year " + label : "Nothing comes back into tax",
      sub: taxed ? "About " + M(tax) + " extra tax, if " + (late ? "the " : "") + M(unused) + (late ? " stayed" : " stays") + " unused " + (late ? "on " : "until ") + fmt(end) + "." : unused ? M(unused) + " is unused, but it had kept no gain out of tax." : "The deposit is fully used.",
      rows: [["Deposit unused", unused], ["Gain that stays untaxed", after], ["Taxed as a capital gain", taxed], ["Extra tax", tax]],
      work: work, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.join("") + "</ul></div>",
      n: { unused: unused, before: before, after: after, taxed: taxed, tax: tax }, year: label, end: end,
      text: "Capital Gains Account: " + M(unused) + " unused, " + M(taxed) + " taxed in tax year " + label + ", extra tax about " + M(tax) + ".",
      csv: csv
    };
  }
  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();
