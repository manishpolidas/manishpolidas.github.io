/* TDS rate finder: search a payment, see its 2026-27 rate, threshold, section, no-PAN rate, deadlines; and work out the TDS. */
(function () {
  var T = TB.T;
  var D = T.data() || { rows: [], cats: {} };

  function find(id) { for (var i = 0; i < D.rows.length; i++) if (D.rows[i].id === id) return D.rows[i]; return null; }

  // The TDS to deduct now, and the amount it is worked on. done: of prior, the amount TDS was already worked on (as the TDS
  // deductor ledger's running figure), so a catch-up once the year's limit is passed taxes only the rest.
  function work(row, amt, prior, done) {
    var total = amt + prior, base = 0, why = "";
    if (row.mode === "none") { base = amt; why = "no limit: from the first rupee"; }
    else if (row.mode === "single") {
      if (amt > row.thr) { base = amt; why = "this payment is above the limit"; } else why = "this payment is within the limit";
    } else if (row.mode === "excess") {
      base = Math.max(0, total - row.thr) - Math.max(0, prior - row.thr);
      why = base ? "only the amount above " + T.money(row.thr) + " is taxed" : "the year’s total hasn’t passed " + T.money(row.thr);
    } else if (row.mode === "cont") {
      if (total > row.thr && prior <= row.thr) {
        base = total - done;
        why = "the year’s total passed ₹1 lakh, so TDS is on all of it" + (done ? " (less the " + T.money(done) + " TDS was already deducted on)" : "");
      }
      else if (prior > row.thr) { base = amt; why = "the ₹1 lakh limit was already crossed"; }
      else if (amt > 30000) { base = amt; why = "this single payment is above ₹30,000"; }
      else why = "this payment is within ₹30,000 and the year’s total is within ₹1 lakh";
    } else {
      // Property (393(1)) and EPF (392(7), "₹ 50000 or more") apply at the limit itself; the others above it.
      var atLim = row.id === "property" || row.id === "epf";
      if (atLim ? total >= row.thr : total > row.thr) {
        base = prior > row.thr ? amt : total - done;
        why = prior > row.thr ? "the limit was already crossed" : "the year’s total is " + (atLim ? "at or above" : "above") + " the limit, so TDS is on all of it" + (done ? " (less the " + T.money(done) + " TDS was already deducted on)" : "");
      } else why = "the year’s total is within the limit of " + T.money(row.thr);
    }
    return { base: base, why: why };
  }

  // House rent by an individual or HUF: the same test and figures as the rent TDS calculator (TB.tdsp.rentInd), with the year's
  // rent spread evenly over the months given (12 if blank).
  function rentInd(row, amt, prior, v, noPan, f, out) {
    var total = amt + prior, months = Math.max(1, Math.min(12, Math.round(v.months || 12))), plan = [], i;
    for (i = 0; i < months; i++) plan.push(total / months);
    var h = TB.tdsp.rentInd(plan, noPan, 1), pc = T.pct(h.rate, 0), mo = T.money(Math.round(total / months));
    out.n.tds = h.tds; out.n.base = h.applies ? total : 0; out.n.useRate = h.rate; out.n.noPanRate = TB.tdsp.RENT.NOPAN;
    out.n.tdsLow = h.low; out.n.yearTds = h.yearTds; out.n.capq = h.capQ ? 1 : 0;
    var why = h.applies ? "the rent (" + mo + " a month over " + months + " month" + (months > 1 ? "s" : "") + ") is above ₹50,000 a month"
      : "the rent (" + mo + " a month over " + months + " month" + (months > 1 ? "s" : "") + ") is not above ₹50,000 a month";
    out.verdict = !h.tds ? "No TDS on this rent" : "TDS to deduct: <em>" + T.money(h.tds) + "</em>";
    out.sub = h.tds ? "At " + pc + (noPan ? " because there is no valid PAN" : "") + " on the year’s rent of " + T.money(total) + ", deducted once, from the last month’s rent." : "Because " + why + ".";
    out.work = [["Rent for the year", months + " month" + (months > 1 ? "s" : "") + (prior ? ", including " + T.money(prior) + " paid earlier" : ""), total],
      ["Is TDS due?", why, ""], ["Amount TDS is worked on", "", out.n.base], ["Rate", noPan ? "Higher rate, no valid PAN" : "Normal rate", pc], [h.capQ ? "20% of the rent" : "TDS", "", h.full]];
    if (h.capQ) out.work.push(["TDS, limited to the last month’s rent", "Section 397(2)(e)", h.tds]);
    out.notes = out.notes.concat(h.notes);
    if (!v.months) out.notes.push("This spreads the rent evenly over 12 months. Enter the months, or use the rent TDS calculator if the rent changed during the year: a month above ₹50,000 may need TDS even if the average is lower.");
    if (!noPan && h.tds) out.hint = "Without a valid PAN this would be 20%, or " + T.money(Math.round(total * TB.tdsp.RENT.NOPAN)) + ". See the <a href=\"../rent-tds-calculator/\">rent TDS calculator</a> for the month to deduct in and the deposit date.";
    out.table = { head: ["Detail", "What it says"], rows: f };
    out.text = row.name + ": TDS " + row.rt + ", " + row.tt + ". Section " + row.n25 + " (old " + row.old + ").";
    return out;
  }

  function facts(row, rate, np) {
    var c = D.cats[row.cat] || D.cats.S;
    return [
      ["Rate", row.rt],
      ["When it applies", row.tt],
      ["Section, Income-tax Act 2025", row.n25],
      ["Section in the 1961 Act", row.old],
      ["Rate without a valid PAN", np === null ? "Slab rates for salary; see your employer" : T.pct(np, 2).replace(/\.00%/, "%").replace(/(\.\d)0%/, "$1%")],
      ["The payer deposits", c.dep],
      ["The payer files", c.ret],
      ["You get", c.cert]
    ];
  }
  function npRate(row) {
    if (row.rate === null) return null;
    if (row.np !== null && row.np !== undefined) return row.np;
    return Math.max(row.rate, 0.2);
  }

  // Download CSV / Excel: the result's own figures, one row each.
  function addCsv(r) {
    if (!r || r.empty || r.csv) return r;
    var T = TB.T, out = [["Item", "Value"]], add = function (x) { if (x) out.push([T.strip(String(x[0])), typeof x[1] === "number" ? x[1] : T.strip(String(x[1] == null ? "" : x[1]))]); };
    (r.rows || []).forEach(add);
    if (!(r.rows || []).length && r.table && r.table.rows) { out = [r.table.head.map(function (h) { return T.strip(String(h)); })]; r.table.rows.forEach(function (row) { out.push(row.map(function (c) { return typeof c === "number" ? c : T.strip(String(c == null ? "" : c)); })); }); }
    if (out.length > 1) r.csv = out;
    return r;
  }
  var cfg = {
    calc: function (v) {
      var q = String(v.q || "").toLowerCase().trim();
      var row = v.pay ? find(v.pay) : null;
      if (!row) {
        if (!q) return { empty: true, emptySub: "Choose a payment, or type a word such as rent, interest or freelancer." };
        var words = q.split(/\s+/);
        var hits = D.rows.filter(function (r) {
          var hay = (r.name + " " + r.kw + " " + r.old + " " + r.n25).toLowerCase();
          return words.every(function (w) { return hay.indexOf(w) >= 0; });
        });
        if (!hits.length) return { empty: true, emptySub: "No payment matches “" + TB.esc(q) + "”. Try interest, rent, fees, property, crypto or a section like 194J." };
        return {
          verdict: hits.length + (hits.length === 1 ? " payment matches" : " payments match") + " <em>“" + TB.esc(q) + "”</em>",
          sub: "Choose one in the Payment list to see its details and work out the TDS.",
          table: { head: ["Payment", "Rate", "Applies when", "2025 Act / 1961"], rows: hits.slice(0, 15).map(function (r) {
            return [r.name, r.rt, r.tt, r.n25 + " / " + r.old];
          }) },
          n: { matches: hits.length }
        };
      }
      var amt = v.amt || 0, prior = v.prior || 0, noPan = v.pan === "n";
      var np = npRate(row);
      var out = { n: { rate: row.rate === null ? 0 : row.rate, thr: row.thr }, notes: [] };
      var f = facts(row, row.rate, np);
      if (row.note) out.notes.push(row.note);
      if (row.rate === null) {
        out.verdict = "<em>" + TB.esc(row.rt) + "</em>";
        out.sub = row.name + ". There is no single rate to calculate here.";
        out.table = { head: ["Detail", "What it says"], rows: f.filter(function (x) { return x[0] !== "Rate without a valid PAN"; }) };
        if (row.id === "salary") out.hint = "Use the <a href=\"../income-tax-slab-calculator/\">income tax slab calculator</a> for the tax on your salary.";
        return out;
      }
      if (row.id === "rent-ind" && amt) return rentInd(row, amt, prior, v, noPan, f, out);
      var rate = noPan ? np : row.rate;
      // Of the earlier payments, the amount TDS was already deducted on. Blank: for contractors an earlier total above ₹30,000 is
      // taken as one payment that had TDS then (as the ledger would deduct it); for other rows no TDS is due before the limit.
      var doneGiven = v._given && v._given.pbase, guess = !doneGiven && row.mode === "cont" && prior > 30000 && prior <= row.thr;
      var done = Math.min(prior, Math.max(0, doneGiven ? v.pbase || 0 : guess ? prior : 0));
      // settled-tds: business rent has a monthly limit (393(1) Table Sl. 2(ii)): the year's limit scaled to the months given, 12 if blank.
      var rentM = row.id === "rent-bld" || row.id === "rent-mach" ? Math.max(1, Math.min(12, Math.round(v.months || 12))) : 0;
      var wrow = rentM ? Object.assign({}, row, { thr: row.thr / 12 * rentM }) : row;
      var w = work(wrow, amt, prior, done);
      if (rentM && amt) {
        var mrent = T.money(Math.round((amt + prior) / rentM)) + " a month over " + rentM + " month" + (rentM > 1 ? "s" : "");
        if (w.base) { if (prior <= wrow.thr) w.why = "the rent (" + mrent + ") is above " + T.money(row.thr / 12) + " a month"; }
        else {
          w.why = "the rent (" + mrent + ") is not above " + T.money(row.thr / 12) + " a month";
          out.notes.push("This spreads the rent evenly over " + rentM + " month" + (rentM > 1 ? "s" : "") + ". Enter the months the rent covers: a single month above the limit needs TDS.");
        }
      }
      var tds = Math.round(w.base * rate * 100) / 100;
      tds = Math.round(tds);
      out.n.tds = tds; out.n.base = w.base; out.n.useRate = rate; out.n.noPanRate = np;
      var pc = T.pct(rate, 2).replace(/\.00%/, "%").replace(/(\.\d)0%/, "$1%");
      if (amt) {
        out.verdict = tds ? "TDS to deduct: <em>" + T.money(tds) + "</em>" : "No TDS on this payment";
        out.sub = tds ? "At " + pc + (noPan ? " because there is no valid PAN" : "") + " on " + T.money(w.base) + ". The payee gets " + T.money(amt - tds) + "."
                      : "Because " + w.why + ".";
        out.work = [["Payment now", "", amt]];
        if (prior) out.work.push(["Paid earlier this year", "", prior]);
        if (done) out.work.push(["TDS already deducted on", guess ? "Taken as one earlier payment above ₹30,000" : "As you entered", done]);
        var alt = guess ? work(wrow, amt, prior, 0).base : w.base;
        if (alt !== w.base) out.notes.push("This takes the " + T.money(prior) + " paid earlier as one payment above ₹30,000, so TDS was deducted on it then. If it was several payments of ₹30,000 or less, enter 0 in “TDS already deducted on”: TDS now would be " + T.money(Math.round(alt * rate)) + ".");
        out.work.push(["Is TDS due?", w.why, ""]);
        out.work.push(["Amount TDS is worked on", "", w.base]);
        out.work.push(["Rate", noPan ? "Higher rate, no valid PAN" : "Normal rate", pc]);
        out.work.push(["TDS", "", tds]);
        if (!noPan && row.rate && np !== row.rate) out.hint = "Without a valid PAN this would be " + T.pct(np, 2).replace(/\.00%/, "%").replace(/(\.\d)0%/, "$1%") + ", or " + T.money(Math.round(w.base * np)) + ".";
        if (row.id === "lic" && !tds) out.hint = "If the whole payout is above " + T.money(row.thr) + ", TDS is still due on this income part: " + T.money(Math.round((amt + prior) * rate)) + " at " + pc + ". The limit is tested on the payout, not on the income in it.";
      } else {
        out.verdict = row.name + ": <em>" + row.rt + "</em>";
        out.sub = "Enter an amount above to work out the TDS.";
      }
      out.table = { head: ["Detail", "What it says"], rows: f };
      out.text = row.name + ": TDS " + row.rt + ", " + row.tt + ". Section " + row.n25 + " (old " + row.old + ").";
      return out;
    }
  };
  var calc0 = cfg.calc;
  cfg.calc = function (v) { return addCsv(calc0(v)); };
  TB.tool(cfg);
})();
