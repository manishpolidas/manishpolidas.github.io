/* TDS on large payments by an individual or HUF to one contractor, professional or broker: section 393(1) Table item 6(ii) of
   the Income-tax Act, 2025 (old 194M). The rate, the limit and the no-PAN rate come from the page's data (the TDS rate finder's
   row). Once the year's total to the payee is above the limit, TDS is on the entire amount (393(1)(a)): the crossing payment
   carries the TDS on the earlier payments, and every later payment has the rate taken from it. Deposit with Form 141 within
   30 days from the end of the month of deduction (rule 218(3) and (5)); certificate, Form 132, 15 days after that (rule 215(1)).
   TB.tdsp.large is pure: dates are "YYYY-MM-DD" strings, so tests can call it directly. */
(function () {
  var T = TB.T, M = T.money, P = TB.tdsp;
  var D = T.data() || {};
  var ROW = { rate: D.rate, thr: D.thr, np: D.np };
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
  };
  var fmtIso = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };

  // pays: [{dt, amt}]; ys: first year of the tax year (2026 for 2026-27); noPan: true when no valid PAN; row: {rate, thr, np}.
  P.large = function (pays, ys, noPan, row) {
    row = row || ROW;
    var items = [], skipped = 0, order = 0;
    (pays || []).forEach(function (p) {
      if (!p) return;
      var amt = Math.max(0, +p.amt || 0);
      if (!amt && !p.dt) return;
      if (!amt || !valid(p.dt) || p.dt < ys + "-04-01" || p.dt > (ys + 1) + "-03-31") { skipped++; return; }
      items.push({ i: order++, dt: p.dt, amt: amt });
    });
    items.sort(function (x, y) { return x.dt < y.dt ? -1 : x.dt > y.dt ? 1 : x.i - y.i; });
    var rate = noPan ? Math.max(row.np || 0, row.rate) : row.rate;
    var total = 0, crossed = -1, tds = 0, short = 0;
    items.forEach(function (x, k) {
      var prior = total;
      total += x.amt;
      x.cum = total;
      if (crossed >= 0) { x.base = x.amt; x.catchup = 0; }
      else if (total > row.thr) { crossed = k; x.base = total; x.catchup = prior; }
      else { x.base = 0; x.catchup = 0; }
      x.tds = Math.round(x.base * rate);
      x.tds2 = Math.round(x.base * row.rate);
      x.net = Math.max(0, x.amt - x.tds);
      x.short = Math.max(0, x.tds - x.amt);
      tds += x.tds; short += x.short;
      if (x.tds) {
        var m = +x.dt.slice(5, 7) - 1, y = +x.dt.slice(0, 4), due = P.due(y, m), cert = new Date(due.getTime() + 15 * 86400000);
        x.due = due; x.cert = cert;
      }
    });
    var tds2 = items.reduce(function (s, x) { return s + x.tds2; }, 0);
    return { items: items, total: total, tds: tds, tds2: tds2, rate: rate, crossed: crossed, applies: crossed >= 0, short: short,
      skipped: skipped, net: total - tds + short };
  };

  TB.tool({
    calc: function (v) {
      var ys = parseInt(TB.year(), 10);
      var pays = T.list(v, "pay").map(function (x) { return { dt: x.dt, amt: x.amt }; });
      if (!pays.some(function (p) { return (+p.amt || 0) > 0; })) return { empty: true, emptySub: "Enter each payment to this payee, with its date." };
      var base = { n: { total: 0, tds: 0, applies: 0, rate: 0, net: 0, shortfall: 0 } };
      var biz = "A payment for a business whose turnover was above ₹1 crore (or professional receipts above ₹50 lakh) last year, or by a company or firm, follows the business rows, with a TAN and quarterly statements. See the " +
        a("tds-rate-finder", "TDS rate finder") + " and the " + a("tds-deductor-ledger", "TDS ledger for payers") + ".";
      if (v.payer === "bigb")
        return Object.assign(base, { verdict: "This tool covers family payments only", sub: biz, notes: ["Information, not advice."] });
      if (v.payer === "bigp" && v.kind === "comm")
        return Object.assign(base, { verdict: "Commission follows the business row for you", sub: "With business or professional receipts above the limits last year, commission or brokerage is under section 393(1) item 1(ii): 2% once it is above ₹20,000 in the year, with a TAN. There is no personal-payment exception for it. See the " + a("tds-rate-finder", "TDS rate finder") + ".", notes: ["Information, not advice."] });
      if (v.res === "nri")
        return Object.assign(base, { verdict: "A non-resident payee is a different rule", sub: "Payments to a non-resident are under section 393(2), usually at higher rates, with a TAN. See the " + a("tds-rate-finder", "TDS rate finder") + ".", notes: ["Information, not advice."] });
      var noPan = v.pan === "n", h = P.large(pays, ys, noPan, ROW);
      var yr = ys + "-" + String(ys + 1).slice(2);
      if (!h.items.length)
        return { empty: true, emptySub: "Enter at least one payment with a date in the tax year " + yr + " (1 April " + ys + " to 31 March " + (ys + 1) + ")." };
      var lim = M(ROW.thr), pct = T.pct(h.rate, 0);
      var tbl = h.items.map(function (x, k) {
        return [fmtIso(x.dt), x.amt, x.cum, x.tds, x.tds ? x.net : x.amt, x.due ? P.fmt(x.due) : (k === h.crossed ? "" : "No TDS")];
      });
      var table = { head: ["Date", "Payment", "Total so far", "TDS", "Net to pay", "Deposit by"], rows: tbl };
      var skippedNote = h.skipped ? h.skipped + " payment" + (h.skipped > 1 ? "s" : "") + " with no valid date, or a date outside " + yr + ", " + (h.skipped > 1 ? "were" : "was") + " left out." : "";
      var bigpNote = v.payer === "bigp" ? "Your business or profession was above the limits last year, and this is a personal payment. Section 393(4) table items 8(b) and 9 switch off the contractor and fee rows for personal payments, so this 2% row is shown; this reading is not confirmed here: check." : "";
      if (!h.applies)
        return Object.assign(base, {
          verdict: "No TDS on these payments",
          sub: "The year’s total to this payee, " + M(h.total) + ", is not above " + lim + "." + (h.total === ROW.thr ? " Exactly " + lim + " is not above the limit." : " TDS starts when the total goes above " + lim + ": " + M(ROW.thr - h.total) + " more and the next payment would carry it."),
          table: table, csv: null,
          notes: [bigpNote, skippedNote, "Section 393(1) table item 6(ii) of the Income-tax Act, 2025 (old 194M). Information, not advice."].filter(Boolean),
          n: Object.assign(base.n, { total: h.total, net: h.total })
        });
      var c = h.items[h.crossed], first = c.due;
      var later = h.items.length - h.crossed - 1;
      var work = [["Total paid to this payee", h.items.length + " payment" + (h.items.length > 1 ? "s" : "") + " in " + yr, h.total],
        ["Limit crossed", "On " + fmtIso(c.dt) + ": the total reached " + M(c.cum) + ", above " + lim, ""],
        ["Rate", noPan ? "No PAN or inoperative PAN, section 397(2)(b)" : "Section 393(1) item 6(ii)", pct],
        ["TDS at the crossing payment", pct + " of the whole " + M(c.cum) + (c.catchup ? ", including " + M(c.catchup) + " paid earlier" : ""), c.tds]];
      if (later) work.push(["TDS on later payments", pct + " of each of the " + later + " later payment" + (later > 1 ? "s" : ""), h.tds - c.tds]);
      work.push(["Total TDS", "", h.tds]);
      var r = {
        verdict: "Deduct <em>" + M(h.tds) + "</em> in TDS",
        sub: "Start with the payment on " + fmtIso(c.dt) + ": " + (c.short ? "the TDS of " + M(c.tds) + " is more than that payment, so pay nothing from it and find " + M(c.short) + " more" : "pay " + M(c.net) + " and keep back " + M(c.tds)) +
          ". Deposit it with Form 141 by " + P.fmt(first) + ".",
        rows: [["Paid to this payee in " + yr, h.total], ["TDS at " + pct, h.tds], ["Net paid to the payee", h.net], c.short ? ["Shortfall at the crossing payment", c.short] : null,
          ["First Form 141 due date", P.fmt(first)], ["Certificate (Form 132) by", P.fmt(c.cert)]],
        work: work, table: table,
        hint: "<b>What to do.</b><ol><li>Ask the payee for a valid PAN" + (noPan ? " (20% is deducted without it)" : "") + ".</li>" +
          "<li>On " + fmtIso(c.dt) + ", keep back " + M(c.tds) + (later ? ", and " + pct + " of each later payment to this payee" : "") + ".</li>" +
          "<li>Pay each month’s TDS with the Form 141 challan-cum-statement on the e-filing portal, within 30 days from the end of that month. No TAN is needed.</li>" +
          "<li>Download the certificate (Form 132) from TRACES and give it to the payee within 15 days of the Form 141 due date.</li></ol>",
        notes: [
          c.short ? "The TDS on the crossing payment (" + M(c.tds) + ") is more than the payment (" + M(c.amt) + ") by " + M(c.short) + ". You may have to pay that from your own pocket or keep it back from later payments; the Act text does not spell this out, so check." : "",
          noPan ? "With a valid PAN it would be " + T.pct(ROW.rate, 0) + ": " + M(h.tds2) + ". The cap at the last month’s rent in section 397(2)(e) is for rent only." : "",
          bigpNote, skippedNote,
          "The limit is counted for this one payee, adding contract work, fees and commission together. Section 393(1) table item 6(ii) of the Income-tax Act, 2025 (old 194M), for tax year " + yr + ". Late interest and fee are not worked out here. Information, not advice."].filter(Boolean),
        n: { total: h.total, tds: h.tds, applies: 1, rate: h.rate, net: h.net, shortfall: h.short, tds2: h.tds2, cross: h.crossed + 1,
          cross_tds: c.tds, catchup: c.catchup, due_d: first.getUTCDate(), due_m: first.getUTCMonth() + 1, due_y: first.getUTCFullYear(),
          cert_d: c.cert.getUTCDate(), cert_m: c.cert.getUTCMonth() + 1, skipped: h.skipped },
        text: "TDS on payments over " + lim + " (393(1) item 6(ii)): " + M(h.tds) + " on " + M(h.total) + "; first deposit by " + P.fmt(first) + "."
      };
      return P.csv(r);
    }
  });
})();
