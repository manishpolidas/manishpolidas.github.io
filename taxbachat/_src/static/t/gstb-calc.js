/* GST calculator: add GST to a price or take it out of a GST-inclusive price, line by line, split into CGST + SGST
   (same state) or IGST (between states). Rates from 22 September 2025 (plus 12% and 28% for older invoices). */
(function () {
  var T = TB.T, G = TB.gstb, E = TB.esc;
  // ---- round-87 D45: quantity, round-off and a bill to print. calc() never reads the names, addresses, GSTINs, number or date: the bill
  // holds blanks (.gb-f), and render() fills them with textContent. Links, saved figures, scenarios, share text and the CSV never have them.
  var BLANK = "____________";
  function typed(id) { var el = document.getElementById(id); return el ? el.value.replace(/\s+/g, " ").trim() : ""; }
  function gap(id, t) { return "<p" + (t ? " data-opt" : "") + ">" + (t ? t + ": " : "") + "<span class=\"gb-f\" data-f=\"" + id + "\">" + (t ? "" : BLANK) + "</span></p>"; }
  function bill(L, inter, tot, off, pay, rnd) {
    var head = ["Item", "Quantity", "Before GST", "GST rate"].concat(inter ? ["IGST"] : ["CGST", "SGST"], ["Total"]);
    var end = [["Before GST", G.m2(tot.base)]].concat(inter ? [["IGST", G.m2(tot.igst)]] : [["CGST", G.m2(tot.cgst)], ["SGST", G.m2(tot.sgst)]]);
    if (rnd) end.push(["Round-off", G.m2(off)]);
    return "<div class=\"gb-doc\"><h3>GST bill</h3><div class=\"gb-top\">" + gap("bno", "Bill number") + gap("bdate", "Date") + "</div><div class=\"gb-pp\"><div><b>Seller</b>" +
      gap("bseller") + gap("bsaddr", "Address") + gap("bsgst", "GSTIN") + "</div><div><b>Buyer</b>" + gap("bbuyer") + gap("bbaddr", "Address") + gap("bbgst", "GSTIN") + "</div></div>" +
      T.table({ head: head, rows: L.map(function (x) { return [E(x.name), String(x.qty), G.m2(x.base), G.pc(x.rate)].concat(inter ? [G.m2(x.igst)] : [G.m2(x.cgst), G.m2(x.sgst)], [G.m2(x.total)]); }) }) +
      T.table({ head: ["Total", "Amount"], rows: end, foot: ["To pay", G.m2(pay)] }) + "</div><p><button type=\"button\" class=\"btn ghost\" id=\"gb-go\">Print only the bill</button></p>";
  }
  function onlyBill() {
    var doc = document.querySelector("#tx .gb-doc"); if (!doc) return;
    var box = document.createElement("div"), end = function () { document.body.classList.remove("gb-one"); box.remove(); window.removeEventListener("afterprint", end); };
    box.id = "gb-print"; box.appendChild(doc.cloneNode(true)); document.body.appendChild(box); document.body.classList.add("gb-one");
    window.addEventListener("afterprint", end); window.print();
  }
  TB.tool({
    render: function (r) {
      if (r.empty) return;
      document.querySelectorAll("#tx .gb-f").forEach(function (el) {
        var id = el.getAttribute("data-f"), x = typed(id), p = el.parentNode;
        if (id === "bdate" && x) x = x.split("-").reverse().join("-");
        if (p.hasAttribute("data-opt")) p.hidden = !x;
        el.textContent = x || (p.hasAttribute("data-opt") ? "" : BLANK);
      });
    },
    init: function () {
      document.addEventListener("click", function (e) { if (e.target && e.target.id === "gb-go") onlyBill(); });
    },
    calc: function (v) {
      var out = v.mode === "out", inter = v.supply === "inter";
      var rows = T.list(v, "items").filter(function (r) { return (+r.amt || 0) > 0; });
      if (!rows.length) return { empty: true, emptySub: "Enter an amount for at least one item. Amounts of zero or less are left out." };
      var L = rows.map(function (r, k) {
        var rate = +r.rate, qty = +r.qty > 0 ? +r.qty : 1, amt = qty === 1 ? +r.amt : G.r2(+r.amt * qty), base, tax, total;
        if (isNaN(rate) || rate < 0) rate = 0;
        if (out) { total = amt; base = G.r2(amt * 100 / (100 + rate)); tax = G.r2(total - base); }
        else { base = amt; tax = G.r2(amt * rate / 100); total = G.r2(base + tax); }
        var half = inter ? 0 : G.r2(tax / 2);
        return { name: String(r.name || "").trim() || "Item " + (k + 1), qty: qty, rate: rate, base: base, tax: tax, total: total,
          cgst: half, sgst: inter ? 0 : G.r2(tax - half), igst: inter ? tax : 0 };
      });
      var S = function (f) { return G.r2(L.reduce(function (a, x) { return a + x[f]; }, 0)); };
      var base = S("base"), tax = S("tax"), total = S("total"), cgst = S("cgst"), sgst = S("sgst"), igst = S("igst");
      var rnd = !!v.rnd, pay = rnd ? Math.floor((Math.round(total * 100) + 50) / 100) : total, off = G.r2(pay - total);   // CGST Act, section 170: 50 paise or more goes up
      var many = L.length > 1;
      var head = out ? "Price before GST: <em>" + G.m2(base) + "</em>" : "Price with GST: <em>" + G.m2(total) + "</em>";
      var split = inter ? "IGST " + G.m2(igst) : "CGST " + G.m2(cgst) + " + SGST " + G.m2(sgst);
      var sub = (out ? "The " + G.m2(total) + " you pay includes " : "On " + G.m2(base) + ", the GST is ") + G.m2(tax) + " (" + split + ")" +
        (many ? " across " + L.length + " items." : " at " + G.pc(L[0].rate) + ".");
      var tbl = {
        head: ["Item", "Rate", "Before GST", inter ? "IGST" : "CGST + SGST", "With GST"],
        rows: L.map(function (x) { return [E(x.name), G.pc(x.rate), G.m2(x.base), G.m2(x.tax), G.m2(x.total)]; }),
        foot: ["Total", "", G.m2(base), G.m2(tax), G.m2(total)]
      };
      var work = [];
      L.forEach(function (x) {
        if (out) {
          work.push([x.name + ": take GST out", "Price ÷ (1 + " + G.pc(x.rate) + "), that is " + G.m2(x.total) + " ÷ " + String(+(1 + x.rate / 100).toFixed(4)), G.m2(x.base)]);
          work.push([x.name + ": the GST in it", G.m2(x.total) + " − " + G.m2(x.base), G.m2(x.tax)]);
        } else {
          work.push([x.name + ": GST at " + G.pc(x.rate), G.m2(x.base) + " × " + G.pc(x.rate), G.m2(x.tax)]);
        }
      });
      if (inter) work.push(["Between states: all of it is IGST", "Goes to the Centre and is shared with the destination state", G.m2(igst)]);
      else work.push(["Within a state: half CGST, half SGST", "CGST " + G.m2(cgst) + " to the Centre, SGST " + G.m2(sgst) + " to the state", G.m2(tax)]);
      work.push(["Price with GST", "Before GST " + G.m2(base) + " + GST " + G.m2(tax), G.m2(total)]);
      var byRate = {};
      L.forEach(function (x) { var b = byRate[x.rate] = byRate[x.rate] || { base: 0, tax: 0, cgst: 0, sgst: 0 }; b.base += x.base; b.tax += x.tax; b.cgst += x.cgst; b.sgst += x.sgst; });
      var rates = Object.keys(byRate).map(Number).sort(function (a, b) { return a - b; });
      var html = "";
      if (rates.length > 1) {
        html = "<h3 class=\"gstb-h\">By rate, the way GST returns ask for it</h3>" + T.table({
          head: inter ? ["Rate", "Taxable value", "IGST"] : ["Rate", "Taxable value", "CGST", "SGST"],
          rows: rates.map(function (r) {
            var b = byRate[r];
            return inter ? [G.pc(r), G.m2(G.r2(b.base)), G.m2(G.r2(b.tax))] : [G.pc(r), G.m2(G.r2(b.base)), G.m2(G.r2(b.cgst)), G.m2(G.r2(b.sgst))];
          })
        });
      }
      if (v.bill) html += bill(L, inter, { base: base, cgst: cgst, sgst: sgst, igst: igst }, off, pay, rnd);
      if (L.some(function (x) { return x.qty !== 1; })) L.forEach(function (x, k) { if (x.qty !== 1) work.splice(k, 0, [x.name + ": quantity", x.qty + " × " + G.m2(+rows[k].amt), G.m2(out ? x.total : x.base)]); });
      if (rnd) work.push(["Rounded to the nearest rupee", "Round-off " + G.m2(off), G.m2(pay)]);
      var odd = L.filter(function (x) { return x.rate === 12 || x.rate === 28; });
      var hint = odd.length ? "<b>12% and 28% no longer apply to new supplies.</b> They were replaced from 22 September 2025. Use them only for an invoice dated before that." : "";
      return {
        verdict: head, sub: sub, table: tbl,
        rows: [["Before GST", G.m2(base)], inter ? ["IGST", G.m2(igst)] : ["CGST", G.m2(cgst)], inter ? null : ["SGST", G.m2(sgst)], ["Price with GST", G.m2(total)], rnd ? ["Round-off", G.m2(off)] : null, rnd ? ["Bill to pay", G.m2(pay)] : null],
        html: html, hint: hint, work: work,
        notes: ["Rounded to the paisa on each item. Invoices usually show the final total to the nearest rupee, which is allowed.",
          "Check the rate for your item in the rate schedule: the same product can carry a different rate depending on its description or code."],
        n: { base: base, tax: tax, total: total, cgst: cgst, sgst: sgst, igst: igst, lines: L.length, off: off, pay: pay },
        text: "GST on " + L.length + " item(s): before GST " + G.m2(base) + ", GST " + G.m2(tax) + " (" + split + "), total " + G.m2(total) + (rnd ? ", rounded to " + G.m2(pay) : "") + ".",
        share: "GST: " + G.m2(base) + " before GST, " + G.m2(tax) + " GST, " + G.m2(total) + " with GST.",
        csv: [["Item", "Rate", "Before GST", "CGST", "SGST", "IGST", "With GST"]].concat(L.map(function (x) { return [x.name, x.rate + "%", x.base, x.cgst, x.sgst, x.igst, x.total]; }),
          [["Total", "", base, cgst, sgst, igst, total]], rnd ? [["Round-off", "", "", "", "", "", off], ["Bill to pay", "", "", "", "", "", pay]] : [])
      };
    }
  });
})();
