/* Freelancer invoice maker (tools/invoice_maker.py). GST at the rate the user picks per item (the GST calculator's
   list), CGST + SGST (UTGST in a union territory without a legislature) when the user's state is the place of supply,
   else IGST; nil for an export under LUT. Expected TDS from the TDS rate finder's rows (data.tds: rate, limit, mode),
   on the amount before GST, with the year's earlier billing to the client. The unpaid tracker and everything else is
   the calculator's own autosave (this browser only); "Clear everything" runs Start again. User text is escaped. */
(function () {
  var T = TB.T, D = T.data() || {}, TDS = D.tds || {}, ST = D.states || {};
  var UT = { AN: 1, CH: 1, DH: 1, LA: 1, LD: 1 };
  var CONT_SINGLE = 30000;   // the rate finder's single-payment test for contractors (tds-rates.js)
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var p2 = function (x) { return Math.round(x * 100) / 100; };
  var R = function (x) { return "₹" + (+x || 0).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
  var E = function (s) { return TB.esc(String(s == null ? "" : s).trim()); };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return null;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] ? d : null;
  };
  var fmt = function (d) { return d.getUTCDate() + " " + MON[d.getUTCMonth()] + " " + d.getUTCFullYear(); };
  var today = function () { var n = new Date(); return new Date(Date.UTC(n.getFullYear(), n.getMonth(), n.getDate())); };

  // TDS the client deducts from this invoice, as the TDS rate finder works it (no earlier TDS on prior billing).
  function tdsOf(row, amt, prior) {
    var total = amt + prior, base = 0;
    if (!row) return { base: 0, tds: 0 };
    if (row.mode === "cont") base = total > row.thr && prior <= row.thr ? total : prior > row.thr ? amt : amt > CONT_SINGLE ? amt : 0;
    else if (total > row.thr) base = prior > row.thr ? amt : total;
    return { base: base, tds: Math.round(base * row.rate) };
  }

  function tracker(v) {
    var asof = valid(v.asof) || today(), due = Math.max(0, Math.round(+v.due || 0)), rows = [], owed = 0, late = 0, n = 0;
    T.list(v, "up").forEach(function (x) {
      var amt = Math.max(0, +x.pa || 0), got = Math.max(0, +x.pr || 0), left = p2(Math.max(0, amt - got));
      if (!amt) return;
      n++;
      var d = valid(x.pd), days = d ? Math.round((asof - d) / 86400000) : null, over = days != null && days > due;
      owed = p2(owed + left);
      if (left && over) late++;
      rows.push([E(x.pn) || "No number", E(x.pc) || "Client", d ? fmt(d) : "No date", R(amt), R(left),
        !left ? "Paid" : days == null ? "Add the date" : over ? (days - due) + " days past due" : days < 0 ? "Dated ahead" : "Due in " + (due - days) + " days"]);
    });
    return { n: n, owed: owed, late: late, rows: rows, asof: asof, due: due };
  }

  TB.tool({
    calc: function (v) {
      var reg = v.reg === "y", mys = v.mys || "", pos = v.pos || "", abroad = pos === "ab";
      var items = [], sub = 0;
      T.list(v, "it").forEach(function (x) {
        var amt = p2(Math.max(0, +x.am || 0));
        if (!amt) return;
        items.push({ ds: String(x.ds || "").trim(), amt: amt, rate: Math.max(0, parseFloat(x.rt) || 0) });
        sub = p2(sub + amt);
      });
      var tr = tracker(v);
      if (!items.length && !tr.n) return { empty: true, emptySub: "Enter an item and its amount to make the invoice.", n: { sub: 0, total: 0 } };
      if (items.length && reg && (!mys || !pos)) return { empty: true, emptySub: "Pick your state and the place of supply to split the GST.", n: { sub: sub, total: 0 } };

      var split = !reg ? "none" : abroad ? (v.lut === "n" ? "igst" : "lut") : mys === pos ? "cs" : "igst";
      var cg = 0, sg = 0, ig = 0, lines = "";
      items.forEach(function (it) {
        var tax = split === "cs" || split === "igst" ? p2(it.amt * it.rate / 100) : 0, c = 0, s = 0, i = 0;
        if (split === "cs") { c = p2(tax / 2); s = p2(tax - c); } else if (split === "igst") i = tax;
        cg = p2(cg + c); sg = p2(sg + s); ig = p2(ig + i);
        lines += "<tr><td>" + (E(it.ds) || "Item") + "</td><td class=\"im-n\">" + R(it.amt) + "</td>"
          + (reg ? "<td class=\"im-n\">" + (split === "lut" ? "0% (LUT)" : it.rate + "%") + "</td><td class=\"im-n\">" + R(c + s + i) + "</td>" : "") + "</tr>";
      });
      var gst = p2(cg + sg + ig), total = p2(sub + gst);
      var row = TDS[v.tds], prior = Math.max(0, +v.prior || 0), t = abroad || !items.length ? { base: 0, tds: 0 } : tdsOf(row, sub, prior);
      var net = p2(total - t.tds), sgName = UT[mys] ? "UTGST" : "SGST";
      var idt = valid(v.idt), due = Math.max(0, Math.round(+v.due || 0));
      var dueDt = idt ? new Date(idt.getTime() + due * 86400000) : null;

      var h = "";
      if (items.length) {
        h += "<div class=\"im-doc\"><h3>" + (reg ? "Tax invoice" : "Invoice") + (v.no ? " " + E(v.no) : "") + "</h3>"
          + "<p>" + (idt ? "Date: " + fmt(idt) : "Date: add the invoice date") + (dueDt && due ? ". Payment due by " + fmt(dueDt) : "") + "</p>"
          + "<div class=\"im-pp\"><div><strong>From</strong><p>" + (E(v.me) || "Your name") + "</p>" + (v.myadd ? "<p>" + E(v.myadd) + "</p>" : "")
          + (v.mypan ? "<p>PAN: " + E(v.mypan) + "</p>" : "") + (reg && v.mygst ? "<p>GSTIN: " + E(v.mygst) + "</p>" : "")
          + (mys ? "<p>State: " + E(ST[mys] || mys) + "</p>" : "") + "</div>"
          + "<div><strong>To</strong><p>" + (E(v.cl) || "Client name") + "</p>" + (v.cladd ? "<p>" + E(v.cladd) + "</p>" : "")
          + (v.clgst ? "<p>GSTIN: " + E(v.clgst) + "</p>" : "")
          + (pos ? "<p>Place of supply: " + (abroad ? "Outside India" : E(ST[pos] || pos)) + "</p>" : "") + "</div></div>"
          + "<table><thead><tr><th scope=\"col\">Description</th><th scope=\"col\" class=\"im-n\">Amount</th>"
          + (reg ? "<th scope=\"col\" class=\"im-n\">GST rate</th><th scope=\"col\" class=\"im-n\">GST</th>" : "") + "</tr></thead><tbody>" + lines + "</tbody></table>"
          + "<table><tbody><tr><th scope=\"row\">Taxable value</th><td class=\"im-n\">" + R(sub) + "</td></tr>"
          + (split === "cs" ? "<tr><th scope=\"row\">CGST</th><td class=\"im-n\">" + R(cg) + "</td></tr><tr><th scope=\"row\">" + sgName + "</th><td class=\"im-n\">" + R(sg) + "</td></tr>" : "")
          + (split === "igst" ? "<tr><th scope=\"row\">IGST</th><td class=\"im-n\">" + R(ig) + "</td></tr>" : "")
          + "<tr><th scope=\"row\">Invoice total</th><td class=\"im-n\"><strong>" + R(total) + "</strong></td></tr></tbody></table>"
          + (split === "lut" ? "<p>Supply meant for export under a letter of undertaking, without payment of IGST.</p>" : "")
          + (!reg ? "<p>Not registered under GST: no GST charged.</p>" : "") + "</div>";
      }
      var tips = [];
      if (t.tds) tips.push("The client is likely to cut " + R(t.tds) + " TDS (" + E(row.rt) + " of " + R(t.base) + ", " + E(row.sec) + ", old " + E(row.old) + "), so about " + R(net) + " should reach you."
        + (t.base > sub ? " That includes catch-up TDS on your earlier fees this year, because the year's total has just passed the limit." : ""));
      else if (row && items.length && !abroad) tips.push("No TDS expected yet: " + E(row.tt).replace(/^./, function (c) { return c.toLowerCase(); }) + ".");
      if (reg && split === "igst" && !abroad) tips.push("IGST because the place of supply is not your state.");
      if (reg && abroad) tips.push("Export: check it meets the export conditions of the IGST Act. " + (split === "lut" ? "No IGST under a letter of undertaking." : "IGST charged; it can be claimed back as a refund."));
      if (reg && !v.mygst) tips.push("Add your GSTIN: a tax invoice needs it.");
      if (!v.no && items.length) tips.push("Add an invoice number, in one series without gaps.");
      if (tr.n) tips.push("Unpaid: " + R(tr.owed) + " across " + tr.n + (tr.n === 1 ? " invoice" : " invoices") + (tr.late ? ", " + tr.late + " past due" : "") + ".");
      if (tr.late && v.udyam) tips.push("You are a micro or small enterprise: a business client that pays later than the MSMED Act time limit cannot deduct the amount until it pays (section 37(2)(g)). See the " + a("msme-payment-tracker", "MSME payment tracker") + ".");
      if (tips.length) h += "<ul class=\"im-l\">" + tips.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>";
      if (items.length) h += "<p>Log this fee in the " + a("freelancer-tax-set-aside", "set-aside ledger") + " to see the income tax to keep aside.</p>";

      var out = {
        verdict: items.length ? "Invoice total <em>" + R(total) + "</em>" : "Unpaid: <em>" + R(tr.owed) + "</em>",
        sub: items.length ? (t.tds ? "About " + R(net) + " reaches you after " + R(t.tds) + " TDS." : "No TDS expected on this invoice.") : tr.late + " past due.",
        rows: items.length ? [["Taxable value", sub], split === "cs" ? ["CGST", cg] : null, split === "cs" ? [sgName, sg] : null,
          split === "igst" ? ["IGST", ig] : null, ["Invoice total", total], ["TDS the client may cut", t.tds], ["Reaches you", net]].filter(Boolean) : [],
        html: h,
        notes: ["GST at the rates you picked; TDS at the TDS rate finder's rates and limits, on the amount before GST, with a valid PAN."],
        hint: "Information, not advice. Everything here is kept only in this browser; print or save the invoice as PDF.",
        n: { sub: sub, cgst: cg, sgst: sg, igst: ig, gst: gst, total: total, tdsBase: t.base, tds: t.tds, net: net, owed: tr.owed, late: tr.late, unpaid: tr.n }
      };
      if (tr.n) out.table = { head: ["Invoice", "Client", "Date", "Amount", "Still owed", "Status"], rows: tr.rows };
      return out;
    },
    init: function () {
      var b = document.getElementById("im-clear"), r = document.getElementById("treset"), m = document.getElementById("im-msg");
      if (b && r) b.addEventListener("click", function () { r.click(); if (m) m.textContent = "Everything on this page is cleared from this browser."; });
    }
  });
})();
