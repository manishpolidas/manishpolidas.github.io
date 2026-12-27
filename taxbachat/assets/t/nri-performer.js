/* Foreign sportsperson, entertainer or team paid in India (tools/nri_performer.py). Income-tax Act, 2025, section 211 (old 115BBA) and
   section 393(2) Table Sl. No. 1 (old 194E). Tax: TB.tax.compute with the nr211 key; a foreign company and the TDS: TB.tax.nr211. */
(function () {
  var T = TB.T, M = T.money, X = TB.tax.nr211, SLUG = "nri-sportsperson-entertainer-tax", CAP = 1e13, NEAR = 10;
  var pos = function (x) { return x > 0 && x <= CAP ? Math.round(x) : 0; };
  var pc = function (x) { return Math.round(x * 1000) / 10 + "%"; };
  var KIND = { play: "Playing or performing", ad: "Advertisement", art: "Articles on sport", gua: "Guaranteed amount", win: "Winnings", oth: "Something else" };
  var COVER = { sport: { play: 1, ad: 1, art: 1 }, ent: { play: 1 }, assoc: { gua: 1 }, co: { gua: 1 } };

  function calc(v) {
    var who = COVER[v.who] ? v.who : "sport", team = who === "assoc" || who === "co", nr = v.nres !== "yes", reg = v.reg === "old" ? "old" : "new";
    var applies = nr && (team || v.cit !== "yes"), list = [], C = 0, slab = 0, win = 0;
    T.list(v, "py").forEach(function (r) {
      var a = pos(r.pya), k = KIND[r.pyk] ? r.pyk : "play", on = applies && !!COVER[who][k];
      if (!a) return;
      if (on) C += a; else if (k === "win") win += a; else slab += a;
      list.push({ k: k, a: a, on: on });
    });
    if (!list.length) return { empty: true, emptySub: "Enter at least one payment from India." };

    var all = C + slab + win, exp = pos(v.pexp), oinc = team ? 0 : pos(v.oinc), notes = [], hint = [], todo = [], work = [];
    var rest = slab + win + oinc, only = applies && !rest, rate = pc(X.rate);
    var why = !nr ? "a resident of India" : "an Indian citizen";
    var n = { cover: C, rest: rest, tax: null, tds: null, bal: null, ret: 1 };
    var table = { head: ["Payment", "Amount", "How it is taxed"], rows: list.map(function (x, i) {
      return { cls: x.on ? "hi" : "", cells: [(i + 1) + ". " + KIND[x.k], M(x.a), x.on ? "Flat " + rate + " of the full amount" : x.k === "win" ? "The rate for winnings" : "Normal rules"] };
    }) };

    if (team && !C) {
      return { verdict: "The flat rate <em>does not cover</em> " + (nr ? "these payments" : "a resident team"),
        sub: nr ? "For a team, it is only for amounts guaranteed for a game or sport played in India. Other income follows the normal rules, not worked out here." : "It is for non-resident associations. Normal rules apply, and are not worked out here.",
        rows: [["Payments", all]], table: table, n: n, notes: ["Get a chartered accountant’s help with a team’s other income, its TDS and its return."],
        next: "<p><b>What to do</b></p><ul><li>Check the contract for any amount that is guaranteed.</li><li>Ask the payer which TDS rule it is using.</li></ul>" };
    }

    // The whole year's tax, and the same without the flat-rate income. Expenses come off only when the flat rate does not apply.
    var o = { regime: reg, resident: !nr, age: 0, year: TB.year(), other: oinc + (applies ? slab : Math.max(0, slab - exp)), lottery: win };
    var t = team ? { total: who === "co" ? X.company(C) : TB.tax.compute(Object.assign({}, o, { other: 0, lottery: 0, nr211: C })).total } : TB.tax.compute(Object.assign({}, o, { nr211: C }));
    var base = team ? 0 : TB.tax.compute(o).total, tax = t.total, due = Math.round(X.tds(C, who, reg)), flat = tax - base;
    n.tax = tax; n.flat = flat; n.due = due;

    var cut = v.cut === "yes" ? "yes" : v.cut === "no" ? "no" : "ns", given = pos(v.ptds), assumed = cut === "yes" && !given && only;
    var tds = cut === "yes" ? given || (only ? due : 0) : 0, full = cut === "yes" && tds >= due - NEAR, bal = tax - tds;
    if (cut !== "ns") { n.tds = tds; n.bal = bal; }

    var ret, over = team || t.ti > t.basic;
    if (only) {
      if (full) { n.ret = 0; ret = "no return is needed"; }
      else if (cut === "ns") { n.ret = 2; ret = "no return if the full TDS is cut"; }
      else ret = "you need to file a return";
    } else if (over) ret = "you need to file a return";
    else { n.ret = 2; ret = "check if you need a return"; }

    var verdict = "Tax of <em>" + M(tax) + "</em>, and <em>" + ret + "</em>", sub;
    if (!applies) sub = "The flat " + rate + " rule is not for " + why + ". This estimate uses normal rates" + (exp && slab ? ", after your expenses." : ".");
    else if (!C) sub = "None of these payments is on the list for the flat " + rate + " rate, so normal rates apply.";
    else sub = rate + " of " + M(C) + (due > C * X.rate * (1 + TB.tax.L.cess) + 1 ? ", with surcharge and cess" : ", with cess") + (base ? ", is " + M(flat) + ". The rest is tax on your other income." : ". Expenses do not reduce it.");

    if (only && cut === "no") hint.push("<b>No TDS was cut.</b> The return is waived only if the tax was deducted, so file one and pay the tax.");
    else if (only && cut === "yes" && !full) hint.push("<b>The TDS looks short by " + M(due - tds) + ".</b> The return is waived only if the tax due to be deducted was deducted. If a treaty or certificate allowed less, check before you skip the return.");
    else if (n.ret === 0 && bal < -NEAR) hint.push("<b>TDS is " + M(-bal) + " more than the tax.</b> You need not file, but you get this back only by filing a return.");
    else if (applies && C && rest) hint.push("<b>Your other income brings the return back.</b> It is waived only when the flat-rate income is all you have.");

    var rows = [];
    if (C) rows.push(["Income at the flat " + rate, C]);
    if (rest) rows.push([C ? "Other income" : "Income in India", rest]);
    if (exp) rows.push(applies ? ["Expenses that count against the flat-rate income", 0] : ["Expenses counted", Math.min(exp, slab)]);
    rows.push(["Tax for the year", tax]);
    if (C) rows.push(["TDS the payer should deduct", due]);
    if (cut !== "ns") rows.push([assumed ? "TDS deducted, taken as the full amount" : "TDS deducted", tds], bal < 0 ? ["Refund if you file", -bal] : ["Still to pay", bal]);
    if (only) rows.push(["In hand after the tax due", C - tax]);

    if (C) work.push(["Income at the flat rate", "The full amount, with no expense taken off", C], ["Tax at " + rate, "Before surcharge and cess", Math.round(C * X.rate)],
      ["Surcharge and cess", "Surcharge depends on the year’s total income", flat - Math.round(C * X.rate)]);
    if (base || !C) work.push([C ? "Tax on the other income" : "Tax at normal rates", (reg === "old" ? "Old" : "New") + " regime, with cess", base]);
    work.push(["Tax for the year", "", tax]);

    if (C && due - flat > NEAR && only) notes.push("The TDS is above the final tax because TDS has no relief for income just over a surcharge line.");
    if (applies && exp && slab) notes.push("Your expenses are not taken off the other payments. Enter those payments after their own expenses.");
    if (applies && !team && slab && who === "ent" && list.some(function (x) { return x.k === "ad"; })) notes.push("Advertisement income is on the flat-rate list for sportspersons, not for entertainers.");
    if (win) notes.push("Winnings from a lottery, card game or betting have their own rate and are outside the flat-rate rule.");
    if (team && rest) notes.push("The tax shown is only on the guaranteed amount. The team’s other income is taxed under the normal rules, not worked out here.");
    if (!nr) notes.push("A resident is usually taxed on income from other countries too. Only what you entered is counted here.");
    if (nr) notes.push("A tax treaty with your country may change the result. It is not applied here.");

    if (n.ret === 0) todo.push("Get the TDS certificate from the payer and keep it. It is your proof that no return was needed.");
    if (cut === "ns" && C) todo.push("Agree with the payer, before you are paid, that " + M(due) + " will be deducted.");
    if (cut !== "ns" && n.ret === 1 && bal > 0) todo.push("Pay the balance and file your return by the due date. Interest may be added, and is not shown here.");
    else if (n.ret === 1) todo.push("File your return by the due date, and claim the TDS in it.");
    todo.push("Keep the contract and the payment records.", "Check your country’s treaty article for artistes and sportspersons.");

    return { verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: table, work: work, notes: notes, n: n,
      next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
      text: T.strip(verdict) + ". " + sub, csv: [["Item", "Amount"]].concat(rows, [table.head], table.rows.map(function (r) { return r.cells; })) };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
