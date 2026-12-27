/* HRA proof reconciler. Reads a bank statement CSV in the browser (TB.cgi.csv / num / date from cgi-core.js), finds
   the rent debit for each month rented, and lists months with no matching debit, cash months, months with no receipt,
   the landlord PAN need (rule 205(2), limit from tools/hra_proof.py) and a proof pack checklist. The reader's choices
   live in two hidden fields: "mo" ("2026-07:cash,...") for unmatched months and "rm" ("2026-04:1,...") for receipts.
   Nothing is uploaded or saved: every field is data-nosave. No HRA exemption or tax is worked out here. */
(function () {
  var T = TB.T, M = T.money, D = T.data(), C = TB.cgi, esc = TB.esc;
  var WHY = [["", "Not sure yet"], ["cash", "Paid in cash"], ["other", "Paid from another account"], ["none", "Not paid or not rented"]];

  function findHead(rows) {
    for (var i = 0; i < Math.min(rows.length, 30); i++) {
      var r = rows[i].map(function (c) { return String(c || "").trim().toLowerCase(); });
      if (r.some(function (c) { return /date/.test(c); }) && r.some(function (c) { return /narration|description|particulars|details|remarks/.test(c); })) return i;
    }
    return -1;
  }
  function guess(head) {
    var g = { date: -1, desc: -1, dr: -1, amt: -1, type: -1 };
    head.forEach(function (c, i) {
      c = String(c || "").trim().toLowerCase();
      if (/dr\s*\/\s*cr|cr\s*\/\s*dr|^type$|debit\s*\/\s*credit/.test(c)) { if (g.type < 0) g.type = i; return; }
      if (/date/.test(c)) { if (g.date < 0 || (/value/.test(head[g.date].toLowerCase()) && !/value/.test(c))) g.date = i; return; }
      if (/narration|description|particulars|details|remarks/.test(c)) { if (g.desc < 0) g.desc = i; return; }
      if (/balance/.test(c)) return;
      if (/withdraw|debit|\bdr\b|money out|paid out/.test(c)) { if (g.dr < 0) g.dr = i; return; }
      if (/deposit|credit|\bcr\b|money in/.test(c)) return;
      if (/amount|\bamt\b/.test(c) && g.amt < 0) g.amt = i;
    });
    return g;
  }
  function pick(v, k, g) { var s = String(v["c_" + k] == null ? "" : v["c_" + k]); return s !== "" && isFinite(+s) ? +s : g[k]; }
  function pairs(s) { var o = {}; String(s || "").split(",").forEach(function (p) { var q = p.split(":"); if (q[0]) o[q[0]] = q[1] || ""; }); return o; }
  function join(o) { return Object.keys(o).map(function (k) { return k + ":" + o[k]; }).join(","); }
  function first(ym) { return C.day(+ym.slice(0, 4), +ym.slice(5, 7), 1); }
  function last(ym) { var y = +ym.slice(0, 4), m = +ym.slice(5, 7); return C.day(m === 12 ? y + 1 : y, m === 12 ? 1 : m + 1, 1) - 1; }

  // Debits from the statement: [{d, desc, amt}], or an object saying what is missing.
  function debits(v) {
    var text = String(v.csv || "");
    if (!text.trim()) return { none: true, list: [] };
    if (/^%PDF/.test(text)) return { err: "That is a PDF. Download the statement as CSV or Excel from net banking instead." };
    var rows = C.csv(text).rows, hi = findHead(rows);
    if (hi < 0) hi = 0;
    var head = rows[hi] || [], g = guess(head), m = {};
    ["date", "desc", "dr", "amt"].forEach(function (k) { m[k] = pick(v, k, g); });
    m.type = g.type;
    if (m.date < 0 || m.desc < 0 || (m.dr < 0 && m.amt < 0)) return { head: head, map: m, err: "Pick the date, description and money out columns under “Your bank statement”." };
    var list = [];
    for (var i = hi + 1; i < rows.length; i++) {
      var r = rows[i], desc = String(r[m.desc] == null ? "" : r[m.desc]).replace(/\s+/g, " ").trim(), a = 0;
      if (m.dr >= 0) a = Math.abs(C.num(r[m.dr]) || 0);
      else {
        var x = C.num(r[m.amt]) || 0, ty = m.type >= 0 ? String(r[m.type] || "").toLowerCase() : "";
        a = /^(dr|d|debit)\b/.test(ty) ? Math.abs(x) : /^(cr|c|credit)\b/.test(ty) ? 0 : x < 0 ? -x : 0;
      }
      var d = C.date(r[m.date]);
      if (a && d != null) list.push({ d: d, desc: desc, amt: a });
    }
    return { head: head, map: m, list: list };
  }

  function calc(v) {
    var rent = +v.rent || 0;
    if (rent <= 0) return { empty: true, emptySub: "Enter your monthly rent, then choose your bank statement CSV or paste it, or try the example." };
    var a = D.months.indexOf(v.from), b = D.months.indexOf(v.to);
    if (a < 0) a = 0; if (b < 0) b = D.months.length - 1;
    if (b < a) return { empty: true, emptySub: "Choose a last month that is the same as or after the first month." };
    var st = debits(v);
    if (st.err && !st.head) return { empty: true, emptySub: st.err };
    var kw = String(v.kw || "").trim().toLowerCase(), tol = Math.max(1, rent * 0.02);
    var cand = (st.list || []).filter(function (l) { return kw ? l.desc.toLowerCase().indexOf(kw) >= 0 : Math.abs(l.amt - rent) <= tol; })
      .sort(function (x, y) { return x.d - y.d; });
    var why = pairs(v.mo), rm = pairs(v.rm), pay = v.pay || "bank", rc = v.rcpt || "all";
    // Pass 1: a debit dated in the month (or, for people who pay ahead, within 7 days before it: both are tried and
    // the one that backs more months is kept). With the landlord's name every such debit adds up (rent paid in
    // parts); on amount alone, one debit a month. Pass 2: months still empty take an unused debit from 7 days before
    // the month to the 10th of the month after.
    function match(off) {
      var ms = [], used = [];
      for (var i = a; i <= b; i++) ms.push({ ym: D.months[i], name: D.names[i], lo: first(D.months[i]), hi: last(D.months[i]), got: [], paid: 0 });
      cand.forEach(function (l, k) {
        ms.forEach(function (x) {
          if (used[k] || l.d + off < x.lo || l.d + off > x.hi || (!kw && x.got.length)) return;
          x.got.push(l); x.paid += l.amt; used[k] = true;
        });
      });
      ms.forEach(function (x) {
        if (x.got.length) return;
        for (var k = 0; k < cand.length; k++) {
          var l = cand[k];
          if (used[k] || l.d < x.lo - 7 || l.d > x.hi + 10) continue;
          x.got.push(l); x.paid += l.amt; used[k] = true;
          if (!kw || x.paid >= rent - tol) break;
        }
      });
      ms.hits = ms.filter(function (x) { return x.paid >= rent - tol; }).length;
      return ms;
    }
    var mon = match(0), ahead = match(7);
    if (ahead.hits > mon.hits) mon = ahead;

    var n = { months: mon.length, bank: 0, short: 0, nomatch: 0, cash: 0, other: 0, notpaid: 0, rcpt: 0, norcpt: 0, rentYear: 0, paidBank: 0, needPan: 0, tds: 0 };
    var miss = [], cashM = [], noRc = [], shortM = [];
    mon.forEach(function (x) {
      x.paid = Math.round(x.paid * 100) / 100;
      if (x.paid >= rent - tol) x.st = "bank";
      else if (x.paid > 0) x.st = "short";
      else x.st = why[x.ym] || (pay === "cash" ? "cash" : "");
      if (x.st === "short" && why[x.ym] && why[x.ym] !== "none") x.how = why[x.ym];
      n.paidBank += x.paid;
      if (x.st === "bank") n.bank++;
      else if (x.st === "short") { n.short++; shortM.push(x.name); }
      else if (x.st === "cash") { n.cash++; cashM.push(x.name); }
      else if (x.st === "other") n.other++;
      else if (x.st === "none") n.notpaid++;
      else { n.nomatch++; miss.push(x.name); }
      x.paidRent = x.st === "none" ? 0 : rent;
      if (x.st === "short" && !x.how) x.paidRent = x.paid;
      n.rentYear += x.paidRent;
      x.rc = x.st === "none" ? false : rc === "all" ? true : rc === "none" ? false : rm[x.ym] === "1";
      if (x.st !== "none") { if (x.rc) n.rcpt++; else { n.norcpt++; noRc.push(x.name); } }
    });
    n.paidBank = Math.round(n.paidBank * 100) / 100;
    n.rentYear = Math.round(n.rentYear * 100) / 100;
    n.needPan = n.rentYear > D.panLimit ? 1 : 0;
    n.tds = rent > D.tdsMonth ? 1 : 0;
    var proved = n.bank, claim = mon.length - n.notpaid;

    var o = { n: n, head: st.head, map: st.map };
    o.verdict = st.none ? "No statement given: <em>" + claim + " month" + (claim === 1 ? "" : "s") + "</em> to back with receipts"
      : "<em>" + proved + " of " + claim + "</em> month" + (claim === 1 ? "" : "s") + " backed by a bank debit";
    o.sub = st.err ? esc(st.err) : st.none ? "Choose your bank statement CSV to match the rent month by month." :
      "Rent you paid in these months, as entered: " + M(n.rentYear) + ". Debits matched to rent: " + M(n.paidBank) + ".";
    o.rows = [["Months rented", String(mon.length)], ["Backed by a bank debit", String(n.bank)]];
    if (n.short) o.rows.push(["Debit less than the rent", String(n.short)]);
    if (n.cash) o.rows.push(["Paid in cash", String(n.cash)]);
    if (n.other) o.rows.push(["Paid from another account", String(n.other)]);
    if (n.nomatch) o.rows.push(["No matching debit, not explained", String(n.nomatch)]);
    if (n.notpaid) o.rows.push(["Not paid or not rented", String(n.notpaid)]);
    o.rows.push(["Months with a receipt", String(n.rcpt) + " of " + String(claim)]);
    o.rows.push(["Rent for the months you paid", n.rentYear]);

    var h = "";
    function ul(items) { return '<ul class="hp-l">' + items.map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ul>"; }
    var flags = [];
    if (miss.length) flags.push("<b>No matching debit</b> for " + miss.join(", ") + ". Pick below how you paid: cash, another account, or not paid.");
    if (shortM.length) flags.push("<b>Less than the rent</b> in " + shortM.join(", ") + ". Claim HRA only on what you paid, or show how the rest was paid.");
    if (cashM.length) flags.push("<b>Paid in cash</b> in " + cashM.join(", ") + ": a receipt signed by the landlord is the main proof for these months.");
    if (noRc.length) flags.push("<b>No receipt yet</b> for " + noRc.join(", ") + ". Make them with the <a href=\"../rent-receipt-generator/\">rent receipt generator</a>.");
    if (n.needPan) flags.push(v.pan === "have" ? "<b>Landlord’s PAN</b>: rent of " + M(n.rentYear) + " is over " + M(D.panLimit) + " a year, so give your employer the landlord’s name, address and PAN. You have it." :
      "<b>Landlord’s PAN needed</b>: rent of " + M(n.rentYear) + " is over " + M(D.panLimit) + " a year (rule 205(2)). " +
      (v.pan === "no" ? "The landlord has no PAN: employers usually ask for a signed declaration saying so." : "Ask the landlord for it before you submit proof."));
    if (n.tds) flags.push("<b>Rent above " + M(D.tdsMonth) + " a month</b>: you may have to deduct TDS from it. See the <a href=\"../rent-tds-calculator/\">rent TDS calculator</a>.");
    if (flags.length) h += "<p><b>What to sort out</b></p>" + ul(flags);
    else h += "<p><b>Every month is backed by a bank debit and a receipt.</b></p>";

    var ck = [
      [true, "Rent agreement naming you, the landlord, the address and the rent"],
      [!miss.length && !shortM.length, "Bank statement pages showing the rent debits" + (n.bank ? " (" + n.bank + " month" + (n.bank === 1 ? "" : "s") + " found)" : "")],
      [!noRc.length, "Signed rent receipts for every month you claim" + (noRc.length ? " (missing: " + noRc.length + ")" : "")],
      [!n.needPan || v.pan === "have", n.needPan ? "Landlord’s name, address and PAN (or a declaration that there is none) for Form 124" : "Landlord’s PAN: not needed while rent is " + M(D.panLimit) + " a year or less"]
    ];
    if (n.other) ck.push([false, "Statement of the other account for the months paid from it"]);
    h += "<p><b>Proof pack checklist</b></p>" + ul(ck.map(function (c) {
      return '<span class="' + (c[0] ? "hp-ok" : "hp-no") + '">' + (c[0] ? "✓ Ready" : "✗ To do") + "</span>: " + c[1];
    }));

    function sel(x) {
      if (x.st === "bank") return "Bank debit";
      return '<select class="hp-why" data-m="' + x.ym + '" aria-label="How the rent for ' + x.name + ' was paid">' + WHY.map(function (w) {
        return '<option value="' + w[0] + '"' + (((x.st === "short" ? x.how || "" : x.st) === w[0]) ? " selected" : "") + ">" + (x.st === "short" && !w[0] ? "Rest not paid" : w[1]) + "</option>";
      }).join("") + "</select>";
    }
    function box(x) {
      if (x.st === "none") return "";
      if (rc !== "pick") return x.rc ? "Yes" : "No";
      return '<input type="checkbox" class="hp-rc" data-m="' + x.ym + '" aria-label="Receipt for ' + x.name + '"' + (x.rc ? " checked" : "") + ">";
    }
    h += '<p><b>Month by month</b></p><div class="hp-w"><table class="hp-t"><tr><th>Month</th><th>Debit found</th><th>Amount</th><th>How paid</th><th>Receipt</th></tr>' +
      mon.map(function (x) {
        var d = x.got.map(function (l) { return esc(C.nice(l.d)) + " " + esc(l.desc); }).join("<br>");
        return "<tr><td>" + x.name + "</td><td>" + (d || "None") + '</td><td class="n">' + (x.paid ? M(x.paid) : "") + "</td><td>" + sel(x) + "</td><td>" + box(x) + "</td></tr>";
      }).join("") + "</table></div>";
    o.html = h;
    o.csv = [["Month", "Debits found", "Amount matched", "How paid", "Receipt"]].concat(mon.map(function (x) {
      var w = { bank: "Bank debit", "short": "Bank debit, less than the rent", cash: "Cash", other: "Another account", none: "Not paid", "": "No matching debit" }[x.st];
      return [x.name, x.got.map(function (l) { return C.iso(l.d) + " " + l.desc; }).join("; "), x.paid || "", w, x.st === "none" ? "" : x.rc ? "Yes" : "No"];
    }));
    o.notes = ["Your statement was read in this browser only. Nothing was uploaded or saved; close the tab to clear it."];
    if (!kw && !st.none) o.notes.push("Matched on the amount alone. Type the landlord’s name as it shows in your statement to match rent paid in parts.");
    return o;
  }

  var shown = "";
  function render(r, v, ctx) {
    var f = document.getElementById("tf");
    var sig = r.head ? r.head.join("\u0001") : "";
    if (sig !== shown) {
      shown = sig;
      ["c_date", "c_desc", "c_dr", "c_amt"].forEach(function (id) {
        var s = document.getElementById(id); if (!s) return;
        var keep = s.value;
        while (s.options.length > 1) s.remove(1);
        (r.head || []).forEach(function (c, i) {
          var o = document.createElement("option"); o.value = String(i); o.textContent = String(c || "Column " + (i + 1)); s.appendChild(o);
        });
        s.value = r.head && +keep < r.head.length ? keep : "";
      });
    }
    if (r.map) ["date", "desc", "dr", "amt"].forEach(function (k) {
      var s = document.getElementById("c_" + k), lab = s && s.options[0];
      if (lab) lab.textContent = r.map[k] >= 0 && r.head[r.map[k]] != null ? "Found: " + r.head[r.map[k]] : "Find it for me";
    });
    if (!f || f.hpBound) return;
    f.hpBound = true;
    var out = document.getElementById("tout") || document;
    out.addEventListener("change", function (e) {
      var s = e.target, cl = s.classList;
      if (!cl || !(cl.contains("hp-why") || cl.contains("hp-rc"))) return;
      var id = cl.contains("hp-why") ? "mo" : "rm", h = document.getElementById(id), map = pairs(h.value);
      map[s.getAttribute("data-m")] = id === "mo" ? s.value : (s.checked ? "1" : "0");
      h.value = join(map);
      ctx.update();
    });
    var inp = f.querySelector(".hp-in"), stl = f.querySelector(".hp-st"), area = document.getElementById("csv");
    if (inp) inp.addEventListener("change", function () {
      var file = inp.files && inp.files[0]; if (!file) return;
      var rd = new FileReader();
      rd.onload = function () {
        area.value = String(rd.result || "");
        stl.textContent = "Read " + file.name + " in this browser. Nothing was uploaded.";
        inp.value = "";
        ctx.update();
      };
      rd.onerror = function () { stl.textContent = "We couldn’t read that file. Save it as CSV and try again."; };
      rd.readAsText(file);
    });
    var clr = f.querySelector(".hp-clear");
    if (clr) clr.addEventListener("click", function () {
      area.value = ""; document.getElementById("mo").value = ""; document.getElementById("rm").value = ""; stl.textContent = "Cleared.";
      ["c_date", "c_desc", "c_dr", "c_amt"].forEach(function (id) { var s = document.getElementById(id); if (s) s.value = ""; });
      ctx.update();
    });
  }

  TB.calc["hra-proof-reconciler"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "hra-proof-reconciler") TB.tool({ calc: calc, render: render });
})();
