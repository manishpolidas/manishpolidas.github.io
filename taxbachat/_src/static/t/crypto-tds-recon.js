/* Crypto TDS credit reconciler (tools/crypto_tds_recon.py). Income-tax Act, 2025, section 393(1) Table Sl. No. 8(vi)
   (old 194S): 1% of the consideration for a virtual digital asset; section 393(4) Table Sl. No. 12: none while one
   payer's total for the tax year stays within the limit; Note 6: in a swap or a payment in kind the payer must see that
   the tax is paid before release. Rate and limits come from the page data. Trades are grouped by payer and set against
   the TDS entries of the same name. TDS between "on trades from the one that crossed the limit" and "on all trades" is
   a match. The CSV reader is TB.cgi (cgi-core.js). No network calls; typed names are escaped. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc, C = TB.cgi, SLUG = "crypto-tds-credit-reconciler";
  var KIND = { ex: "Sold for rupees", sw: "Swapped", p2p: "Sold to an individual", p2ps: "Swapped with an individual" };
  var QN = ["April to June", "July to September", "October to December", "January to March"];
  function key(s) { return String(s || "").toLowerCase().replace(/[^a-z0-9\u0900-\u0dff]/g, ""); }
  function kindOf(s) {
    s = String(s || "").toLowerCase();
    if (/\b(buy|bought|purchase|deposit|withdraw)/.test(s)) return "";
    var sw = /swap|convert|crypto.?to.?crypto|kind|exchanged/.test(s), p = /p2p|individual|person/.test(s);
    return p ? (sw ? "p2ps" : "p2p") : sw ? "sw" : "ex";
  }

  // Trades from the pasted or opened CSV. Named columns if there is a header row, else date, payer, type, value.
  function fromCsv(text) {
    var rows = C.csv(text).rows.filter(function (r) { return r.join("").trim(); }), m = { d: 0, p: 1, k: 2, v: 3 }, o = { list: [], bad: 0, buys: 0 };
    if (!rows.length) return o;
    var h = rows[0].map(function (x) { return String(x).toLowerCase(); });
    var find = function (re) { for (var i = 0; i < h.length; i++) if (re.test(h[i])) return i; return -1; };
    var vi = find(/value|consideration/); if (vi < 0) vi = find(/amount|total|inr/);
    if (vi >= 0) {
      m = { d: find(/date|time/), p: find(/exchange|platform|payer|buyer|deductor|name/), k: find(/type|side|kind|leg/), v: vi };
      rows = rows.slice(1);
    }
    rows.forEach(function (r) {
      var val = C.num(r[m.v]), k = m.k < 0 ? "ex" : kindOf(r[m.k]);
      if (!k) { o.buys++; return; }
      if (!(val > 0)) { o.bad++; return; }
      o.list.push({ d: m.d < 0 ? null : C.date(r[m.d]), who: m.p < 0 ? "" : String(r[m.p] || "").trim(), k: k, val: val });
    });
    return o;
  }

  function calc(v) {
    var D = T.data() || {}, y = +String(D.year).slice(0, 4), from = C.date(y + "-04-01"), to = C.date((y + 1) + "-03-31");
    var csv = fromCsv(String(v.csv || "")), trades = csv.list.slice(), tds = [], out = 0;
    T.list(v, "s").forEach(function (r) {
      if (+r.sv > 0) trades.push({ d: C.date(r.sd), who: String(r.sn || "").trim(), k: KIND[r.sk] ? r.sk : "ex", val: +r.sv });
    });
    T.list(v, "c").forEach(function (r) {
      if (+r.cv > 0) tds.push({ d: C.date(r.cd), who: String(r.cn || "").trim(), val: +r.cv });
    });
    var inYear = function (x) { if (x.d != null && (x.d < from || x.d > to)) { out++; return false; } return true; };
    trades = trades.filter(inYear); tds = tds.filter(inYear);
    if (!trades.length) return { empty: true, emptySub: out ? "Add trades dated in the tax year " + D.year + ": the ones entered fall outside it." : "Add your crypto sales and swaps, or paste a trade CSV, to see the TDS expected." };

    var by = {}, ord = [];
    function grp(w) { var k = key(w); if (!by[k]) { by[k] = { name: w || "No name given", tr: [], td: [], tot: 0, cr: 0 }; ord.push(k); } return by[k]; }
    trades.forEach(function (t) { var g = grp(t.who); g.tr.push(t); g.tot += t.val; });
    tds.forEach(function (t) { var g = grp(t.who); g.td.push(t); g.cr += t.val; });

    var n = { sales: 0, expected: 0, credited: 0, short: 0, extra: 0, bad: 0, under: 0, swaps: 0, unmatched: 0, out: out, unread: csv.bad, buys: csv.buys, trades: trades.length };
    var gaps = [], p2ps = false, catchUp = false;
    var rows = ord.map(function (k) {
      var g = by[k], st, diff = 0, ok = true, exp = 0, thr = 0;
      n.sales += g.tot; n.credited += g.cr;
      if (!g.tr.length) { st = "No sale entered for this name"; n.unmatched++; ok = false; diff = g.cr; }
      else {
        // The higher limit only where every trade was with an individual or HUF of the kind the Act describes.
        thr = g.tr.every(function (t) { return t.k === "p2p" || t.k === "p2ps"; }) ? D.thrInd : D.thr;
        g.tr.forEach(function (t) { if (t.k === "sw" || t.k === "p2ps") n.swaps++; if (t.k === "p2ps") p2ps = true; });
        if (g.tot <= thr) {
          if (g.cr) { st = "Deducted within the limit: still yours to claim"; n.under += g.cr; diff = g.cr; } else st = "Within the limit: none due";
        } else {
          exp = g.tot * D.rate;
          var s = g.tr.map(function (t, i) { return { t: t, i: i }; });
          if (g.tr.every(function (t) { return t.d != null; })) s.sort(function (a, b) { return a.t.d - b.t.d || a.i - b.i; });
          var cum = 0, late = 0;
          s.forEach(function (x) { cum += x.t.val; if (cum > thr) late += x.t.val; });
          var tol = g.tr.length, lo = late * D.rate - tol;   // each deduction may be rounded to a rupee
          exp = Math.round(exp); diff = g.cr - exp;
          if (g.cr < lo) {
            st = g.cr ? "Short by " + M(-diff) : "Nothing credited: " + M(-diff) + " missing"; n.short -= diff; ok = false;
            if (g.td.length && g.td.concat(g.tr).every(function (t) { return t.d != null; })) {
              var q = function (d) { return Math.floor(((+C.iso(d).slice(5, 7)) + 8) % 12 / 3); }, has = {}, miss = {};
              g.td.forEach(function (t) { has[q(t.d)] = 1; });
              g.tr.forEach(function (t) { if (!has[q(t.d)]) miss[q(t.d)] = 1; });
              var ms = Object.keys(miss).map(function (i) { return QN[i]; });
              if (ms.length) gaps.push("<b>" + esc(g.name) + "</b>: you sold in " + ms.join(" and ") + " but no TDS entry is dated then.");
            }
          } else if (diff > tol) { st = "More by " + M(diff); n.extra += diff; ok = false; }
          else { st = "Matches"; if (diff < -tol) catchUp = true; }
          n.expected += exp;
        }
      }
      if (!ok) n.bad++;
      return { ok: ok, c: [g.name, String(g.tr.length), Math.round(g.tot), thr ? M(thr) : "", exp, g.cr, Math.round(diff), st] };
    });

    var o = { n: n }, rl = Math.round(D.rate * 1e4) / 100 + "%";
    var bits = [];
    if (n.short) bits.push("<em>" + M(n.short) + "</em> of TDS credit is missing");
    if (n.extra) bits.push(M(n.extra) + " more than expected");
    if (n.unmatched) bits.push(n.unmatched + (n.unmatched === 1 ? " TDS name has" : " TDS names have") + " no matching sale");
    o.verdict = bits.length ? bits.join("; ") : n.expected ? "Your TDS credit <em>matches</em>" : n.under ? "No TDS was due, but <em>" + M(n.under) + "</em> is yours to claim" : "No TDS was due on these trades";
    o.sub = "Expected " + M(n.expected) + " at " + rl + " on sales of " + M(n.sales) + "; credited " + M(n.credited) + ".";
    var head = ["Who paid you", "Trades", "Value", "Yearly limit", "TDS expected", "TDS credited", "Difference", "Status"];
    o.table = { head: head, rows: rows.map(function (r) { return { cls: r.ok ? "" : "hi", cells: [esc(r.c[0])].concat(r.c.slice(1)) }; }),
      foot: ["Total", String(n.trades), Math.round(n.sales), "", n.expected, n.credited, "", ""] };

    var h = "";
    if (gaps.length) h += "<ul class=\"cr-n\"><li>" + gaps.join("</li><li>") + "</li></ul>";
    if (n.short) h += "<p><b>Missing credit.</b> The exchange’s report may show TDS that has not reached your PAN: a wrong PAN, or a statement not filed yet. You normally get credit for what the tax statement shows, so chase it before you file.</p>";
    if (n.unmatched) h += "<p><b>A name with no sale.</b> The statement shows the deductor’s legal name, which may differ from the app’s name. Use the same name on both sides, or add the sale you left out.</p>";
    if (n.extra) h += "<p><b>More than expected.</b> Look for trades left out. Without a PAN on file the rate is " + Math.round(D.np * 100) + "% (section 397(2)). Extra TDS on your PAN is still your credit.</p>";
    if (catchUp) h += "<p><b>Small difference accepted.</b> One payer’s TDS fits deduction only from the trade that crossed the yearly limit, so it is shown as a match.</p>";
    if (n.swaps) h += "<p><b>" + n.swaps + (n.swaps === 1 ? " swap" : " swaps") + ".</b> No cash changes hands, so the one giving the consideration must see that the tax is paid before releasing it. In a swap you pay in crypto too, so that duty can fall on you for the coin you received." +
      (p2ps ? " For a swap made directly with a person, check that both sides paid it." : " Check in the exchange’s report how it dealt with both sides.") + "</p>";
    if (csv.bad || csv.buys || out) h += "<p>Left out: " + [csv.bad ? csv.bad + " CSV lines with no amount we could read" : "", csv.buys ? csv.buys + " purchases or transfers" : "", out ? out + " entries dated outside " + D.year : ""].filter(Boolean).join(", ") + ".</p>";
    o.html = h;

    var a = function (s, t) { return "<a href=\"" + TB.base + s + "/\">" + t + "</a>"; }, nx = [];
    if (n.short) nx.push("Write to the exchange or buyer with the " + a("missing-tds-chaser", "missing TDS chaser") + ".");
    nx.push("Work out the tax on the gains, with this TDS as a credit: " + a("crypto-tax-calculator", "crypto tax calculator") + ".");
    nx.push("Match the rest of your statement on the " + a("ais-matcher", "AIS matcher") + ".");
    o.next = "<div class=\"nx\"><p><b>Next steps</b></p><ul class=\"cr-n\">" + nx.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
    o.notes = ["Information, not advice. The value is what you were paid, not your gain. Whether an exchange takes its fee or GST off first is not settled here."];
    o.share = "I matched the 1% TDS on my crypto trades against my tax statement.";
    o.csv = [head].concat(rows.map(function (r) { return r.c; }));
    return o;
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });

  var f = document.getElementById("tf"), inp = f && f.querySelector(".cr-in"), area = document.getElementById("csv"), st = f && f.querySelector(".cr-st");
  function set(text, msg) { area.value = text; st.textContent = msg; area.dispatchEvent(new Event("input", { bubbles: true })); }
  if (inp && area && st) {
    inp.addEventListener("change", function () {
      var file = inp.files && inp.files[0]; if (!file) return;
      var rd = new FileReader();
      rd.onload = function () { inp.value = ""; set(String(rd.result || ""), "Read " + file.name + " in this browser. Nothing was uploaded."); };
      rd.onerror = function () { st.textContent = "We couldn’t read that file. Save it as CSV and try again."; };
      rd.readAsText(file);
    });
    f.querySelector(".cr-clear").addEventListener("click", function () { set("", "Cleared."); });
  }
})();
