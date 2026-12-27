/* Depreciation block register: several blocks of assets through tax year 2026-27 under the Income-tax Act, 2025.
   Each block as static/t/biz-asset-sale.js: depreciation at the block's rate on its written-down value, half the
   rate for an asset bought in the year and used under 180 days (section 33(3), (4)); the sale price comes off the
   block, not below nil (section 41(1)(c)), first from the full-rate value, then from the half-rate additions; a sale
   above the block plus expenses is a short-term capital gain (section 74(2)); a block sold out gets no depreciation
   and gives a short-term gain or loss (section 74(3)). Additional depreciation (section 33(8), (9)) on the year's
   additions when ticked, plus last year's held-over part, old regime only (section 202(2)(a)(vi)); it also comes off
   the written-down value. Rows are read from the field values (blk_1, open_1, ...), so the sums do not need the page.
   Figures from tools/depreciation_block.py through TB.T.data(). */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, BL = {}, DAY = 864e5;
  D.blocks.forEach(function (b) { BL[b.k] = b; });
  var on = function (x) { return x === true || x === "1" || x === 1 || x === "on"; };
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var esc = TB.esc;
  function utc(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    if (!m) return NaN;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]), d = new Date(t);
    return d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] ? t : NaN;
  }

  // One block. Returns {err} or the block's figures.
  function block(r, oldReg) {
    var b = BL[r.blk] || BL.pm15, rate = b.rate, hr = rate * R.halfPct / 100;
    var open = amt(r.open), a = [amt(r.a1), amt(r.a2)], dt = [r.d1, r.d2], sale = amt(r.sale), exp = amt(r.exp);
    var ended = on(r.end), carry = amt(r.carry), y0 = utc(R.yFrom), y1 = utc(R.yTo), full = 0, half = 0, days = [];
    for (var i = 0; i < 2; i++) {
      if (!a[i]) { days.push(null); continue; }
      if (!dt[i]) return { err: "Enter the date each asset you bought was first put to use." };
      var d = utc(dt[i]);
      if (isNaN(d) || d < y0 || d > y1) return { err: "Enter dates from 1 April 2026 to 31 March 2027: this works out tax year 2026-27." };
      var n = Math.round((y1 - d) / DAY) + 1;
      days.push(n);
      if (n < R.halfDays) half += a[i]; else full += a[i];
    }
    var value = open + full + half, o = { b: b, rate: rate, open: open, full: full, half: half, sale: sale, exp: exp, days: days,
      a: a, depF: 0, depH: 0, dep: 0, add: 0, addNext: 0, close: 0, gain: 0, kind: "" };
    var addOk = oldReg && b.pm && on(r["new"]);
    if (ended) { o.kind = "end"; o.gain = sale - exp - value; }
    else if (sale - exp - value > 0) { o.kind = "gain"; o.gain = sale - exp - value; }
    else if (sale >= value) o.kind = "nil";
    else {
      o.kind = "dep";
      var baseF = open + full - sale, baseH = half;
      if (baseF < 0) { baseH += baseF; baseF = 0; }
      o.depF = Math.round(baseF * rate / 100); o.depH = Math.round(baseH * hr / 100); o.dep = o.depF + o.depH;
      var room = baseF + baseH - o.dep;
      if (addOk) o.add = Math.round(full * R.addFull / 100 + half * R.addHalf / 100);
      if (oldReg && carry) o.add += carry;
      o.add = Math.min(o.add, room);
      o.close = room - o.add;
    }
    if (addOk && half) o.addNext = Math.round(half * R.addHalf / 100);
    o.addOk = addOk; o.carryLost = carry && (o.kind !== "dep" || !oldReg) ? carry : 0;
    return o;
  }

  function calc(v) {
    var rows = [];
    for (var i = 1; i <= R.most; i++) {
      if (v["blk_" + i] == null && v["open_" + i] == null && v["a1_" + i] == null && v["sale_" + i] == null) continue;
      var r = { _i: i };
      ["blk", "open", "a1", "d1", "a2", "d2", "sale", "exp", "end", "new", "carry"].forEach(function (k) { r[k] = v[k + "_" + i]; });
      if (amt(r.open) || amt(r.a1) || amt(r.a2) || amt(r.sale)) rows.push(r);
    }
    if (!rows.length) return { empty: true, emptySub: "Enter a block’s value, an asset you bought or a sale." };
    var oldReg = v.reg === "old", out = [], tot = { dep: 0, add: 0, close: 0, gain: 0, loss: 0, open: 0, addNext: 0 };
    for (var j = 0; j < rows.length; j++) {
      var o = block(rows[j], oldReg);
      if (o.err) return { empty: true, emptySub: o.err + " See block " + (j + 1) + "." };
      o.n = j + 1; out.push(o);
      tot.dep += o.dep; tot.add += o.add; tot.close += o.close; tot.open += o.open; tot.addNext += o.addNext;
      if (o.gain > 0) tot.gain += o.gain; else if (o.gain < 0) tot.loss -= o.gain;
    }
    var allDep = tot.dep + tot.add;
    var res = { n: { dep: tot.dep, add: tot.add, total: allDep, close: tot.close, gain: tot.gain, loss: tot.loss, addNext: tot.addNext, blocks: out.length,
      b: out.map(function (o) { return { dep: o.dep, depF: o.depF, depH: o.depH, add: o.add, close: o.close, gain: o.gain, kind: o.kind }; }) } };
    res.verdict = "Depreciation for 2026-27: <em>" + M(allDep) + "</em>";
    res.sub = "Across " + out.length + " block" + (out.length === 1 ? "" : "s") + ", carried to 2027-28 at " + M(tot.close) + "." +
      (tot.gain ? " Short-term capital gain " + M(tot.gain) + "." : "") + (tot.loss ? " Short-term capital loss " + M(tot.loss) + "." : "");
    res.rows = [["Normal depreciation", tot.dep]];
    if (tot.add) res.rows.push(["Additional depreciation", tot.add]);
    res.rows.push(["Written-down value on 31 March 2027", tot.close]);
    if (tot.gain) res.rows.push(["Short-term capital gain (section 74)", tot.gain]);
    if (tot.loss) res.rows.push(["Short-term capital loss (section 74)", tot.loss]);
    if (tot.addNext) res.rows.push(["Additional depreciation held over to 2027-28", tot.addNext]);

    var label = { dep: "Depreciated", gain: "Gain, block at nil", nil: "Nil, no depreciation", end: "Block ended" };
    res.table = { cls: "dbr-t", head: ["Block", "Rate", "1 April 2026", "Added", "Sold", "Depreciation", "Additional", "31 March 2027", "Gain or loss", "Status"],
      rows: out.map(function (o) {
        return [o.n + ". " + esc(o.b.name), o.rate + "%", o.open, o.full + o.half, o.sale, o.dep, o.add, o.close, o.gain, label[o.kind]];
      }),
      foot: ["Total", "", tot.open, "", "", tot.dep, tot.add, tot.close, tot.gain - tot.loss, ""] };

    var work = [];
    out.forEach(function (o) {
      var p = "Block " + o.n + ": ";
      o.days.forEach(function (d, k) { if (d !== null) work.push([p + (k ? "second" : "first") + " asset bought", d + " days in use: " + (d < R.halfDays ? "half rate" : "full rate"), o.a[k]]); });
      if (o.kind === "dep") {
        work.push([p + "depreciation at " + o.rate + "%", "Section 33(3)" + (o.depH ? "; half rate on assets used under " + R.halfDays + " days, section 33(4)" : ""), o.dep]);
        if (o.add) work.push([p + "additional depreciation", "Section 33(9)", o.add]);
        work.push([p + "written-down value on 31 March 2027", "Section 41(1)(c)", o.close]);
      } else {
        work.push([p + (o.gain < 0 ? "short-term capital loss" : "short-term capital gain"), o.kind === "end" ? "Section 74(3)" : "Section 74(2)", o.gain]);
      }
    });
    res.work = work;

    var notes = [];
    if (!oldReg && out.some(function (o) { return o.b.pm; })) notes.push("New regime: no additional depreciation (section 202(2)(a)(vi)). Normal depreciation stays.");
    if (out.some(function (o) { return o.addOk; })) notes.push("Additional depreciation only for a manufacturer or a power business, on new machinery or plant not used before by anyone, not in an office or a home, and not an office appliance or road vehicle (section 33(8)). It is taken off the written-down value too.");
    if (tot.addNext) notes.push("The other " + R.addHalf + "% on new machinery used under " + R.halfDays + " days, " + M(tot.addNext) + ", comes in 2027-28 (section 33(9)(b)): note it for next year’s row.");
    if (out.some(function (o) { return o.carryLost; })) notes.push("Held-over additional depreciation is left out for a block that ended, fell to nil, or in the new regime: the Act does not say plainly; check with your tax adviser.");
    if (out.some(function (o) { return o.kind === "dep" && o.half && o.sale; })) notes.push("A sale is taken off the full-rate value first, then the half-rate additions, as the return’s depreciation schedule has done.");
    if (tot.gain || tot.loss) notes.push("A gain or loss on a block of depreciated assets is short-term however long you held them (section 74(2) and (3)).");
    notes.push("Depreciation beyond the year’s profit carries forward (section 33(11)).");
    res.notes = notes;
    res.next = '<div class="nx"><p><b>Next steps</b></p><ul class="dbr-l"><li>Download the CSV for your books; the register stays in this browser until you clear it.</li>' +
      "<li>Next year, enter each block’s value on 31 March 2027 as its opening value.</li>" +
      (tot.gain ? "<li>Add the short-term gain to your capital gains for the year.</li>" : "") + "</ul></div>";
    res.csv = [["Block", "Rate %", "WDV 1 April 2026", "Added", "Sold", "Depreciation", "Additional", "WDV 31 March 2027", "Gain or loss", "Status"]].concat(
      out.map(function (o) { return [o.b.name, o.rate, o.open, o.full + o.half, o.sale, o.dep, o.add, o.close, o.gain, label[o.kind]]; }));
    res.share = "Depreciation register for 2026-27: " + T.strip(M(allDep)) + " across " + out.length + " blocks.";
    return res;
  }

  TB.calc["depreciation-block-calculator"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "depreciation-block-calculator") TB.tool({
    calc: calc,
    init: function () {
      var c = document.getElementById("dbr-clear"), r = document.getElementById("treset"), m = document.getElementById("dbr-msg");
      if (c && r) c.addEventListener("click", function () { r.click(); if (m) m.textContent = "Register cleared from this browser."; });
    }
  });
})();
