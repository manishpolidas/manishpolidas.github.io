/* Gold from abroad (tools/gold_abroad.py quotes the Baggage Rules, 2026; figures are its RULE, sent as page data).
     jewellery free = f or o grams, only for a resident or tourist of Indian origin, abroad for more than a year, not by land
     coins and bars = never free; other new things = by value; duty = grams to declare x value x the rate typed */
(function () {
  var T = TB.T, R = T.data() || {}, SLUG = "gold-from-abroad-duty-checker";
  var r2 = function (x) { return Math.round(x * 100) / 100; };
  var g = function (x) { return r2(x).toLocaleString("en-IN", { maximumFractionDigits: 2 }) + (r2(x) === 1 ? " gram" : " grams"); };

  function calc(v) {
    var a = function (k) { return Math.max(0, +v[k] || 0); };
    var no = function (s) { return { empty: true, emptySub: s, n: { free: 0, dec: 0, over: 0, duty: 0, red: 0 } }; };
    var jew = r2(a("jew")), bar = r2(a("bar")), oth = a("oth"), spec = !!v.spec, land = v.via === "l", per = v.per || "res", price = a("price"), rate = a("rate");
    if (!jew && !bar) return no("Enter the jewellery, coins or bars you are bringing, in grams.");
    if (rate > 100) return no("Check the duty rate: enter it as a per cent, like 10.");

    var indian = per === "res" || per === "toi", can = indian && v.stay === "y" && !land, cap = can ? (v.fem === "o" ? R.o : R.f) : 0;
    var free = Math.min(jew, cap), jx = r2(jew - free), dec = r2(jx + bar), gen = land ? 0 : per === "ft" ? R.tour : R.gen, over = Math.max(0, oth - gen);
    var red = dec > 0 || over > 0 || spec, duty = price && rate ? Math.round(dec * price * rate / 100) : 0;

    var why = [], notes = [];
    if (jx) why.push(can ? "Your jewellery is " + g(jx) + " over the free weight of " + g(cap) + "." : land ? "Arriving by land, no new jewellery is free." : indian ? "The free weight needs more than one year of living abroad." : "The free jewellery weight is only for residents and tourists of Indian origin.");
    if (bar) why.push("Coins and bars are never free.");
    if (over) why.push("Your other things are " + T.money(over) + " over the free value.");
    if (spec) why.push("A thing you ticked must be declared.");

    if (jx && !can && !land) notes.push("Some ornaments may fit in the general allowance of " + T.money(gen) + ". We could not confirm how customs applies it, so declare them and ask.");
    if (jx) notes.push("Used jewellery you need every day may be free. The rule gives no weight, so let the officer decide.");
    if (jew && can) notes.push("The rule counts jewellery of gold, silver and platinum together, with or without stones.");
    if (duty) notes.push("The duty is only an estimate, on the value and rate you typed, for all " + g(dec) + ". Customs uses its own value, and coins and jewellery may have different rates. Duty on other things is not in it.");
    else if (dec) notes.push("To estimate the duty, add the value of one gram and today’s rate. Ask customs for the rate.");

    var table = { head: ["What", "You bring", "Free of duty", "To declare"], rows: [] };
    if (jew) table.rows.push(["Jewellery", g(jew), g(free), jx ? g(jx) : "Nothing"]);
    if (bar) table.rows.push(["Coins and bars", g(bar), "None", g(bar)]);
    if (oth) table.rows.push(["Other new things", T.money(oth), gen ? T.money(Math.min(oth, gen)) : "None", over ? T.money(over) : "Nothing"]);
    var rows = dec ? [["Gold and jewellery to declare", g(dec)]] : [];
    if (duty) rows.push(["Estimated duty on it", duty]);

    var todo = red ? ["Walk to the red channel, not the green one.", "Give the full weight, and show your bills.", "Keep the duty receipt with the bill."]
      : ["Keep the bills with you.", "Not sure of the weight, or how long you were abroad? Use the red channel and ask."];
    var verdict = red ? dec ? "Go to the <em>red channel</em> and declare <em>" + g(dec) + "</em>" : "Go to the <em>red channel</em>: your gold is free, other things are not"
      : "Your <em>" + g(jew) + "</em> of jewellery are within the free weight";
    var sub = red ? why.join(" ") + " You may bring " + (dec ? "it" : "them") + ", but you must declare first." : "That is on the figures you typed. If you are not sure, use the red channel and ask.";
    return {
      verdict: verdict, sub: sub, rows: rows, table: table, notes: notes,
      next: '<div class="nx"><p><b>What to do</b></p><ul>' + todo.map(function (s) { return "<li>" + s + "</li>"; }).join("") +
        '<li><a href="../travel-cash-limit-checker/">Carrying cash too? Check the limits</a></li></ul></div>',
      n: { free: free, dec: dec, over: over, duty: duty, red: red ? 1 : 0 },
      text: T.strip(verdict) + ". " + sub, csv: [table.head].concat(table.rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
