/* Gift year meter (tools/gift_meter.py). Income-tax Act, 2025, section 92(2)(m): money received without consideration in
   the tax year; land or buildings, one property at a time; other listed property received free, aggregate value; other
   listed property bought below value, aggregate shortfall. Each is tested on its own against TB.tax.L.giftFree. Section
   92(3) takes out relatives, the person's marriage, wills and inheritance, gifts in contemplation of death, local
   authorities and registered non-profits. Tax is TB.tax.compute with the taxable gifts less without. */
(function () {
  var T = TB.T, M = T.money, LIM = TB.tax.L.giftFree, YEAR = TB.tax.YEAR, SLUG = "gift-year-meter";
  var START = YEAR.slice(0, 4) + "-04-01", END = (+YEAR.slice(0, 4) + 1) + "-03-31";
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var pos = function (x) { return Math.max(0, +x || 0); };
  var day = function (s) { return /^\d{4}-\d{2}-\d{2}$/.test(s || "") ? s : ""; };
  var words = function (s) { return +s.slice(8) + " " + MON[+s.slice(5, 7) - 1] + " " + s.slice(0, 4); };
  var KIND = { money: "Money", prop: "Shares, gold, art or crypto", land: "Land or building", out: "Car, phone or household item" };
  var WHO = { fr: "Friend or other non-relative", cou: "Cousin, nephew or niece", sp: "Spouse", sib: "Brother or sister", par: "Parent, grandparent, child or grandchild",
    unc: "Uncle or aunt", inl: "In-law", mem: "HUF member", body: "Local authority or registered charity" };
  var REL = { sp: 1, sib: 1, par: 1, unc: 1, inl: 1 };

  // Why a receipt is outside the test, or "" if it counts.
  function exempt(r, huf) {
    if (r.kind === "out") return "Not on the Act’s list of property";
    if (r.occ === "will") return "Will or inheritance";
    if (r.occ === "death") return "Given in contemplation of death";
    if (r.who === "body") return "Local authority or registered charity";
    if (huf) return r.who === "mem" ? "Member of the HUF" : "";
    if (r.occ === "wed") return "Your marriage";
    return REL[r.who] ? "Relative" : "";
  }

  function calc(v) {
    var huf = v.me === "huf", none = { taxable: 0, exempt: 0, extra: 0, roomMoney: LIM, roomProp: LIM, roomBuy: LIM };
    var all = T.list(v, "gift").map(function (r) {
      return { no: r._i, d: day(r.gd), kind: KIND[r.gk] ? r.gk : "money", who: WHO[r.gw] ? r.gw : "fr", occ: r.go || "no", val: pos(r.gv), paid: pos(r.gp) };
    }).filter(function (r) { return r.val; });
    if (!all.length) return { empty: true, emptySub: "Enter the value of at least one gift you received this year.", n: none };
    var list = all.filter(function (r) { return !r.d || (r.d >= START && r.d <= END); }), out = all.length - list.length;
    if (!list.length) return { empty: true, emptySub: "Enter a date from " + words(START) + " to " + words(END) + ": the count starts afresh each tax year.", n: none };
    list.sort(function (a, b) { var x = a.d || "9", y = b.d || "9"; return x < y ? -1 : x > y ? 1 : a.no - b.no; });

    var B = { money: { name: "Money", sum: 0, over: "" }, prop: { name: "Other property, free", sum: 0, over: "" }, buy: { name: "Other property, bought below value: the shortfall", sum: 0, over: "" } };
    var lands = [], free = 0, outside = 0, log = [], undated = 0, cousin = 0, hufWed = 0, paidMoney = 0;
    list.forEach(function (r) {
      var bought = r.kind !== "money" && r.paid > 0, gain = bought ? Math.max(0, r.val - r.paid) : r.val;
      var why = exempt(r, huf), what = KIND[r.kind] + (bought ? ", bought for " + M(r.paid) : ""), from = (r.d ? words(r.d) : "No date") + ", " + WHO[r.who].toLowerCase().replace("huf", "HUF");
      if (!r.d) undated++;
      if (r.kind === "money" && r.paid) paidMoney++;
      if (huf && r.occ === "wed" && !why) hufWed++;
      if (why) { if (r.kind === "out") outside += gain; else free += gain; log.push([what, from + ". Left out: " + why.charAt(0).toLowerCase() + why.slice(1), gain]); return; }
      if (r.who === "cou") cousin++;
      if (r.kind === "land") {
        var line = bought ? Math.max(LIM, 0.1 * r.paid) : LIM, tx = gain > line ? gain : 0;
        lands.push({ gain: gain, tax: tx, line: line, bought: bought });
        log.push([what, from + ". " + (tx ? "Over " : "Within ") + M(line) + (bought ? ", the higher of " + M(LIM) + " and 10% of the price" : ", tested on its own"), gain]);
        return;
      }
      var b = B[r.kind === "money" ? "money" : bought ? "buy" : "prop"], was = b.sum;
      b.sum += gain;
      if (was <= LIM && b.sum > LIM) b.over = r.d || "?";
      log.push([what, from + ". Running total " + M(b.sum), gain]);
    });

    var rows = [], taxable = 0, keys = ["money", "prop", "buy"], room = {}, crossed = [];
    keys.forEach(function (k) {
      var b = B[k]; b.tax = b.sum > LIM ? b.sum : 0; room[k] = Math.max(0, LIM - b.sum); taxable += b.tax;
      rows.push({ cls: b.tax ? "hi" : "", cells: [b.name, b.sum, b.tax ? "Crossed" : M(room[k]), b.tax] });
      if (b.tax && b.over !== "?") crossed.push(b.name.split(":")[0] + " crossed " + M(LIM) + " on " + words(b.over) + ".");
    });
    lands.forEach(function (l, i) {
      taxable += l.tax;
      rows.push({ cls: l.tax ? "hi" : "", cells: ["Land or building" + (lands.length > 1 ? " " + (i + 1) : "") + (l.bought ? ": the shortfall" : ""), l.gain, l.tax ? "Crossed" : "Its own test", l.tax] });
    });

    var o = { regime: v.reg === "old" ? "old" : "new", year: YEAR, other: pos(v.inc), std: 0 };
    // An HUF gets no rebate; the slabs are the same, so it is worked out like a person without one.
    if (huf) o.resident = false;
    var t0 = TB.tax.compute(o).total; o.other += taxable;
    var extra = TB.tax.compute(o).total - t0, hint = [], notes = [];

    if (!taxable && B.money.sum && room.money < LIM / 5) hint.push("<b>Close to the line.</b> " + (room.money ? "More than " + M(room.money) + " of further money from non-relatives by " + words(END) + " makes the whole total taxable, not only the excess."
      : "Any more money from non-relatives by " + words(END) + " makes the whole total taxable, not only the excess."));
    if (cousin) hint.push("<b>Cousins, nephews and nieces are not relatives</b> in this list, so what they give counts. The rule looks at who gives: an uncle’s gift to you is exempt, a nephew’s is not.");
    if (hufWed) hint.push("<b>The marriage exception is for an individual.</b> A gift to the HUF at a wedding counts unless a member gave it.");
    if (out) notes.push(out + (out === 1 ? " receipt is" : " receipts are") + " dated outside " + words(START) + " to " + words(END) + " and left out.");
    if (undated) notes.push(undated + (undated === 1 ? " receipt has" : " receipts have") + " no date. Counted in this tax year, last in the running total.");
    if (paidMoney) notes.push("A price paid is ignored on a money gift. Money you must return is a loan, not a gift.");
    if (outside) notes.push(M(outside) + " of things such as a car, phone or furniture is left out: “property” in this rule is a closed list.");
    if (v.inc == null || !(v._given || {}).inc) notes.push("No other income entered, so the tax is on the gifts alone. Enter your income for a truer figure.");

    var nx = [["gift-tax-calculator", "See the tax rules for each kind of gift"]];
    if (B.prop.sum) nx.unshift(["crypto-gift-and-swap-checker", "Was some of it crypto? Tax on the gift and on a later swap"]);
    nx.push(["cash-rules-checker", "Got it in cash? Check the cash limits"]);
    var head = ["Test", "So far", "Room left", "Taxable"];
    return {
      verdict: taxable ? "<em>" + M(taxable) + "</em> of your gifts is taxable: " + (extra ? "about <em>" + M(extra) + "</em> more tax" : "no more tax on this income")
        : "<em>Nothing taxable</em> so far: room for " + M(room.money) + " more in money",
      sub: taxable ? (crossed.join(" ") + " It is income from other sources, taxed at your slab rates.").trim()
        : "Each kind has its own " + M(LIM) + " line for " + YEAR + ". " + (free ? M(free) + " is exempt and does not use any of it." : ""),
      table: { head: head, rows: rows },
      rows: [["Exempt receipts", free], ["Taxable gifts", taxable], ["Extra tax", extra]],
      hint: hint.join("<br>"), work: log.concat([["Tax without the gifts", "On your other income", t0], ["Tax with the taxable gifts", "Surcharge and cess included", t0 + extra]]), notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li><a href=\"../" + x[0] + "/\">" + x[1] + "</a></li>"; }).join("") + "</ul></div>",
      n: { taxable: taxable, exempt: free, outside: outside, extra: extra, money: B.money.sum, prop: B.prop.sum, buy: B.buy.sum, roomMoney: room.money, roomProp: room.prop, roomBuy: room.buy,
        land: lands.reduce(function (a, l) { return a + l.tax; }, 0), left: out },
      text: "Gifts in " + YEAR + ": " + M(taxable) + " taxable, " + M(free) + " exempt. Room left for money: " + M(room.money) + ".",
      csv: [["Receipt", "Detail", "Amount"]].concat(log, [[], head], rows.map(function (r) { return r.cells; }), [[], ["Extra tax", "", extra]])
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
