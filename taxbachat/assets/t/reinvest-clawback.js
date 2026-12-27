/* Reinvestment clawback checker (tools/reinvest_clawback.py). Income-tax Act, 2025: section 82(1)(i), (ii) and 83(1):
   new house or farmland sold within three years, its cost is cut by the gain left untaxed; 85(3), (4): bonds sold,
   turned into money or pledged within five years; 86(6), (7): another house bought within two years or built within
   three, or the new house sold within three. 2(101): 24 months for a short-term gain. Tax: TB.tax. */
(function () {
  var T = TB.T, M = T.money, SLUG = "reinvestment-clawback-checker";
  var LOCK = { house: 3, farm: 3, other: 3, bonds: 5 }, SHORT = 2, BUY = 2, BUILD = 3;   // years, from the sections above
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var SEC = { house: ["82(1)", "82", "54"], farm: ["83(1)", "83", "54B"], bonds: ["85(3)", "85", "54EC"], other: ["86(7)", "86", "54F"] };
  var NEW = { house: "new house", farm: "new farmland", bonds: "bonds", other: "new house" };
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

  function calc(v) {
    var kind = SEC[v.kind] ? v.kind : "house", S = SEC[kind], bonds = kind === "bonds", oth = kind === "other";
    var ev = { sell: 1, loan: 1, buy2: 1, build2: 1 }[v.ev] ? v.ev : "sell", second = ev === "buy2" || ev === "build2";
    var ex = pos(v.ex), cost = pos(v.cost), price = pos(v.price), today = TB.todayIST(), ed = valid(v.edate) ? v.edate : today;
    var none = { back: 0, taxed: 0, tax: 0, wait: 0, saved: 0 };
    var empty = function (s) { return { empty: true, emptySub: s, n: none }; };
    if (!ex) return empty("Enter the gain you kept out of tax by reinvesting.");
    var from = second ? v.sdate : v.adate;
    if (!valid(from)) return empty(second ? "Enter the date of the first sale: the limit on another house is counted from it." : "Enter the date you bought or finished the " + NEW[kind] + ".");
    if (ed < from) return empty("Choose a later date for what happens now: it is before the " + (second ? "first sale." : "day you got the " + NEW[kind] + "."));
    var sale = ev === "sell" && !bonds;
    if (sale && (!cost || !price)) return empty("Enter what the " + NEW[kind] + " cost and its sale price.");

    var applies = ev === "sell" || (ev === "loan" && bonds) || (second && oth);
    var yrs = second ? (ev === "buy2" ? BUY : BUILD) : LOCK[kind], safe = addY(from, yrs), hit = applies && ed < safe;
    var yr = TB.year(), rg = v.rg === "old" ? "old" : "new";
    var base = { regime: rg, year: yr, other: pos(v.ti), age: pos(v.age), resident: v.res !== "nri" };
    var t0 = TB.tax.compute(base).total;
    var extra = function (st, lt) {
      return Math.max(0, TB.tax.compute(Object.assign({}, base, { other: base.other + Math.max(0, st), ltcg112: Math.max(0, lt) })).total - t0);
    };
    // Held not more than 24 months: short-term (section 2(101)).
    var short = sale && ed <= addY(from, SHORT), own = sale ? price - cost : 0, cutCost = !oth && hit && sale ? Math.max(0, cost - ex) : cost;
    var gain = sale ? price - cutCost : 0, back = !hit ? 0 : sale && !oth ? cost - cutCost : ex;
    var deemed = hit && (oth || bonds) ? ex : 0;
    var st = short ? gain : 0, lt = (short ? 0 : gain);
    var taxed = Math.max(0, st) + Math.max(0, lt) + deemed, tax = extra(st, Math.max(0, lt) + deemed);
    var wait = hit ? extra(0, own) : tax, saved = Math.max(0, tax - wait), future = ed >= today;
    var y = ty(ed), label = tyL(y);

    var work = [["Gain kept out of tax", "Section " + S[1] + " (old " + S[2] + ")", ex],
      ["Period to keep to", yrs + " years from " + fmt(from), "Ends " + fmt(safe)],
      ["Date of the event", hit ? "Inside the period" : applies ? "After the period" : "Not an event this section lists", fmt(ed)]];
    if (sale) {
      work.push(["Sale price", "After selling costs", price]);
      if (back && !oth) work.push(["Cost of the " + NEW[kind], "", cost], ["Cost allowed", "Cut by the untaxed gain, not below nil (section " + S[0] + ")", cutCost]);
      else work.push(["Cost of the " + NEW[kind], "In full", cost]);
      work.push([gain < 0 ? "Loss on this sale" : "Gain on this sale", short ? "Short-term: held 24 months or less" : "Long-term: held over 24 months", gain]);
    }
    if (deemed) work.push(["Old gain taxed now", "As a long-term capital gain (section " + (second ? "86(6)" : ev === "loan" ? "85(4)" : S[0]) + ")", deemed]);
    work.push(["Extra tax", (rg === "new" ? "New" : "Old") + " regime, " + yr + " rates, on top of " + M(base.other) + " other income", tax]);
    if (hit) work.push([sale ? "Extra tax at the same price after the period" : "Extra tax after the period", sale ? "Full cost, long-term gain" : "Nothing comes back", wait]);

    var notes = [];
    if (!applies) {
      notes.push(ev === "loan" ? "Section " + S[1] + " speaks of the " + NEW[kind] + " being transferred. It has no rule like the one for bonds, where a loan on their security counts as turning them into money. An ordinary home loan or mortgage is not usually treated as a transfer, but check the terms of yours."
        : "The bar on another house is in section 86 (old 54F) only. It is not in section " + S[1] + ", so another house does not bring this gain back.");
    } else if (hit) {
      notes.push(future ? "From " + fmt(safe) + " this would no longer bring the gain back." + (saved ? " At the same price, waiting saves about " + M(saved) + "." : "")
        : "The period ran to " + fmt(safe) + ", so the gain comes back into tax in tax year " + label + ".");
      if (sale && !oth) notes.push(back < ex ? "The untaxed gain is more than the new cost, so the cost is taken as nil." : "The old gain is not added as a separate item. It comes back through the lower cost, so it is taxed as part of the gain on this sale" + (short ? ", at your slab rates." : "."));
      if (sale && oth) notes.push("Two items are taxed: the old gain, as a long-term gain, and the new house's own gain on its full cost.");
      if (ev === "loan") notes.push("The bonds are treated as turned into money on the date of the loan, even if you repay it.");
      if (ev === "buy2" && ed <= addY(from, 1) || ev === "build2") notes.push("Section 86(5) also denies the relief itself when another house is bought within one year of the sale or built within three. That could reopen the return for the year of the first sale; ask your adviser which rule applies.");
      if (second) notes.push("This applies if the other house's income is taxed as income from house property. Check this if you use the house for your own business.");
      if (bonds) notes.push("Any profit on the bonds themselves, and their interest, is not worked out. If only some were sold or pledged, the section does not spell out a split; this page taxes the gain you type.");
    } else notes.push("The period ended on " + fmt(safe) + ", so the gain you kept out of tax stays out." + (sale ? " The full cost counts on this sale." : ""));
    if (applies && ed === safe) notes.push("The date is the last anniversary itself. A day later removes any doubt about when the period ends.");
    if (gain < 0) notes.push("A loss on this sale is not set off against other gains here.");
    if (sale && !short && from < "2024-07-23" && v.res !== "nri" && kind !== "bonds") notes.push("You got it before 23 July 2024, so a resident's tax on this sale may be lower at 20% with an indexed cost (section 197(3)). This page uses 12.5%.");
    if (from < "2026-04-01") notes.push("If the relief was claimed for a year before 1 April 2026, section 536(2)(h) of the 2025 Act carries the charge over from the 1961 Act (section " + S[2] + ", now " + S[1] + ")." + (y < 2026 ? " An event before that date is taxed under the 1961 Act itself, so the tax here is only a guide." : ""));
    if (y !== parseInt(yr, 10)) notes.push("The rates are those of " + yr + ". Tax year " + label + " may have its own.");

    var nx = [];
    if (ev === "sell" && (kind === "house" || oth)) nx.push(a("lock-in-break-tax-checker", "Home loan deductions taken back on the same sale"));
    if (tax) nx.push(a("advance-tax-calculator", "Add this to your advance tax"));
    if (!bonds) nx.push(a("cgas-unused-balance-tax", "Money still in a Capital Gains Account? Tax on what is left"));
    else nx.push(a("reinvestment-deadline-tracker", "Track the five-year date"));
    return {
      verdict: hit ? "<em>" + M(back) + "</em> of untaxed gain comes back" : "The untaxed gain <em>stays untaxed</em>",
      sub: hit ? "About " + M(tax) + " extra tax in tax year " + label + (sale ? ", with the gain on this sale." : ".") + (future ? " Safe from " + fmt(safe) + "." : "")
        : sale && tax ? "This sale's own gain adds about " + M(tax) + " of tax." : "No extra tax from this event.",
      rows: [["Untaxed gain that comes back", back], ["Taxed in all", taxed], ["Extra tax", tax]].concat(hit ? [["Extra tax if done after the period", wait]] : []),
      work: work, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.join("") + "</ul></div>",
      n: { back: back, taxed: taxed, tax: tax, wait: wait, saved: saved, cost: cutCost, gain: gain, deemed: deemed }, safe: safe, year: label, short: short,
      text: "Reinvested gain: " + M(back) + " comes back into tax, extra tax about " + M(tax) + ", safe from " + fmt(safe) + ".",
      csv: [["Item", "Value"], ["Untaxed gain that comes back", back], ["Taxed in all", taxed], ["Extra tax", tax], ["Extra tax after the period", wait], ["Safe from", safe]]
    };
  }
  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();
