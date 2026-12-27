/* No PAN: the higher TDS or TCS rate (tools/no_pan_rate.py). Income-tax Act, 2025, section 397(2) (old 206AA and 206CC). TDS rates, limits
   and no-PAN rates are the TDS rate finder's rows, passed in by the page; TCS is TB.TCS.calc (static/t/tds-tcs.js, loaded first). */
(function () {
  var T = TB.T, M = T.money, D = T.data() || { rows: [], floor: 0 }, SLUG = "no-pan-higher-tds-rate", CAP = 1e13, ONE = 30000;
  var pos = function (x) { return x > 0 && x <= CAP ? Math.round(x) : 0; };
  var pc = function (x) { return Math.round(x * 100000) / 1000 + "%"; };
  function find(id) { return D.rows.filter(function (r) { return r.id === id; })[0] || null; }

  // The part of a payment g that TDS is worked on. prior: earlier payments this year; done: TDS was cut on those too.
  function base(row, g, prior, done, noPan, last) {
    var tot = g + prior, thr = row.thr;
    if (row.mode === "none" || !thr || (row.id === "ecom" && noPan)) return g;
    if (row.mode === "single") return g > thr ? g : 0;
    if (row.mode === "excess") return Math.max(0, tot - thr) - Math.max(0, prior - thr);
    if (/^rent-(ind|bld|mach)$/.test(row.id)) return (last || tot / 12) > D.rentMonth ? tot - (done ? prior : 0) : 0;
    var over = row.id === "property" || row.id === "epf" ? tot >= thr : tot > thr;
    if (over) return prior > thr || done ? g : tot;
    return row.mode === "cont" && g > ONE ? g : 0;
  }
  // Tax on payment g. Rent paid by an individual: with no PAN, not more than the last month's rent (section 397(2)(e)).
  function tax(o, g, noPan) {
    var b = base(o.row, g, o.prior, o.done, noPan, o.last), t = Math.round(b * (noPan ? o.high : o.rate)), cap = 0;
    if (noPan && o.row.id === "rent-ind" && o.last && t > o.last) { t = o.last; cap = 1; }
    return { base: b, tax: t, gross: g, cap: cap };
  }
  // The payer promised a net amount: the income is increased until the net is left (section 393(10)).
  function grossUp(o, net, noPan) {
    var g = net, i, x;
    for (i = 0; i < 200; i++) { x = tax(o, g, noPan); if (Math.abs(net + x.tax - g) < 1) break; g = net + x.tax; }
    return tax(o, g, noPan);
  }

  function calc(v) {
    var id = String(v.hpay || ""), tcs = id.slice(0, 2) === "c:", key = id.slice(2), amt = pos(v.hamt), prior = pos(v.hprior), cut = pos(v.hcut);
    if (!amt) return { empty: true, emptySub: "Enter the amount being paid." };
    var pan = v.hpan === "ok" || v.hpan === "inop" ? v.hpan : "no", noPan = pan !== "ok", hint = [], notes = [], todo = [], work = [], row = null, A, B, name, exempt = "", bearer = "payee", o;
    var other = tcs ? "buyer" : "payee";

    if (tcs) {
      var run = function (p) { var r = TB.TCS.calc({ kind: key, amt: amt, prior: prior, pan: p, tax: 0, sal: "s" }).n; return { base: r.base, tax: r.tcs, rate: r.rate, gross: amt }; };
      name = D.tcs[key]; A = run("y"); B = run("n");
      if (v.hpe && noPan) { exempt = "the buyer is a non-resident with no permanent establishment in India"; B = A; }
    } else {
      row = find(key);
      if (!row) return { empty: true, emptySub: "Choose what the payment is for." };
      name = row.name; o = { row: row, prior: prior, done: !!v.hdone, last: pos(v.hlast), rate: row.rate, high: Math.max(row.np || D.floor, row.rate || 0) };
      if (key === "nr") {
        if (!(v.hnr > 0) || v.hnr > 100) return { empty: true, emptySub: "Enter the rate that applies when the non-resident has a PAN, such as the treaty rate." };
        o.rate = v.hnr / 100; o.high = Math.max(D.floor, o.rate);
        if (v.hdet && noPan) { exempt = "the non-resident gave the details and papers rule 217 asks for"; o.high = o.rate; }
      }
      bearer = v.hnet === "payer" ? "payer" : "payee";
      A = bearer === "payer" ? grossUp(o, amt, false) : tax(o, amt, false); B = bearer === "payer" ? grossUp(o, amt, true) : tax(o, amt, true);
      A.rate = o.rate; B.rate = o.high;
    }

    var use = noPan ? B : A, extra = B.tax - A.tax, out = function (x) { return tcs ? amt + x.tax : x.gross - x.tax; }, word = tcs ? "TCS" : "TDS", act = tcs ? "collect" : "deduct";
    var short = cut ? use.tax - cut : 0, rate = pc(use.rate);
    var n = { rate: Math.round(use.rate * 100000) / 1000, tax: use.tax, base: use.base, normal: A.tax, high: B.tax, extra: extra, gross: use.gross, net: out(use), short: short };

    var verdict, sub;
    if (!use.tax) {
      verdict = "<em>No " + word + "</em> on this payment, PAN or not";
      sub = use.base ? "The rate for this payment is nil." : "The amount is within the limit, so no tax is due yet. The higher rate applies only when tax is due.";
      if (pan === "ok" && B.tax) { verdict = "<em>No TDS</em> on this payment, because there is a PAN"; sub = "Without a PAN or Aadhaar the limit does not apply, and " + M(B.tax) + " would be due."; }
    } else {
      verdict = (tcs ? "Collect" : "Deduct") + " <em>" + M(use.tax) + "</em>, at " + rate;
      if (!noPan) sub = extra > 0 ? "The PAN keeps the rate low. Without it, " + M(B.tax) + " would be due." : "The rate would be the same without a PAN.";
      else if (exempt) sub = "The normal rate stays, because " + exempt + ".";
      else if (extra > 0) sub = "That is <b>" + M(extra) + "</b> more than with a valid PAN. " + (tcs ? "The buyer pays it on top of the price." : bearer === "payer" ? "You bear it, because you promised a fixed net amount." : "It comes out of what the payee receives.");
      else sub = "The missing PAN does not raise this rate: it is already at or above the higher rate.";
    }
    if (use.cap) sub += " The " + rate + " figure is limited to the last month’s rent.";

    if (cut && short > 0) hint.push("<b>You are " + M(short) + " short.</b> " + (tcs ? "Collect" : "Deduct") + " the rest before the deposit date. Interest may run on the short amount.");
    else if (cut && short < 0) hint.push("<b>" + M(-short) + " more than needed was " + (tcs ? "collected" : "deducted") + ".</b> Check the amount and the PAN before you deposit it.");
    if (noPan && !exempt && extra > 0) hint.push("<b>Not paid yet?</b> A valid PAN before the payment saves " + M(extra) + (tcs ? " of cash for the buyer." : bearer === "payer" ? " for you." : " of cash for the payee."));

    var rows = [["Amount " + word + " is worked on", use.base], ["Rate that applies", rate], [word + " to " + act, use.tax]];
    if (bearer === "payer") rows.push(["Your cost before " + word, use.gross]);
    rows.push([tcs ? "Buyer pays in all" : "Payee receives", out(use)]);
    if (cut) rows.push(["Already " + (tcs ? "collected" : "deducted"), cut], [short < 0 ? "Too much" : "Still to " + act, Math.abs(short)]);

    var table = { head: ["", "Valid PAN", "No valid PAN"], rows: [
      ["Rate", pc(A.rate), pc(B.rate)], [word, A.tax, B.tax],
      bearer === "payer" ? ["Your cost", A.gross, B.gross] : [tcs ? "Buyer pays in all" : "Payee receives", out(A), out(B)]] };

    if (tcs) work.push(["Normal rate", "Section 394(1) rate for " + name.toLowerCase(), pc(A.rate)],
      ["Rate without a valid PAN", exempt ? "Not raised: " + exempt : "The higher of twice the rate or 5%, up to 20%", pc(B.rate)]);
    else work.push(["Normal rate", key === "nr" ? "As you entered" : "Section " + row.n25 + " (old " + row.old + ")", pc(A.rate)],
      ["Rate without a valid PAN", exempt ? "Not raised: " + exempt : "The higher of the normal rate and " + pc(row.np || D.floor), pc(B.rate)]);
    if (bearer === "payer") work.push(["Payment before " + word, "Raised so that " + M(amt) + " is left", use.gross]);
    work.push(["Amount " + word + " is worked on", use.base ? (prior ? "After your earlier payments and the year’s limit" : "") : "Within the limit", use.base],
      [word, use.cap ? "Limited to the last month’s rent" : pc(use.rate) + " of the amount", use.tax]);

    if (row && key !== "nr") notes.push("The limit for this payment: " + row.tt + ".");
    if (row && prior && !v.hdone && use.base > use.gross) notes.push("Your earlier payments are included, because the year’s total has now crossed the limit.");
    if (row && key === "rent-ind" && !o.last) notes.push("Enter the last month’s rent. The ₹50,000 test is monthly, and with no PAN the TDS cannot be more than that month’s rent. Until then, the rent is spread over 12 months.");
    if (row && (key === "rent-bld" || key === "rent-mach") && !o.last) notes.push("Enter the last month’s rent if this is not a full year’s rent. The ₹50,000 test is monthly; until then, the rent is spread over 12 months.");
    if (row && key === "ecom") notes.push("The ₹5 lakh limit is only for an individual or HUF seller who has given a PAN or Aadhaar. For any other seller TDS starts from the first rupee.");
    if (key === "nr") notes.push("The higher rate is shown without surcharge and cess. Tax rates in the Finance Act have both added, so use the total rate you would deduct.");
    if (tcs && D.lrs.indexOf(key) >= 0) notes.push("The LRS limit is counted across all of the buyer’s remittances in the year. A bank usually needs a PAN before it sends money under the LRS at all.");
    if (pan === "inop") notes.push("An inoperative PAN has the same effect as no PAN from the date it stopped working until it works again (rule 162(3) as first notified).");

    if (noPan && !exempt && use.tax) {
      todo.push(pan === "inop" ? "Ask the " + other + " to link Aadhaar and get the PAN working. Check its status again on the day you pay." : "Ask the " + other + " in writing for a valid PAN before you pay, and check it on the e-filing portal.");
      todo.push("If it does not come in time, " + act + " " + M(use.tax) + " and tell the " + other + " why.");
      todo.push("Do not apply a lower rate from a declaration that has no valid PAN on it.");
    } else if (exempt && !tcs) todo.push("Keep the payee’s name, e-mail, phone, address abroad, tax residency certificate and tax number with your TDS papers.");
    else if (exempt) todo.push("Keep the buyer’s written statement that it has no fixed place of business in India.");
    else if (use.tax) todo.push("Quote the PAN in the TDS or TCS statement so the credit reaches the " + other + ".");
    if (use.tax) todo.push("Deposit the tax by the due date, and give the " + other + " the certificate.");
    else todo.push("Keep a running total for the year, and get the PAN now in case the limit is crossed.");

    return { verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: table, work: work, notes: notes, n: n,
      next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
      text: name + ": " + T.strip(verdict) + ". " + T.strip(sub),
      csv: [["Item", "Amount"]].concat(rows, [table.head], table.rows) };
  }
  TB.calc = TB.calc || {}; TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
