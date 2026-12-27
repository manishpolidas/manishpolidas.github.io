/* Gold at home (tools/gold_at_home.py): grams with papers, grams that still need a record, and the family's jewellery beside
   the quantities in the 2016 PIB release (page data: mw, uw, men). The release is never shown as a limit or as proof. */
(function () {
  var T = TB.T, R = T.data() || {}, SLUG = "gold-at-home-checker";
  var r2 = function (x) { return Math.round(x * 100) / 100; };
  var g = function (x) { return r2(x).toLocaleString("en-IN", { maximumFractionDigits: 2 }) + (r2(x) === 1 ? " gram" : " grams"); };

  function calc(v) {
    var a = function (k) { return r2(Math.max(0, +v[k] || 0)); }, c = function (k) { return Math.floor(a(k)); };
    var stop = function (s) { return { empty: true, emptySub: s, n: { need: 0, docs: 0, qty: 0, jewel: 0, over: 0 } }; };
    var tot = a("tot"), bar = a("bar"), docs = r2(a("bill") + a("inh") + a("gift"));
    if (!tot) return stop("Enter the weight of all your gold, in grams.");
    if (bar > tot) return stop("Enter all the gold again: the coins and bars weigh more than the total.");
    if (docs > tot) return stop("Enter the grams again: the gold with papers adds up to more than the total.");
    var need = r2(tot - docs), jewel = r2(tot - bar), qty = c("mw") * R.mw + c("uw") * R.uw + c("men") * R.men, over = qty ? Math.max(0, r2(jewel - qty)) : 0;

    var table = { head: ["How it came to you", "Weight", "What to keep"], rows: [
      ["Bought, with a bill", a("bill"), "The bill, and the bank or card entry"],
      ["Inherited, with a paper", a("inh"), "The will, settlement or old valuation"],
      ["A gift, with a note", a("gift"), "The gift letter or list, with who gave it"],
      ["No paper yet", need, "Write how and when it came, and ask for a true copy of any paper"]
    ].filter(function (x) { return x[1]; }).map(function (x) { return [x[0], g(x[1]), x[2]]; }) };

    var hint = "";
    if (qty && jewel) hint = over
      ? "<b>Your jewellery is " + g(over) + " above the 2016 release’s figure of " + g(qty) + ".</b> That breaks no limit. It means officers could take the rest in a search if you cannot explain it, so papers matter more."
      : "<b>Your jewellery is within the 2016 release’s figure of " + g(qty) + ".</b> The release says that much is not seized in a search. It does not prove where the gold came from, and you can still be asked.";
    var notes = ["The release’s figures are not a limit on owning gold. They are from December 2016; we could not confirm that nothing has changed since."];
    if (bar) notes.push("Coins and bars (" + g(bar) + ") are left out of that comparison, because the release speaks only of jewellery and ornaments. Keep their bills.");
    if (!qty) notes.push("Enter whose gold it is to see the release’s figure beside your jewellery.");
    var nx = [];
    if (need) nx.push(["unexplained-cash-tax-calculator", "What happens if a source cannot be shown"]);
    if (a("inh") || a("gift")) nx.push(["inherited-gifted-asset-cost-finder", "Inherited or given gold: its cost when you sell"]);
    nx.push(["gold-tax-calculator", "Selling some gold? The tax on it"]);

    return {
      verdict: need ? "Write down the source of <em>" + g(need) + "</em>" : "All <em>" + g(tot) + "</em> have a paper",
      sub: "There is no limit on gold you can explain. " + (need ? docs ? "You have papers for " + g(docs) + " out of " + g(tot) + "." : "You have no papers for it yet, so start a list." : "Keep the papers safe, with one list of every piece."),
      rows: [["All your gold", g(tot)], ["With papers", g(docs)], ["Still to write down", g(need)]].concat(qty ? [["Your jewellery", g(jewel)], ["Not seized in a search, by the 2016 release", g(qty)]] : []),
      table: table, hint: hint, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li><a href=\"../" + x[0] + "/\">" + x[1] + "</a></li>"; }).join("") + "</ul></div>",
      n: { need: need, docs: docs, qty: qty, jewel: jewel, over: over },
      text: "Gold: " + g(tot) + " in all, " + g(docs) + " with papers, " + g(need) + " still to write down. There is no limit on gold you can explain.",
      csv: [table.head].concat(table.rows, [[], ["Record for each piece"], ["Item", "Weight in grams", "Purity", "Whose it is", "How it came", "From whom", "About when", "Paper kept"]])
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
