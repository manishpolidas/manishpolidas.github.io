/* UPI turnover checker. The statement is read and its columns found by the bank statement sifter
   (TB.calc["bank-statement-tax-sifter"] in bank-sifter.js, with TB.cgi from cgi-core.js); this page guesses a tag for
   each credit (sale, family, loan, own transfer, refund, other) and the reader can change any (hidden field "tg",
   the sifter's fingerprint:tag list). Sales plus the cash and other sales entered make the turnover, which is set
   against the shared limits: TB.gstb.regLimit (gstb-lib.js, the GST registration checker's) and TB.auditRule
   (audit-rule.js, the presumptive scheme and tax audit, as the business limits meter calls it). No limit is typed
   here. Nothing is uploaded or saved. */
(function () {
  var T = TB.T, M = T.money, D = T.data() || {}, C = TB.cgi, G = TB.gstb, esc = TB.esc, R = Math.round;
  var UT = {}, ORDER = (D.ut || []).map(function (t) { UT[t.k] = t; return t.k; });
  var KINDS = ["goods", "svc", "mixed", "spec", "prof"];
  var pos = function (x) { return Math.max(0, +x || 0); };
  var r2 = function (x) { return R(x * 100) / 100; };

  function guess(l, me) {
    var d = l.desc.toLowerCase();
    for (var i = 0; i < me.length; i++) if (d.indexOf(me[i]) >= 0) return "own";
    if (/\bself\b|own a\/?c|\bsweep|\bfd\b.*(clos|matur)/.test(d)) return "own";
    if (/refund|reversal|reversed|\brev\b|cashback|chargeback/.test(d) || l.tag === "refund") return "refund";
    if (/\bloan\b|\bdisb/.test(d)) return "loan";
    if (l.tag === "int" || l.tag === "div" || l.tag === "sal") return "other";
    if (/settle|razorpay|cashfree|\bpayu\b|ccavenue|instamojo|bharatpe|\bpos\b|\bqr\b|merchant|\bmdr\b/.test(d)) return "sale";
    if (/\bgift\b|family/.test(d)) return "family";
    return "";
  }

  function calc(v) {
    var text = String(v.csv || "");
    if (!text.trim()) return { empty: true, emptySub: "Choose your statement CSV, paste it, or try the example." };
    var s = TB.calc["bank-statement-tax-sifter"]({ csv: v.csv, yr: v.yr, c_date: v.c_date, c_desc: v.c_desc, c_dr: v.c_dr, c_cr: v.c_cr, c_amt: v.c_amt, ov: "" });
    if (s.empty) return { empty: true, head: s.head, emptySub: s.emptySub };
    var ov = {};
    String(v.tg || "").split(",").forEach(function (p) { var q = p.split(":"); if (q[0]) ov[q[0]] = q[1] || ""; });
    var me = String(v.me || "").split(",").map(function (x) { return x.trim().toLowerCase(); }).filter(Boolean);
    var cr = s.lines.filter(function (l) { return l.cr; }), sum = {}, cnt = {};
    ORDER.forEach(function (k) { sum[k] = 0; cnt[k] = 0; });
    var un = 0, unN = 0;
    cr.forEach(function (l) {
      var g = guess(l, me), mine = Object.prototype.hasOwnProperty.call(ov, l.id) && (ov[l.id] === "" || UT[ov[l.id]]);
      l.ut = mine ? ov[l.id] : g; l.mine = mine && l.ut !== g;
      if (l.ut) { sum[l.ut] += l.cr; cnt[l.ut]++; } else { un += l.cr; unN++; }
    });
    ORDER.forEach(function (k) { sum[k] = r2(sum[k]); });
    un = r2(un);

    var K = KINDS.indexOf(v.kind) >= 0 ? v.kind : "goods", prof = K === "spec" || K === "prof";
    var cash = pos(v.cash), more = pos(v.more), turn = r2(sum.sale + cash + more), ifAll = r2(turn + un);
    var A = TB.auditRule({ kind: prof ? "prof" : "biz", turnover: turn, cash: cash, listed: K === "spec" });
    var GL = G.regLimit(K === "goods" ? "goods" : K === "mixed" ? "both" : "services", v.state);
    var L = [{ name: "GST registration (CGST Act section 22)", lim: GL.limit }];
    if (K !== "prof") L.push({ name: "Presumptive scheme (section 58)", lim: A.plim });
    L.push({ name: "Tax audit (section 63)", lim: A.lim });
    function st(x, f) { return f > x.lim ? "Over the limit" : f > 0.9 * x.lim ? "Close: within 10%" : "Within"; }
    var over = 0, near = 0, flip = [];
    var lrows = L.map(function (x) {
      var a = st(x, turn), b = st(x, ifAll);
      if (a === "Over the limit") over++; else if (a !== "Within") near++;
      if (unN && a !== "Over the limit" && b === "Over the limit") flip.push(x.name);
      return [x.name, x.lim, R(turn / x.lim * 100) + "%", a];
    });

    var n = { credits: cr.length, sale: sum.sale, cash: cash, more: more, turnover: turn, untagged: un, untaggedN: unN, ifAll: ifAll, over: over, gst: GL.limit };
    ORDER.forEach(function (k) { if (k !== "sale") n[k] = sum[k]; });
    var o = { n: n, head: s.head, map: s.map };
    o.verdict = "Business turnover: <em>" + M(turn) + "</em>" + (over ? ", over " + over + " limit" + (over === 1 ? "" : "s") : near ? ", close to a limit" : "");
    o.sub = cnt.sale + " credit" + (cnt.sale === 1 ? "" : "s") + " tagged as sales out of " + cr.length + (unN ? "; " + unN + " untagged (" + M(un) + "): tag them below" : "; every credit is tagged") + ".";
    o.rows = [["Sales in this statement", sum.sale]];
    if (cash) o.rows.push(["Cash sales not in the statement", cash]);
    if (more) o.rows.push(["Sales in other accounts or apps", more]);
    o.rows.push(["Business turnover", turn]);
    ORDER.forEach(function (k) { if (k !== "sale" && sum[k]) o.rows.push([UT[k].say + " (not turnover)", sum[k]]); });
    if (unN) o.rows.push(["Untagged credits", un], ["Turnover if every untagged credit were a sale", ifAll]);
    o.table = { head: ["Limit", "Limit for you", "Used", "Your turnover"], rows: lrows, cls: "ut-t" };

    var h = "";
    if (flip.length) h += "<p><b>Watch the untagged credits</b>: if they are all sales, your turnover goes over the " + flip.join(" and the ") + " limit.</p>";
    if (!v.state) h += "<p class=\"small\">Pick your state: the GST limit shown is the general one, and some states have a lower limit.</p>";
    var keep = ORDER.filter(function (k) { return cnt[k]; }).map(function (k) { return "<li><b>" + UT[k].say + "</b> (" + cnt[k] + ", " + M(sum[k]) + "): " + UT[k].keep + "</li>"; });
    if (keep.length) h += "<p><b>Evidence to keep</b></p><ul class=\"ut-l\">" + keep.join("") + "</ul>";
    function opts(l) {
      return '<option value=""' + (l.ut ? "" : " selected") + ">Not tagged</option>" + ORDER.map(function (k) {
        return '<option value="' + k + '"' + (l.ut === k ? " selected" : "") + ">" + UT[k].say + "</option>";
      }).join("");
    }
    function row(l) {
      return "<tr><td>" + esc(l.d != null ? C.nice(l.d) : l.raw) + "</td><td>" + esc(l.desc) + '</td><td class="n">' + M(l.cr) +
        '</td><td><select class="ut-tag" data-id="' + l.id + '" aria-label="What is this credit?">' + opts(l) + "</select>" + (l.mine ? " <small>your tag</small>" : "") + "</td></tr>";
    }
    var hd = "<tr><th>Date</th><th>Description</th><th>Amount</th><th>What it is</th></tr>";
    var loose = cr.filter(function (l) { return !l.ut; }).sort(function (a, b) { return b.cr - a.cr; }).slice(0, 15);
    if (loose.length) h += "<p><b>Untagged credits</b>, largest first: tag each one</p><div class=\"ut-w\"><table class=\"ut-t\">" + hd + loose.map(row).join("") + "</table></div>";
    var tagged = cr.filter(function (l) { return l.ut; });
    if (tagged.length) h += "<p><b>Tagged credits</b>: change any that is wrong" + (tagged.length > 300 ? " (first 300 shown; the CSV has all)" : "") + "</p><div class=\"ut-w\"><table class=\"ut-t\">" + hd + tagged.slice(0, 300).map(row).join("") + "</table></div>";
    o.html = h;
    o.csv = [["Date", "Description", "Amount", "Tag"]].concat(cr.map(function (l) { return [l.d != null ? C.iso(l.d) : l.raw, l.desc, l.cr, l.ut ? UT[l.ut].say : "Not tagged"]; }));
    var steps = [];
    if (unN) steps.push("Tag the " + unN + " untagged credit" + (unN === 1 ? "" : "s") + ", largest first.");
    if (over) steps.push("Over a limit: check what it means for you with the business limits meter and the GST registration checker.");
    steps.push("Keep the evidence listed for family money, loans, own transfers and refunds with this year’s papers.");
    o.next = '<div class="nx"><p><b>Next steps</b></p><ul class="ut-l">' + steps.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
    o.notes = ["Your statement was read in this browser only. Nothing was uploaded or saved; close the tab to clear it.",
      "The limits are those of the GST registration checker and the business limits meter for the work and state you picked."];
    o.share = "I checked how much of my UPI and bank money in is business turnover.";
    return o;
  }

  var shown = "";
  function render(r, v, ctx) {
    var f = document.getElementById("tf"), sig = r.head ? r.head.join("\u0001") : "";
    if (sig !== shown) {
      shown = sig;
      ["c_date", "c_desc", "c_dr", "c_cr", "c_amt"].forEach(function (id) {
        var s = document.getElementById(id); if (!s) return;
        var keep = s.value;
        while (s.options.length > 1) s.remove(1);
        (r.head || []).forEach(function (c, i) { var o = document.createElement("option"); o.value = String(i); o.textContent = String(c || "Column " + (i + 1)); s.appendChild(o); });
        s.value = r.head && +keep < r.head.length ? keep : "";
      });
    }
    if (r.map) ["date", "desc", "dr", "cr", "amt"].forEach(function (k) {
      var s = document.getElementById("c_" + k), lab = s && s.options[0];
      if (lab) lab.textContent = r.map[k] >= 0 && r.head[r.map[k]] != null ? "Found: " + r.head[r.map[k]] : "Find it for me";
    });
    if (!f || f.utBound) return;
    f.utBound = true;
    var tg = document.getElementById("tg"), area = document.getElementById("csv");
    (document.getElementById("tout") || document).addEventListener("change", function (e) {
      var s = e.target;
      if (!s.classList || !s.classList.contains("ut-tag")) return;
      var map = {};
      String(tg.value || "").split(",").forEach(function (p) { var q = p.split(":"); if (q[0]) map[q[0]] = q[1] || ""; });
      map[s.getAttribute("data-id")] = s.value;
      tg.value = Object.keys(map).map(function (k) { return k + ":" + map[k]; }).join(",");
      ctx.update();
    });
    var inp = f.querySelector(".ut-in"), st = f.querySelector(".ut-st");
    if (inp) inp.addEventListener("change", function () {
      var file = inp.files && inp.files[0]; if (!file) return;
      var rd = new FileReader();
      rd.onload = function () { area.value = String(rd.result || ""); tg.value = ""; st.textContent = "Read " + file.name + " in this browser. Nothing was uploaded."; inp.value = ""; ctx.update(); };
      rd.onerror = function () { st.textContent = "We couldn’t read that file. Save it as CSV and try again."; };
      rd.readAsText(file);
    });
    var clr = f.querySelector(".ut-clear");
    if (clr) clr.addEventListener("click", function () {
      area.value = ""; tg.value = ""; st.textContent = "Cleared.";
      ["c_date", "c_desc", "c_dr", "c_cr", "c_amt"].forEach(function (id) { var s = document.getElementById(id); if (s) s.value = ""; });
      ctx.update();
    });
  }

  TB.calc["upi-turnover-checker"] = calc;
  TB.tool({ calc: calc, render: render });
})();
