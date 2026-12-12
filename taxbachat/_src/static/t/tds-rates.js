/* TDS rate finder: search a payment, see its 2026-27 rate, threshold, section, no-PAN rate, deadlines; and work out the TDS. */
(function () {
  var T = TB.T;
  var D = T.data() || { rows: [], cats: {} };

  function find(id) { for (var i = 0; i < D.rows.length; i++) if (D.rows[i].id === id) return D.rows[i]; return null; }

  // The TDS to deduct now, and the amount it is worked on.
  function work(row, amt, prior) {
    var total = amt + prior, base = 0, why = "";
    if (row.mode === "none") { base = amt; why = "no limit: from the first rupee"; }
    else if (row.mode === "single") {
      if (amt > row.thr) { base = amt; why = "this payment is above the limit"; } else why = "this payment is within the limit";
    } else if (row.mode === "excess") {
      base = Math.max(0, total - row.thr) - Math.max(0, prior - row.thr);
      why = base ? "only the amount above " + T.money(row.thr) + " is taxed" : "the year’s total hasn’t passed " + T.money(row.thr);
    } else if (row.mode === "cont") {
      if (total > row.thr && prior <= row.thr) { base = total; why = "the year’s total passed ₹1 lakh, so TDS is on all of it"; }
      else if (prior > row.thr) { base = amt; why = "the ₹1 lakh limit was already crossed"; }
      else if (amt > 30000) { base = amt; why = "this single payment is above ₹30,000"; }
      else why = "this payment is within ₹30,000 and the year’s total is within ₹1 lakh";
    } else {
      if (row.id === "property" ? total >= row.thr : total > row.thr) {
        base = prior > row.thr ? amt : total; why = prior > row.thr ? "the limit was already crossed" : "the year’s total is above the limit, so TDS is on all of it";
      } else why = "the year’s total is within the limit of " + T.money(row.thr);
    }
    return { base: base, why: why };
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
      var rate = noPan ? np : row.rate;
      var w = work(row, amt, prior);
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
        out.work.push(["Is TDS due?", w.why, ""]);
        out.work.push(["Amount TDS is worked on", "", w.base]);
        out.work.push(["Rate", noPan ? "Higher rate, no valid PAN" : "Normal rate", pc]);
        out.work.push(["TDS", "", tds]);
        if (!noPan && row.rate && np !== row.rate) out.hint = "Without a valid PAN this would be " + T.pct(np, 2).replace(/\.00%/, "%").replace(/(\.\d)0%/, "$1%") + ", or " + T.money(Math.round(w.base * np)) + ".";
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
