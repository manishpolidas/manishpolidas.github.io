/* Bank statement tax sifter. Reads a bank statement CSV in the browser (TB.cgi.csv / num / date from cgi-core.js),
   finds its columns, tags each line from its words (interest, dividend, rent, refund, salary, cash, insurance, rent
   paid, tax paid), applies the reader's own tags (hidden field "ov": "fingerprint:tag,..."), and adds them up. No tax
   is worked out here and no figure from the Budget is used. Nothing is uploaded or saved: every field is data-nosave,
   and the only output is the page and a CSV the reader downloads. Tags and years come from tools/bank_sifter.py. */
(function () {
  var T = TB.T, M = T.money, D = T.data(), C = TB.cgi, esc = TB.esc;
  var TAG = {}, ORDER = D.tags.map(function (t) { TAG[t.k] = t; return t.k; });

  var CR = [
    ["refund", /refund/i, /\b(it|itd|cpc|income ?tax|tax)\b|itdrefund|taxrefund|\bcbdt\b/i],
    ["int", /\binterest\b|\bint\b/i],
    ["div", /\bdividend|\bdiv\b|\bdvd\b/i],
    ["rent", /\brent(al)?\b/i],
    ["sal", /\bsalary\b|\bsal\b|payroll/i],
    ["cashin", /cash ?dep|\bcdm\b|\bbna\b|\bcash\b/i],
    ["big", /\bgift\b|\bloan\b/i]
  ];
  var DR = [
    ["taxpaid", /advance tax|self ?assessment|\bitns\b|challan|e-?pay ?tax|\boltas\b|income ?tax|\bitd\b/i],
    ["ins", /insurance|premium|\blic\b|mediclaim|\bpolicy\b|star health|niva bupa|care health|hdfc life|icici pru|sbi life|max life|tata aia|bajaj allianz/i],
    ["rentpaid", /\brent(al)?\b/i],
    ["cashout", /\batm\b|\batw\b|\bnwd\b|cash ?w(d|dl|drl|ith)|\bcash\b|ch(q|eque).{0,12}\bself\b|\bself\b.{0,8}(chq|cheque|wdl)/i]
  ];
  function auto(desc, side) {
    var L = side === "cr" ? CR : DR;
    for (var i = 0; i < L.length; i++) if (L[i][1].test(desc) && (!L[i][2] || L[i][2].test(desc))) return L[i][0];
    return "";
  }
  // A short fingerprint of a line, so the reader's tags survive re-reading and never land on another line.
  function fp(s) { var h = 5381; for (var i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0; return h.toString(36); }

  function findHead(rows) {
    for (var i = 0; i < Math.min(rows.length, 30); i++) {
      var r = rows[i].map(function (c) { return String(c || "").trim().toLowerCase(); });
      var hasDate = r.some(function (c) { return /date/.test(c); });
      var hasDesc = r.some(function (c) { return /narration|description|particulars|details|remarks/.test(c); });
      if (hasDate && hasDesc) return i;
    }
    return -1;
  }
  function guess(head) {
    var g = { date: -1, desc: -1, dr: -1, cr: -1, amt: -1, type: -1 };
    head.forEach(function (c, i) {
      c = String(c || "").trim().toLowerCase();
      if (/dr\s*\/\s*cr|cr\s*\/\s*dr|^type$|debit\s*\/\s*credit/.test(c)) { if (g.type < 0) g.type = i; return; }
      if (/date/.test(c)) { if (g.date < 0 || (/value/.test(head[g.date].toLowerCase()) && !/value/.test(c))) g.date = i; return; }
      if (/narration|description|particulars|details|remarks/.test(c)) { if (g.desc < 0) g.desc = i; return; }
      if (/balance/.test(c)) return;
      if (/withdraw|debit|\bdr\b|money out|paid out/.test(c)) { if (g.dr < 0) g.dr = i; return; }
      if (/deposit|credit|\bcr\b|money in/.test(c)) { if (g.cr < 0) g.cr = i; return; }
      if (/amount|\bamt\b/.test(c) && g.amt < 0) g.amt = i;
    });
    return g;
  }
  function pick(v, k, g) { var s = String(v["c_" + k] == null ? "" : v["c_" + k]); return s !== "" && isFinite(+s) ? +s : g[k]; }
  function yearSpan(y) {
    if (!y || y === "all") return null;
    var a = +y.slice(0, 4);
    return [C.day(a, 4, 1), C.day(a + 1, 3, 31)];
  }

  function calc(v) {
    var text = String(v.csv || "");
    if (!text.trim()) return { empty: true, emptySub: "Choose your statement CSV, paste it, or try the example." };
    if (/^%PDF/.test(text)) return { empty: true, emptySub: "That is a PDF. Download the statement as CSV or Excel from net banking instead." };
    var rows = C.csv(text).rows, hi = findHead(rows);
    if (hi < 0) hi = 0;   // no row we recognise: take the first as column names, and let the reader pick the columns
    var head = rows[hi], g = guess(head), m = {};
    ["date", "desc", "dr", "cr", "amt"].forEach(function (k) { m[k] = pick(v, k, g); });
    m.type = g.type;
    var useAmt = m.dr < 0 && m.cr < 0;
    if (m.desc < 0 || (useAmt && m.amt < 0)) return { empty: true, head: head, emptySub: "Pick the description column and the money in and out columns under “Check the columns”." };
    var ov = {};
    String(v.ov || "").split(",").forEach(function (p) { var q = p.split(":"); if (q[0]) ov[q[0]] = q[1] || ""; });
    var span = yearSpan(v.yr), lines = [], skipped = 0;
    for (var i = hi + 1; i < rows.length; i++) {
      var r = rows[i], desc = String(r[m.desc] == null ? "" : r[m.desc]).replace(/\s+/g, " ").trim();
      if (!desc || /^(opening|closing) balance|^total\b|^statement summary/i.test(desc)) continue;
      var dr = 0, cr = 0;
      if (useAmt) {
        var a = C.num(r[m.amt]) || 0, ty = m.type >= 0 ? String(r[m.type] || "").toLowerCase() : "";
        if (/^(dr|d|debit)\b/.test(ty)) dr = Math.abs(a); else if (/^(cr|c|credit)\b/.test(ty)) cr = Math.abs(a);
        else if (a < 0) dr = -a; else cr = a;
      } else {
        dr = Math.abs((m.dr >= 0 && C.num(r[m.dr])) || 0); cr = Math.abs((m.cr >= 0 && C.num(r[m.cr])) || 0);
      }
      if (!dr && !cr) continue;
      var d = m.date >= 0 ? C.date(r[m.date]) : null;
      if (span && (d == null || d < span[0] || d > span[1])) { skipped++; continue; }
      var side = cr ? "cr" : "dr", id = fp([r[m.date], desc, dr, cr].join("|")), tag = auto(desc, side);
      if (Object.prototype.hasOwnProperty.call(ov, id) && (ov[id] === "" || (TAG[ov[id]] && TAG[ov[id]].side === side))) tag = ov[id];
      lines.push({ id: id, d: d, raw: String(r[m.date] || ""), desc: desc, dr: dr, cr: cr, side: side, tag: tag, auto: tag === auto(desc, side) });
    }
    if (!lines.length) return { empty: true, head: head, emptySub: skipped ? "No lines fall in that tax year. Choose “All dates in the file” or another year." : "No lines with an amount were found. Check the money in and out columns." };

    var n = { lines: lines.length, skipped: skipped, tagged: 0, income: 0, ded: 0, explain: 0 }, cnt = {}, big = { cashin: 0 };
    ORDER.forEach(function (k) { n[k] = 0; cnt[k] = 0; });
    lines.forEach(function (l) {
      if (!l.tag) return;
      var amt = l.cr || l.dr;
      n[l.tag] += amt; cnt[l.tag]++; n.tagged++;
      var grp = TAG[l.tag].g;
      if (grp === "inc") n.income += amt; else if (grp === "ded") n.ded += amt; else if (l.tag !== "cashout" && grp === "exp") n.explain += amt;
      if (l.tag === "cashin" && amt > big.cashin) big.cashin = amt;
    });
    ORDER.forEach(function (k) { n[k] = Math.round(n[k] * 100) / 100; });
    n.income = Math.round(n.income * 100) / 100;

    var o = { n: n, head: head, map: m, lines: lines };
    o.verdict = n.income ? "Income to report from this statement: <em>" + M(n.income) + "</em>" : "No interest, dividends or rent found";
    o.sub = "From " + lines.length + " line" + (lines.length === 1 ? "" : "s") + (skipped ? " (" + skipped + " outside the tax year left out)" : "") +
      ". Tags are guesses: check them below, then match the totals with your AIS.";
    o.rows = ORDER.filter(function (k) { return n[k]; }).map(function (k) { return [TAG[k].say + " (" + cnt[k] + ")", n[k]]; });

    function li(k, extra) { return n[k] ? "<li>" + TAG[k].say + ": <b>" + M(n[k]) + "</b>" + (extra || "") + "</li>" : ""; }
    var h = "";
    var inc = li("int", " (savings interest may get a deduction)") + li("div") + li("rent", " (before the standard deduction for repairs)") + li("oth");
    if (inc) h += "<p><b>Income to report</b></p><ul class=\"bs-l\">" + inc + "</ul>";
    var ded = li("ins", " (life or health insurance)") + li("rentpaid", " (HRA or rent paid)");
    if (ded) h += "<p><b>Possible deductions</b>, mostly in the old regime; keep the receipts</p><ul class=\"bs-l\">" + ded + "</ul>";
    var ex = li("cashin", big.cashin ? "; largest single deposit " + M(big.cashin) : "") + li("big") + li("cashout");
    if (ex) h += "<p><b>Items you may be asked to explain</b>: not income in themselves; keep a note of where the money came from or went</p><ul class=\"bs-l\">" + ex + "</ul>";
    var info = li("taxpaid", ": claim it in your return") + li("refund", ": not income; any interest paid with it is") + li("sal", ": should match your Form 16");
    if (info) h += "<p><b>For your records</b></p><ul class=\"bs-l\">" + info + "</ul>";

    function opts(l) {
      return '<option value=""' + (l.tag ? "" : " selected") + ">Not tax-related</option>" + ORDER.filter(function (k) { return TAG[k].side === l.side; }).map(function (k) {
        return '<option value="' + k + '"' + (l.tag === k ? " selected" : "") + ">" + TAG[k].say + "</option>";
      }).join("");
    }
    function row(l) {
      return "<tr><td>" + esc(l.d != null ? C.nice(l.d) : l.raw) + "</td><td>" + esc(l.desc) + '</td><td class="n">' + (l.cr ? "+" + M(l.cr) : "−" + M(l.dr)) +
        '</td><td><select class="bs-tag" data-id="' + l.id + '" aria-label="Tag for this line">' + opts(l) + "</select>" + (l.auto ? "" : " <small>your tag</small>") + "</td></tr>";
    }
    var tagged = lines.filter(function (l) { return l.tag; }), CAP = 400;
    var head4 = "<tr><th>Date</th><th>Description</th><th>Amount</th><th>Tag</th></tr>";
    if (tagged.length) h += "<p><b>Tagged lines</b>: change any tag that is wrong" + (tagged.length > CAP ? " (first " + CAP + " shown; the CSV has all)" : "") +
      '</p><div class="bs-w"><table class="bs-t">' + head4 + tagged.slice(0, CAP).map(row).join("") + "</table></div>";
    var loose = lines.filter(function (l) { return !l.tag && l.cr; }).sort(function (a, b) { return b.cr - a.cr; }).slice(0, 15);
    if (loose.length) h += "<p><b>Money in that we did not tag</b>, largest first: tag any that is income, a gift or a loan</p><div class=\"bs-w\"><table class=\"bs-t\">" +
      head4 + loose.map(row).join("") + "</table></div>";
    o.html = h;
    o.csv = [["Date", "Description", "Money out", "Money in", "Tag"]].concat(lines.map(function (l) {
      return [l.d != null ? C.iso(l.d) : l.raw, l.desc, l.dr || "", l.cr || "", l.tag ? TAG[l.tag].say : ""];
    }));
    o.notes = ["Your statement was read in this browser only. Nothing was uploaded or saved; close the tab to clear it."];
    if (n.int) o.notes.push("Interest on deposits in other banks, and interest added to a deposit without being paid out, is not in this statement but is still income.");
    return o;
  }

  var shown = "";
  function render(r, v, ctx) {
    var f = document.getElementById("tf");
    // Column choices follow the file's own column names.
    var sig = r.head ? r.head.join("\u0001") : "";
    if (sig !== shown) {
      shown = sig;
      ["c_date", "c_desc", "c_dr", "c_cr", "c_amt"].forEach(function (id) {
        var s = document.getElementById(id); if (!s) return;
        var keep = s.value;
        while (s.options.length > 1) s.remove(1);
        (r.head || []).forEach(function (c, i) {
          var o = document.createElement("option"); o.value = String(i); o.textContent = String(c || "Column " + (i + 1)); s.appendChild(o);
        });
        s.value = r.head && +keep < r.head.length ? keep : "";
      });
    }
    if (r.map) ["date", "desc", "dr", "cr", "amt"].forEach(function (k) {
      var s = document.getElementById("c_" + k), lab = s && s.options[0];
      if (lab) lab.textContent = r.map[k] >= 0 && r.head[r.map[k]] != null ? "Found: " + r.head[r.map[k]] : "Find it for me";
    });
    if (!f || f.bsBound) return;
    f.bsBound = true;
    var out = document.getElementById("tout") || document;
    out.addEventListener("change", function (e) {
      var s = e.target;
      if (!s.classList || !s.classList.contains("bs-tag")) return;
      var ov = document.getElementById("ov"), map = {};
      String(ov.value || "").split(",").forEach(function (p) { var q = p.split(":"); if (q[0]) map[q[0]] = q[1] || ""; });
      map[s.getAttribute("data-id")] = s.value;
      ov.value = Object.keys(map).map(function (k) { return k + ":" + map[k]; }).join(",");
      ctx.update();
    });
    var inp = f.querySelector(".bs-in"), st = f.querySelector(".bs-st"), area = document.getElementById("csv");
    if (inp) inp.addEventListener("change", function () {
      var file = inp.files && inp.files[0]; if (!file) return;
      var rd = new FileReader();
      rd.onload = function () {
        area.value = String(rd.result || "");
        document.getElementById("ov").value = "";
        st.textContent = "Read " + file.name + " in this browser. Nothing was uploaded.";
        inp.value = "";
        ctx.update();
      };
      rd.onerror = function () { st.textContent = "We couldn’t read that file. Save it as CSV and try again."; };
      rd.readAsText(file);
    });
    var clr = f.querySelector(".bs-clear");
    if (clr) clr.addEventListener("click", function () {
      area.value = ""; document.getElementById("ov").value = ""; st.textContent = "Cleared.";
      ["c_date", "c_desc", "c_dr", "c_cr", "c_amt"].forEach(function (id) { var s = document.getElementById(id); if (s) s.value = ""; });
      ctx.update();
    });
  }

  TB.calc["bank-statement-tax-sifter"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "bank-statement-tax-sifter") TB.tool({ calc: calc, render: render });
})();
