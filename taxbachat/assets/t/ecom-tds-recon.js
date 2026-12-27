/* E-commerce seller TDS reconciler (tools/ecom_tds_recon.py). Income-tax Act, 2025, section 393(1) Table Sl. No. 8(v)
   (old 194-O): the operator deducts on the gross amount of sales; section 393(4) Table Sl. No. 11: none for an
   individual or HUF with PAN or Aadhaar whose gross sales through the operator in the year stay within the threshold;
   section 397(2)(b)(i)(C): the no-PAN rate. Rate, threshold and no-PAN rate come from the page data (the "ecom" row of
   tools/tds_tcs.py). Expected TDS is shown on gross sales and on sales less returns; TDS shown between the two (with a
   rupee of rounding each way) is a match. No figure is typed here. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc, SLUG = "ecommerce-seller-tds-reconciler";

  function calc(v) {
    var D = T.data() || {}, rows = [];
    T.list(v, "m").forEach(function (r, k) {
      var gs = +r.gs || 0, rt = +r.rt || 0, td = +r.td || 0;
      if (!gs && !td) return;
      rows.push({ mon: String(r.mon || "").trim() || "Month " + (k + 1), gs: gs, rt: Math.min(rt, gs), td: td });
    });
    if (!rows.length) return { empty: true, emptySub: "Enter each month's gross sales and the TDS shown to see the match." };
    if (!(D.rate > 0)) return { verdict: "Rates not loaded", sub: "Reload the page." };

    var ind = v.who !== "oth", pan = v.pan !== "n";
    var gross = 0, ret = 0, shown = 0;
    rows.forEach(function (r) { gross += r.gs; ret += r.rt; shown += r.td; });
    var exempt = ind && pan && gross <= D.thr, rate = pan ? D.rate : D.np;

    var eG = 0, eN = 0, short = 0, extra = 0, bad = 0;
    var trows = rows.map(function (r) {
      var g = exempt ? 0 : Math.round(r.gs * rate), nn = exempt ? 0 : Math.round((r.gs - r.rt) * rate);
      var lo = Math.min(g, nn) - 1, hi = Math.max(g, nn) + 1, st, diff = 0;
      eG += g; eN += nn;
      if (r.td < lo) { diff = r.td - Math.min(g, nn); short -= diff; st = "Short by " + M(-diff); bad++; }
      else if (r.td > hi) { diff = r.td - Math.max(g, nn); extra += diff; st = exempt ? "Deducted though not due" : "More by " + M(diff); bad++; }
      else st = "Matches";
      return { cls: st === "Matches" ? "" : "hi", cells: [esc(r.mon), r.gs, r.rt, g, nn, r.td, diff, st], csv: [r.mon, r.gs, r.rt, g, nn, r.td, diff, st] };
    });

    var o = { n: { gross: gross, returns: ret, shown: shown, expGross: eG, expNet: eN, short: short, extra: extra, months: rows.length, bad: bad, exempt: exempt ? 1 : 0 } };
    var rlab = (Math.round(rate * 10000) / 100) + "%";
    if (!bad) {
      o.verdict = exempt ? "No TDS was due, and none is shown" : "TDS shown <em>matches</em> for all " + rows.length + (rows.length === 1 ? " month" : " months");
      o.sub = exempt ? "Your gross sales of " + M(gross) + " stay within " + M(D.thr) + " with your PAN or Aadhaar given (section 393(4) Table Sl. No. 11)." :
        "Expected " + M(eN) + " to " + M(eG) + " at " + rlab + "; shown " + M(shown) + ".";
    } else {
      o.verdict = bad + (bad === 1 ? " month does" : " months do") + " not match" + (short ? ": <em>" + M(short) + "</em> short" : "") + (extra ? (short ? ", " : ": ") + M(extra) + " more than expected" : "");
      o.sub = exempt ? "No TDS was due: gross sales of " + M(gross) + " stay within " + M(D.thr) + " with your PAN or Aadhaar given." :
        "At " + rlab + " of " + (pan ? "gross sales" : "gross sales, the no-PAN rate (section 397(2), old 206AA)") + ".";
    }
    o.table = { head: ["Month", "Gross sales", "Returns", "Expected on gross", "Expected after returns", "TDS shown", "Difference", "Status"],
      rows: trows.map(function (r) { return { cls: r.cls, cells: r.cells }; }),
      foot: ["Total", gross, ret, eG, eN, shown, shown - eG, ""] };

    var h = "";
    if (ind && pan && !exempt) h += "<p>Your gross sales of " + M(gross) + " pass " + M(D.thr) + " for the year, so TDS is expected on all of it, including the months before you crossed. Operators may catch up the earlier months later in the year.</p>";
    if (!ind) h += "<p>A company, firm or LLP has no threshold: TDS from the first rupee.</p>";
    if (short) h += "<p>Short: ask the marketplace for its TDS certificate (Form 131) and whether it filed against your PAN. You can claim only what Form 26AS or the AIS shows.</p>";
    if (extra && !exempt) h += "<p>More than expected: check whether returns, cancelled orders or another month's sales are in the figure. Any TDS over your tax for the year comes back as a refund when you file.</p>";
    o.html = h;

    var nx = [];
    if (short) nx.push("Chase TDS that was cut but is missing with the <a href=\"" + TB.base + "missing-tds-chaser/\">missing TDS chaser</a>.");
    nx.push("Match the rest of your AIS on the <a href=\"" + TB.base + "ais-matcher/\">AIS matcher</a>.");
    o.next = "<div class=\"nx\"><p><b>Next steps</b></p><ul class=\"ec-n\">" + nx.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
    o.notes = ["Information, not advice. Section 393(1) Table Sl. No. 8(v), section 393(4) Table Sl. No. 11 and section 397(2) of the Income-tax Act, 2025.",
      "Whether returns and GST come off the gross is left to operator practice: the page accepts any figure between the two expected amounts.",
      "This is income-tax TDS only. GST TCS deducted by the marketplace is a separate GST matter."];
    o.share = "I matched my marketplace TDS against my AIS, month by month.";
    o.csv = [o.table.head].concat(trows.map(function (r) { return r.csv; })).concat([["Total", gross, ret, eG, eN, shown, shown - eG, ""]]);
    return o;
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
