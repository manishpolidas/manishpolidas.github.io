/* Future sale proof file. Cost record (section 72(1)(b): cost of acquisition; buying costs added as the usual reading),
   long-term date (section 2(101), months from tools/inherited_asset_cost.py), stamp duty value check (92(2)(m)(ii)(B):
   excess over the price taxed if more than the higher of the floor and the percentage in D.gap; 92(4)(a): agreement-date
   value if part was paid by bank on or before that date), cash limits (D.cash from tools/cash_rules.py), and a
   missing-proof list. JSON download and load, nothing sent. Needs cii.js and prop-lib.js. See tools/sale_proof_file.py. */
(function () {
  var T = TB.T, P = TB.prop, M = T.money, D = T.data() || { assets: [], docs: [] };
  var A = {};
  D.assets.forEach(function (x) { A[x.id] = x; });
  var pos = function (x) { return Math.max(0, +x || 0); };
  var ul = function (a) { return '<ul class="spf-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
  function nextDay(iso) {
    var t = new Date(Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7) - 1, +iso.slice(8, 10) + 1));
    return t.toISOString().slice(0, 10);
  }
  var MODE = { bank: "bank transfer or cheque", loan: "loan paid by the bank", card: "card or UPI", cash: "cash" };

  function calc(v) {
    var a = A[v.asset] ? v.asset : "land", land = a === "land", price = pos(v.price);
    if (!price) return { empty: true, emptySub: "Enter the price you paid." };
    var stamp = land || a === "unl" ? pos(v.stamp) : 0, brok = pos(v.brok), legal = pos(v.legal), gst = pos(v.gst);
    var cost = price + stamp + brok + legal + gst, n = { cost: cost, paid: 0, unpaid: 0, missing: 0, cash: 0, sdvtax: 0, sdvagr: 0, lt: A[a].lt };
    var o = { n: n, notes: [] }, miss = [], h = "", what = String(v.what || "").trim().slice(0, 80);

    // Payments
    var pays = T.list(v, "py").filter(function (p) { return pos(p.pamt); }), cashSum = 0, early = false;
    var agd = land && P.valid(v.agdate) ? v.agdate : "";
    pays.forEach(function (p, i) {
      var amt = pos(p.pamt), mode = MODE[p.pmode] ? p.pmode : "bank";
      n.paid += amt;
      if (mode === "cash") { cashSum += amt; if (land && amt >= D.cash.take) n.cash = 1; }
      else if (agd && P.valid(p.pdt) && p.pdt <= agd) early = true;
      if (!p.pprf) miss.push("Proof of payment " + (i + 1) + ": " + M(amt) + " by " + MODE[mode] + (P.valid(p.pdt) ? " on " + P.day(p.pdt) : "") + " (bank statement or receipt)");
      if (!P.valid(p.pdt)) miss.push("The date of payment " + (i + 1) + " (" + M(amt) + ")");
    });
    if (!land && cashSum >= D.cash.recv) n.cash = 1;
    n.unpaid = Math.max(0, price + gst - n.paid);
    if (n.unpaid) miss.push(M(n.unpaid) + " of the price" + (gst ? " and GST" : "") + " has no payment entered: add how it was paid");

    // Papers
    D.docs.forEach(function (d) { if (d.a.indexOf(a) >= 0 && !v["dc_" + d.k]) miss.push(d.label); });
    if (!P.valid(v.bdate)) miss.push("The date you bought it (it starts the holding period)");
    n.missing = miss.length;

    // Cost record
    var rows = [["Price paid", price]];
    if (stamp) rows.push(["Stamp duty and registration", stamp]);
    if (brok) rows.push(["Brokerage or commission", brok]);
    if (legal) rows.push(["Legal, valuation and other buying costs", legal]);
    if (gst) rows.push(["GST paid", gst]);
    rows.push(["Cost of acquisition to record", cost]);
    o.rows = rows;

    // Holding period
    var ltTxt = "";
    if (P.valid(v.bdate)) {
      var from = nextDay(P.addMonths(v.bdate, A[a].lt));
      ltTxt = "Bought on " + P.day(v.bdate) + ". A sale from <b>" + P.day(from) + "</b> is long-term (held more than " + A[a].lt + " months, section 2(101)).";
      o.rows.push(["Long-term from", P.day(from)]);
    } else ltTxt = "Enter the date you bought it to see when it turns long-term (more than " + A[a].lt + " months, section 2(101)).";
    h += "<p><b>Holding period.</b> " + ltTxt + "</p>";

    // Stamp duty value check
    if (land) {
      var sdv = pos(v.sdv), sdva = pos(v.sdva), useAgr = !!(agd && sdva && early && v.bdate && agd < v.bdate);
      var val = useAgr ? sdva : sdv;
      n.sdvagr = useAgr ? 1 : 0;
      if (val) {
        var ex = val - price, lim = Math.max(D.gap.floor, price * D.gap.pct / 100);
        n.sdvtax = ex > lim ? ex : 0;
        h += "<p><b>Stamp duty value.</b> " + (useAgr ? "The value on the agreement date is used, as part was paid by bank on or before it (section 92(4)(a)). " : "") +
          (n.sdvtax ? "It is " + M(ex) + " more than the price, above the " + M(lim) + " allowed, so <b>" + M(ex) + " may be taxed as your income</b> this year (section 92(2)(m)(ii)(B)). The cost on a later sale is then the value taken into account (section 73(1) Table Sl. No. 17), commonly read as the stamp duty value; keep the valuation papers."
            : ex > 0 ? "It is " + M(ex) + " more than the price, within the " + M(lim) + " allowed, so nothing is taxed on the purchase."
            : "The price is at or above it: nothing is taxed on the purchase.") + "</p>";
        if (!useAgr && agd && sdva && !early) o.notes.push("The agreement-date value applies only if part of the price was paid by bank, card or UPI on or before the agreement date (section 92(4)(a)); no such payment is entered.");
      } else h += "<p><b>Stamp duty value.</b> Enter it from the registration papers to check section 92(2)(m).</p>";
    }
    if (n.cash) h += "<p><b>Cash.</b> " + (land ? "A cash payment of " + M(D.cash.take) + " or more for property is barred for the seller (section 185)." : "Cash of " + M(D.cash.recv) + " or more for one deal is barred for the seller (section 186).") + " Keep any receipt you have.</p>";

    h += "<p><b>Missing proof</b> (" + n.missing + ")</p>" + (miss.length ? ul(miss) : "<p>Nothing missing from what this page asks for.</p>");
    if (pays.length) h += "<p><b>Payment trail</b></p>" + ul(pays.map(function (p) {
      return (P.valid(p.pdt) ? P.day(p.pdt) : "Date not entered") + ": " + M(pos(p.pamt)) + " by " + MODE[MODE[p.pmode] ? p.pmode : "bank"] + (p.pprf ? ", proof kept" : ", <b>no proof yet</b>");
    }));
    o.html = h;
    var title = what ? TB.esc(what) + ": " : "";
    o.verdict = n.missing ? title + "<em>" + n.missing + (n.missing === 1 ? " proof" : " proofs") + "</em> still missing" : title + "Your file is <em>complete</em>";
    o.sub = "Cost to record: " + M(cost) + ". Print it, download the file, and keep both with the papers.";
    o.notes.push("Saved in this browser only, until you press Clear. Improvements later (not repairs) add to the cost: load the file and add them.");
    o.csv = [["Item", "Amount"]].concat(rows).concat([[], ["Missing proof"]], miss.map(function (x) { return [T.strip(x)]; }));
    return o;
  }

  TB.calc["future-sale-proof-file"] = calc;
  var tf = document.getElementById("tf");
  if (!tf || tf.getAttribute("data-tool") !== "future-sale-proof-file") return;
  TB.tool({
    calc: calc,
    render: function (r, v, ctx) {
      var k = A[v.asset] ? v.asset : "land";
      ctx.form.querySelectorAll(".spf-k").forEach(function (el) {
        el.hidden = (" " + el.getAttribute("data-k") + " ").indexOf(" " + k + " ") < 0;
      });
    },
    init: function (ctx) {
      var form = ctx.form, $ = function (id) { return document.getElementById(id); }, msg = function (t) { var m = $("spf-msg"); if (m) m.textContent = t; };
      var ev = function (el) { el.dispatchEvent(new Event("input", { bubbles: true })); el.dispatchEvent(new Event("change", { bubbles: true })); };
      $("spf-exp").addEventListener("click", function () {
        var v = T.read(form), out = {};
        Object.keys(v).forEach(function (k) { if (k.charAt(0) !== "_" && k !== "spf-file") out[k] = v[k]; });
        var a = document.createElement("a");
        a.href = URL.createObjectURL(new Blob([JSON.stringify({ file: "future-sale-proof-file", v: 1, values: out }, null, 1)], { type: "application/json" }));
        a.download = "sale-proof-file.json"; document.body.appendChild(a); a.click(); a.remove();
        msg("Downloaded. The file holds what you typed, so keep it private.");
      });
      var file = $("spf-file");
      file.addEventListener("change", function () {
        var f = file.files && file.files[0]; if (!f) return;
        var rd = new FileReader();
        rd.onload = function () {
          var o; try { o = JSON.parse(rd.result); } catch (e) { o = null; }
          var vals = o && o.file === "future-sale-proof-file" && o.values && typeof o.values === "object" ? o.values : null;
          if (!vals) { msg("That file is not a sale proof file from this page."); file.value = ""; return; }
          var rk = {}; Object.keys(vals).forEach(function (k) { if (/^p(dt|amt|mode|prf)_\d+$/.test(k)) rk[k] = 1; });
          T.setRows(rk);
          Object.keys(vals).forEach(function (k) {
            var x = vals[k];
            if (typeof x === "object" && x !== null) return;
            var seg = form.querySelector('.seg[data-seg="' + k + '"] button[data-v="' + String(x).replace(/[^\w-]/g, "") + '"]');
            if (seg) { seg.click(); return; }
            var el = document.getElementById(k);
            if (!el || !form.contains(el) || el.type === "file") return;
            if (el.type === "checkbox") el.checked = x === true || x === "true";
            else el.value = String(x).slice(0, 200);
            ev(el);
          });
          msg("Loaded your file. Add anything new, then download it again."); file.value = "";
        };
        rd.readAsText(f);
      });
      $("spf-clr").addEventListener("click", function () {
        var r = $("treset"); if (r) r.click();
        msg("Cleared from this browser. Your downloaded file, if any, is not touched.");
      });
    }
  });
})();
