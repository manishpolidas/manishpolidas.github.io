/* Crypto platform reporting preview (tools/crypto_report_preview.py). Income-tax Rules, 2026 as first notified, rule 243(1)(e): trades are
   totalled by coin for a calendar year in the groups a reporting platform uses, then set against the lines of a statement. Money amounts are
   net of the fee: a buy is the value before the fee, a sale or swap is the value less the fee. A private-wallet transfer counts in two groups,
   (viii) and (ix). Only users tax resident outside India are named (rule 241(16)(g)). The CSV reader is TB.cgi. No network calls; typed and
   file text is escaped. The tax comes from TB.tax.compute. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc, C = TB.cgi, SLUG = "crypto-platform-reporting-preview";
  var G = { buy: "Bought with money", sell: "Sold for money", swin: "Coins got in swaps", swout: "Coins given in swaps", "in": "Transfers in",
    out: "Transfers out", wal: "Sent to private wallets", pay: "Large payments for goods" }, ORD = Object.keys(G);
  var FIAT = /^(inr|₹|rupees?|usd|eur|gbp|aed|sgd)$/i, CBDC = /^(e₹|e-?rupee|digital rupee|cbdc)$/i;
  var up = function (s) { return String(s || "").trim().toUpperCase(); };

  function kindOf(s) {
    s = String(s || "").toLowerCase();
    if (/swap|convert|crypto.?to.?crypto/.test(s)) return /\bin\b|received/.test(s) ? "swin" : /\bout\b|given/.test(s) ? "swout" : "swap";
    if (/\b(buy|bought|purchase)/.test(s)) return "buy";
    if (/\b(sell|sold|sale)/.test(s)) return "sell";
    if (/deposit|receiv|transfer.?in\b|reward|staking|airdrop|mining|\bin\b/.test(s)) return "in";
    if (/withdraw|\bsend|\bsent|transfer.?out\b|\bout\b/.test(s)) return /wallet|private|self|cold/.test(s) ? "wal" : "out";
    if (/payment|\bpaid|\bspen[dt]/.test(s)) return "pays";
    return "";
  }
  // "BTC/INR" is a trade for money; "BTC/USDT" is a swap with the second coin.
  function pair(s) {
    s = up(s);
    var m = /^([A-Z0-9]+)[\/_-]([A-Z0-9]+)$/.exec(s) || /^([A-Z0-9]{2,})(INR|USDT|USDC)$/.exec(s);
    return m ? { a: m[1], b: FIAT.test(m[2]) ? "" : m[2] } : { a: s, b: "" };
  }

  function fromCsv(text) {
    var o = { list: [], bad: [], money: 0, err: "" }, rows = C.csv(text).rows.map(function (r, i) { return { r: r, no: i + 1 }; })
      .filter(function (x) { return x.r.join("").trim(); });
    if (!rows.length) return o;
    var h = rows[0].r.map(function (x) { return String(x).toLowerCase(); }), used = {};
    var find = function (re, no) { for (var i = 0; i < h.length; i++) if (!used[i] && re.test(h[i]) && !(no && no.test(h[i]))) { used[i] = 1; return i; } return -1; };
    var m = {};
    m.o = find(/(other|to|received|second|for).*(coin|asset|currency)/); m.x = find(/cost/); m.f = find(/fee|charge|commission/);
    m.d = find(/date|time/); m.u = find(/unit|quantity|qty|volume/); m.k = find(/type|side|kind|action/);
    m.v = find(/value|total|inr|rupee|₹/); if (m.v < 0) m.v = find(/amount/);
    m.c = find(/coin|asset|symbol|pair|market|currency|token/);
    if (m.v < 0 || m.c < 0 || m.k < 0) { o.err = "Add a heading line with at least Type, Coin and Value to your CSV."; return o; }
    if (/usd|\$/.test(h[m.v]) && !/inr|₹/.test(h[m.v])) { o.err = "Choose a file with values in rupees: this value column looks like dollars."; return o; }
    var at = function (r, k) { return m[k] < 0 ? "" : r[m[k]]; };
    rows.slice(1).forEach(function (x) {
      var r = x.r, k = kindOf(at(r, "k")), p = pair(at(r, "c")), oc = up(at(r, "o")), val = C.num(at(r, "v")), un = C.num(at(r, "u")), fee = C.num(at(r, "f")), cost = C.num(at(r, "x"));
      if (FIAT.test(p.a)) { o.money++; return; }
      if (!k || !p.a || !(val > 0)) { o.bad.push(x.no); return; }
      var t = { d: C.date(at(r, "d")), k: k, c: p.a, val: val, u: Math.abs(un || 0), fee: Math.max(0, fee || 0), o: FIAT.test(oc) ? "" : oc, cost: cost > 0 ? cost : null, had: !!String(at(r, "d") || "").trim() };
      if (t.had && t.d == null) { o.bad.push(x.no); return; }
      if (p.b && k === "sell") { t.k = "swap"; t.o = p.b; }
      if (p.b && k === "buy") { t.k = "swap"; t.c = p.b; t.o = p.a; t.ou = t.u; t.u = 0; }
      o.list.push(t);
    });
    return o;
  }

  function calc(v) {
    var D = T.data() || {}, ty = +String(D.year).slice(0, 4), cy = +v.cy || ty, csv = fromCsv(String(v.csv || "")), no = function (s) { return { empty: true, emptySub: s, n: { state: "" } }; };
    var KIND = { buy: 1, sell: 1, swap: 1, "in": 1, out: 1, wal: 1, pay: 1, pays: 1 };
    var tr = csv.list.slice();
    T.list(v, "t").forEach(function (r) {
      if (!(+r.tv > 0)) return;
      tr.push({ d: C.date(r.td), k: KIND[r.tk] ? r.tk : "buy", c: up(r.tc) || "NO NAME", val: +r.tv, u: Math.max(0, +r.tu || 0), fee: Math.max(0, +r.tf || 0), o: up(r.to), cost: +r.tx > 0 ? +r.tx : null });
    });
    if (csv.err) return no(csv.err);
    if (!tr.length) return no(csv.bad.length ? "Add trades we can read: each line needs a type, a coin and a value in rupees." : "Add your trades, or paste a trade CSV, to see what is reported.");
    if (!v.rs) return no("Choose where you are tax resident.");

    // The calendar year, by coin and group.
    var from = C.date(cy + "-01-01"), mid = C.date(cy + "-04-01"), to = C.date(cy + "-12-31"), tFrom = C.date(ty + "-04-01"), tTo = C.date((ty + 1) + "-03-31");
    var by = {}, out = 0, undated = 0, used = 0, seen = {}, dup = 0, noOther = 0, cbdc = 0, before = 0, after = 0, stable = 0;
    var gain = 0, loss = 0, noCost = 0, sold = 0;
    function put(c, g, amt, u, fee) {
      var k = c + "|" + g, b = by[k] || (by[k] = { c: c, g: g, amt: 0, u: 0, n: 0, fee: 0, nou: 0 });
      b.amt += amt; b.u += u || 0; b.n++; b.fee += fee || 0; if (!u) b.nou = 1;
    }
    tr.forEach(function (t) {
      if (CBDC.test(t.c)) { cbdc++; return; }
      var disp = t.k === "sell" || t.k === "swap" || t.k === "swout" || t.k === "pay" || t.k === "pays";
      if (disp && t.d != null && t.d >= tFrom && t.d <= tTo) {   // the tax year's own sales, on the full value: a selling fee is not deducted
        sold += t.val;
        if (t.cost == null) noCost++; else if (t.val > t.cost) gain += t.val - t.cost; else loss += t.cost - t.val;
      }
      if (t.d == null) undated++;
      else if (t.d < from || t.d > to) { out++; return; }
      used++;
      var sig = [t.d, t.k, t.c, t.val, t.u, t.o].join("|"); if (t.d != null && seen[sig]) dup++; seen[sig] = 1;
      if (/^(USDT|USDC|DAI|BUSD|TUSD)$/.test(t.c) || /^(USDT|USDC|DAI|BUSD|TUSD)$/.test(t.o || "")) stable = 1;
      if (disp && t.d != null) { if (t.d < mid) before += t.val; else after += t.val; }
      var net = Math.max(0, t.val - t.fee);
      if (t.k === "buy") put(t.c, "buy", t.val, t.u, t.fee);
      else if (t.k === "sell") put(t.c, "sell", net, t.u, t.fee);
      else if (t.k === "swap") { put(t.c, "swout", net, t.u, t.fee); if (t.o) put(t.o, "swin", net, t.ou, t.fee); else noOther++; }
      else if (t.k === "swin" || t.k === "swout") put(t.c, t.k, net, t.u, t.fee);
      else if (t.k === "wal") { put(t.c, "out", t.val, t.u, t.fee); put(t.c, "wal", t.val, t.u, t.fee); }
      else put(t.c, t.k === "pays" ? "out" : t.k, t.val, t.u, t.fee);
    });
    if (!used) return no("Add trades dated in " + cy + ", or choose another calendar year.");

    // A statement's lines, added up the same way.
    var st = {}, stN = 0;
    T.list(v, "m").forEach(function (r) {
      if (!(+r.mv > 0)) return;
      var k = up(r.mc) + "|" + (G[r.mk] ? r.mk : "buy"), s = st[k] || (st[k] = { c: up(r.mc) || "NO NAME", g: G[r.mk] ? r.mk : "buy", amt: 0, n: 0 });
      s.amt += +r.mv; s.n += Math.max(0, +r.mn || 0); stN++;
    });
    var keys = Object.keys(by).concat(Object.keys(st).filter(function (k) { return !by[k]; }));
    var g0 = function (k) { return by[k] || st[k]; };
    keys.sort(function (a, b) { var x = g0(a), y = g0(b); return x.c < y.c ? -1 : x.c > y.c ? 1 : ORD.indexOf(x.g) - ORD.indexOf(y.g); });
    var diffs = 0, only = { mine: 0, theirs: 0, amt: 0, count: 0 };
    var rows = keys.map(function (k) {
      var b = by[k], s = st[k], x = g0(k), res = "", ok = true;
      if (stN) {
        if (!s) { res = "Not on the statement"; ok = false; only.mine++; }
        else if (!b) { res = "Not in your record"; ok = false; only.theirs++; }
        else {
          var d = s.amt - b.amt, tol = b.n;   // each trade may be rounded to a rupee
          if (Math.abs(d) <= tol) res = "Matches"; else if (Math.abs(d) <= b.fee + tol) res = "Differs by no more than the fees";
          else { res = "Statement is " + M(Math.abs(d)) + (d > 0 ? " higher" : " lower"); ok = false; only.amt++; }
          if (s.n && s.n !== b.n) { res += "; " + s.n + " trades there, " + b.n + " here"; ok = false; only.count++; }
        }
        if (!ok) diffs++;
      }
      return { ok: ok, c: [x.c, G[x.g], b ? b.n : 0, b && !b.nou ? String(+b.u.toFixed(8)) : "", b ? Math.round(b.amt) : 0].concat(stN ? [s ? Math.round(s.amt) : 0, res] : []) };
    });

    // Who reports it.
    var abroad = v.rs !== "in", pl = v.pl || "in", state = pl === "no" ? "none" : abroad ? (pl === "in" ? "yes" : "maybe") : pl === "in" ? "no" : "abroad", verdict, sub;
    var full = " You report every sale and swap in your return either way.", due = "31 May " + (cy + 1);
    if (state === "yes") { verdict = "The platform should report <em>all " + used + (used === 1 ? " trade" : " trades") + "</em>, as totals"; sub = "You are tax resident outside India, so Form 167 should name you. It is due by " + due + "."; if (used === 1) verdict = "The platform should report <em>this trade</em>"; }
    else if (state === "maybe") { verdict = "This platform <em>may report</em> your trades"; sub = "It files in India if it has a tie here, such as an office. Otherwise it may report to its own country or yours."; }
    else if (state === "no") { verdict = "Form 167 <em>should not name you</em>, but your trades can still be seen"; sub = "That form covers users tax resident outside India. TDS statements show sales and swaps, and feed your AIS."; }
    else if (state === "abroad") { verdict = "A foreign platform <em>may report you</em> to its own country"; sub = "Countries with similar rules can share this with India. We have not confirmed which ones do."; }
    else { verdict = "<em>No platform</em> reports these trades"; sub = "Your own record is the main proof. The buyer may still have to deduct TDS and report it."; }
    if (v.rs !== "ab") sub += full; else sub += " Report in India what is taxable in India.";

    var fig = [["Trades in January to December " + cy, String(used)]];
    if (before || after) {
      fig.push(["Sales, swaps and payments in January to March " + cy + ", for tax year " + (cy - 1) + "-" + String(cy).slice(2), before]);
      fig.push(["The same in April to December " + cy + ", for tax year " + cy + "-" + String(cy + 1).slice(2), after]);
    }
    if (stN) fig.push(["Lines that do not match", String(diffs)]);
    var tax = null;
    if (gain || loss) {
      tax = TB.tax.compute({ regime: "new", year: TB.tax.YEAR, other: 0, std: 0, vda: gain }).total;
      fig.push(["Gains where you gave the cost, tax year " + D.year, Math.round(gain)], ["Tax on them, before any TDS credit", Math.round(tax)]);
    }

    var h = "", why = [];
    if (diffs) {
      if (only.mine) why.push("<b>Not on the statement.</b> Keep it in your record and report it. The platform may have used another group, or the trade was on another platform.");
      if (only.theirs) why.push("<b>Not in your record.</b> Look for a missing export, an old account or another name for the coin. If the trade is yours, add it.");
      if (only.amt) why.push("<b>Amounts differ.</b> Check the fee, the exchange rate and trades near midnight on 31 December.");
      if (only.count) why.push("<b>Number of trades differs.</b> One order filled in parts can count as many trades.");
      why.push("<b>Check the group.</b> If the platform does not know what was paid or got for a coin, it reports a transfer, not a buy, sale or swap.");
      h += "<h3>Mismatch checklist</h3><ul class=\"xr-n\"><li>" + why.join("</li><li>") + "</li></ul>";
    }
    var fix = [];
    if (csv.bad.length) fix.push("We could not read CSV line" + (csv.bad.length === 1 ? " " : "s ") + csv.bad.slice(0, 15).join(", ") + (csv.bad.length > 15 ? " and " + (csv.bad.length - 15) + " more" : "") + ". Each needs a type, a coin, a value in rupees and a readable date.");
    if (dup) fix.push(dup + (dup === 1 ? " trade looks" : " trades look") + " entered twice. Check whether both are real.");
    if (noOther) fix.push(noOther + (noOther === 1 ? " swap has" : " swaps have") + " no coin received. A swap is reported on both sides.");
    if (undated) fix.push(undated + (undated === 1 ? " trade has" : " trades have") + " no date, so we counted " + (undated === 1 ? "it" : "them") + " in " + cy + " but in neither tax year.");
    if (noCost && (gain || loss)) fix.push(noCost + (noCost === 1 ? " sale or swap has" : " sales or swaps have") + " no cost, so the gain shown is not complete.");
    if (out) fix.push(out + (out === 1 ? " trade is" : " trades are") + " outside January to December " + cy + ", so not in the table. " + (out === 1 ? "It still belongs" : "They still belong") + " in the return for the right tax year.");
    if (csv.money || cbdc) fix.push((csv.money + cbdc) + " lines of ordinary money or digital rupee are left out.");
    if (fix.length) h += "<h3>Tidy your record</h3><ul class=\"xr-n\"><li>" + fix.join("</li><li>") + "</li></ul>";

    var notes = ["Amounts are after the fee for sales and swaps, and before it for buys. That is our reading of “net of transaction fees”, so a difference within the fees is not flagged."];
    if (Object.keys(by).some(function (k) { return by[k].g === "wal"; })) notes.push("A move to a private wallet shows twice: as a transfer out, and in its own group. It is one transfer, not two, and moving coins to your own wallet is not a sale.");
    if (stable) notes.push("A stablecoin may be treated as money instead of a coin if it meets the rules for regulated electronic money. We treat it as a coin.");
    if (loss) notes.push(M(loss) + " of loss is not set off. Crypto losses do not reduce other crypto gains.");
    if (tax != null) notes.push("The tax counts only these gains, with no other income. More income can add surcharge.");

    var a = function (s, t) { return "<a href=\"" + TB.base + s + "/\">" + t + "</a>"; }, nx = ["Download this record and keep it with each platform’s full export."];
    if (diffs) nx.push("Write to the platform about lines that are wrong there. Correct your own record where it is wrong.");
    if (abroad) nx.push("Check that the residence form you gave the platform names every country where you are tax resident.");
    nx.push("Work out the tax on every sale: " + a("crypto-tax-calculator", "crypto tax calculator") + ".");
    if (v.rs !== "ab" && pl !== "no") nx.push("Match the TDS too: " + a("crypto-tds-credit-reconciler", "crypto TDS credit reconciler") + ".");
    if (pl === "fo" && v.rs !== "ab") nx.push("Check whether your return needs the foreign assets schedule for this account.");
    var head = ["Coin", "Group", "Trades", "Units", "Your record"].concat(stN ? ["Statement", "Result"] : []);
    return {
      verdict: verdict, sub: sub, rows: fig,
      table: { cls: "xr-t", head: head, rows: rows.map(function (r) { return { cls: r.ok ? "" : "hi", cells: [esc(r.c[0]), r.c[1], String(r.c[2])].concat(r.c.slice(3)) }; }) },
      html: h, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul class=\"xr-n\"><li>" + nx.join("</li><li>") + "</li></ul></div>",
      share: "I checked my crypto record against what a platform reports.",
      csv: [head].concat(rows.map(function (r) { return r.c; })),
      n: { state: state, used: used, diffs: diffs, mine: only.mine, theirs: only.theirs, before: before, after: after, gain: Math.round(gain), tax: tax == null ? 0 : Math.round(tax), sold: sold,
        out: out, dup: dup, unread: csv.bad.length, lines: rows.length, sig: rows.map(function (r) { return r.c[0] + ":" + r.c[1] + ":" + r.c[2] + ":" + r.c[4]; }).join("; ") }
    };
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });

  var f = document.getElementById("tf"), inp = f && f.querySelector(".xr-in"), area = document.getElementById("csv"), st = f && f.querySelector(".xr-st");
  function set(text, msg) { area.value = text; st.textContent = msg; area.dispatchEvent(new Event("input", { bubbles: true })); }
  if (inp && area && st) {
    inp.addEventListener("change", function () {
      var file = inp.files && inp.files[0]; if (!file) return;
      var rd = new FileReader();
      rd.onload = function () { inp.value = ""; set(String(rd.result || ""), "Read " + file.name + " in this browser. Nothing was uploaded."); };
      rd.onerror = function () { st.textContent = "We couldn’t read that file. Save it as CSV and try again."; };
      rd.readAsText(file);
    });
    f.querySelector(".xr-clear").addEventListener("click", function () { set("", "Cleared."); });
  }
})();
