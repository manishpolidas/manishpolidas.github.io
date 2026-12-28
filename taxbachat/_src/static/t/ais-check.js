/* AIS and Form 26AS matcher. The file is read in the browser (pdf.js, vendored, loaded only when a PDF is picked); the text is sorted by
   TB.ais.parse (ais-parse.js) and set against the plan by TB.ais.compare. Nothing is uploaded. The file and its password are held in memory
   only until it opens; figures are kept only if the person presses "Keep these figures". */
(function () {
  var T = TB.T, D = TB.doc, A = TB.ais, money = T.money;
  var SRC = (document.currentScript && document.currentScript.src) || "";
  var BASE = SRC ? SRC.replace(/t\/ais-check\.js.*$/, "") : "/taxbachat/assets/";
  var KEEP = "tb-ais-keep";
  var esc = TB.esc || function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var L = ["", "Low", "Medium", "High"];
  // Limits that keep the page responsive: a statement is a few hundred KB at most. Longer text is refused with a message; long lists are cut on screen.
  var MAXTXT = 3 * 1024 * 1024, MAXPDF = 30 * 1024 * 1024, MAXPAGES = 80, ROWCAP = 500;
  var HELD = [], SHOWALL = false;   // every deductor the reader found (kept in memory only), and whether the person asked to see them all
  var rowText = function (r) { return [r.tan, r.name, r.sec, r.paid, r.tds].join("  "); };
  var mb = function (n) { return (n / 1048576).toFixed(n < 10485760 ? 1 : 0) + " MB"; };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var pct = function (x) { return T.pct ? T.pct(x, 0) : Math.round(x * 100) + "%"; };

  // plan and AIS figures as the form holds them
  function figures(v) {
    var g = v._given || {};
    return {
      p: { sal: v.p_sal, int: v.p_int, div: v.p_div, rent: v.p_rent, cg: v.p_cg, oth: v.p_oth, tds: v.t_claim, given: { tds: !!g.t_claim } },
      a: { sal: v.a_sal, int: v.a_int, div: v.a_div, rent: v.a_rent, biz: v.a_biz, sale: v.a_sale, tds: v.a_tds, tcs: v.a_tcs,
        cash: v.x_cash, prop: v.x_prop, card: v.x_card, forex: v.x_forex, invest: v.x_inv, vda: v.a_vda, refund: v.a_refund }
    };
  }

  function taxOn(v, sal, int, div, rent, oth) {
    var rg = v.regime === "old" ? "old" : "new";
    var o = { regime: rg, age: v.age || 0, salary: sal, other: int + oth, div: div, hp: rent * 0.7 };
    if (rg === "old") o.dedOld = v.d_ded || 0;
    return TB.tax.compute(o);
  }

  // ---- BEGIN round-103 G25: the first question (v.kind). It picks which boxes show and trims the words of the answer; the
  // findings, levels and figures (r.n) are the same whatever it says. English pages only: the others never pass this gate.
  var EN = !TB.lang || TB.lang === "en";
  var KIND = {
    sal: ["p_sal", "a_sal", 0, "the salary your AIS shows"], int: ["p_int", "a_int", 1, "the interest your AIS shows"],
    div: ["p_div", "a_div", 2, "the dividends your AIS shows"], rent: ["p_rent", "a_rent", 3, "the rent your AIS shows"],
    fee: ["p_oth", "a_biz", 4, "the fees or commission your AIS shows"], sale: ["p_cg", "a_sale", 5, "the sale value your AIS shows"],
    tds: ["t_claim", "a_tds", 6, "the TDS your AIS or Form 26AS shows"]
  };
  // The kind picked, when no box outside it holds a figure that the answer uses; else null and the usual full answer.
  function only1(v) {
    var k = EN && KIND[v.kind];
    if (!k) return null;
    return Object.keys(v).some(function (id) { return /^(p_|a_|x_|t_claim$)/.test(id) && +v[id] > 0 && id !== k[0] && id !== k[1]; }) || String(v.ded || "").trim() ? null : k;
  }
  function typed(el) {
    if (el.classList.contains("seg")) { var d = el.querySelector("[data-default]") || el.querySelector("button"); return !!d && d.getAttribute("aria-pressed") !== "true"; }
    return el.type !== "file" && el.type !== "password" && el.value !== el.defaultValue;
  }
  function holds(d) { return [].some.call(d.querySelectorAll("input,textarea,select,.seg[data-seg]"), typed); }
  function paint(r, v, ctx) {
    if (!EN) return;
    var one = v.kind !== "all", form = ctx.form;
    form.classList.toggle("ais-one", one);
    form.querySelectorAll(".ai-if").forEach(function (d) { d.classList.toggle("on", !one || d.getAttribute("data-if").split("|").indexOf(v.kind) >= 0 || holds(d)); });
    // The two folds that hold single boxes open without their heading; back in the full view they shut again unless in use.
    form.querySelectorAll(".ai-fold").forEach(function (d) {
      if (one) { if (!d.open) { d.open = true; d.setAttribute("data-by", "1"); } }
      else if (d.getAttribute("data-by")) { d.removeAttribute("data-by"); if (!holds(d)) d.open = false; }
    });
    var lg = [].filter.call(form.querySelectorAll("legend"), function (l) { return /^(2\. )?What you plan to report$/.test(l.textContent); })[0];
    if (lg) lg.textContent = (one ? "" : "2. ") + "What you plan to report";
  }
  function pickKind(form, k) { form.querySelectorAll('.seg[data-seg="kind"] button').forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-v") === k)); }); }
  // ---- END round-103 G25

  TB.tool({
    render: paint,   // round-103 G25
    calc: function (v) {
      var K1 = only1(v);   // round-103 G25
      var f = figures(v), p = f.p, ai = f.a;
      var heads = ["sal", "int", "div", "rent", "biz", "sale", "tds", "tcs", "cash", "prop", "card", "forex", "invest", "vda", "refund"];
      var ded = D.parseRows(v.ded || "");
      var all = Math.max(ded.length, HELD.length), dedAll = HELD.length > ded.length ? HELD : ded;
      if (ded.length > ROWCAP && !SHOWALL) ded = ded.slice(0, ROWCAP);
      if (!heads.some(function (k) { return (+ai[k] || 0) > 0; }) && !ded.length)
        return { empty: true, emptySub: K1 ? "Enter " + K1[3] + ", and what you plan to " + (v.kind === "tds" ? "claim" : "report") + ". Type 0 if you plan none." : "Choose your AIS or Form 26AS file, or try the sample." };
      var r = A.compare(p, ai, money, pct), F = r.findings, n = r.n;
      if (K1 && (v._given || {})[K1[0]]) r.haveAny = true;   // round-103 G25: "0" typed for the one kind picked means none planned
      var K = ["", "low", "med", "high"], lv = {};
      ["h_sal", "h_int", "h_div", "h_rent", "h_biz", "sale", "tds", "tcs", "hv", "forex", "below", "refund", "vda"].forEach(function (k) { lv["l_" + k] = 0; });
      F.forEach(function (x) { lv["l_" + x.id] = x.lvl; });

      // Tax the gaps would bring: the plan, then the plan with each head raised to what the AIS shows.
      var m = function (x, y) { return Math.max(+x || 0, +y || 0); };
      var t0 = taxOn(v, +p.sal || 0, +p.int || 0, +p.div || 0, +p.rent || 0, +p.oth || 0);
      var t1 = taxOn(v, m(p.sal, ai.sal), m(p.int, ai.int), m(p.div, ai.div), m(p.rent, ai.rent), m(p.oth, ai.biz));
      var extra = Math.max(0, t1.total - t0.total);
      var aisInc = (+ai.sal || 0) + (+ai.int || 0) + (+ai.div || 0) + (+ai.rent || 0) + (+ai.biz || 0);
      var planInc = (+p.sal || 0) + (+p.int || 0) + (+p.div || 0) + (+p.rent || 0) + (+p.oth || 0);
      var tdsNet = (+ai.tds || 0) + (+ai.tcs || 0);

      // round-95 F33: what each gap could cost. A head of income: the plan again with only that head raised to the AIS figure. TDS: the
      // amount not matched. Findings of the same level go biggest first; levels and counts are unchanged.
      var H = { h_sal: ["sal", "sal"], h_int: ["int", "int"], h_div: ["div", "div"], h_rent: ["rent", "rent"], h_biz: ["oth", "biz"] };
      F.forEach(function (x, i) {
        var h = H[x.id], q = {};
        x.i = i; x.eff = 0;
        if (h) {
          ["sal", "int", "div", "rent", "oth"].forEach(function (k) { q[k] = k === h[0] ? m(p[k], ai[h[1]]) : +p[k] || 0; });
          x.eff = Math.max(0, taxOn(v, q.sal, q.int, q.div, q.rent, q.oth).total - t0.total);
        } else if (x.id === "tds" && p.given.tds) x.eff = Math.abs((+ai.tds || 0) - (+p.tds || 0));
      });
      F.sort(function (x, y) { return y.lvl - x.lvl || y.eff - x.eff || x.i - y.i; });
      var top = r.haveAny && F.length && F[0].lvl >= 2 ? F[0] : null, counts = n.high + " High, " + n.med + " Medium, " + n.low + " Low";

      var verdict = !r.haveAny ? "Enter what you plan to report"
        : top ? "<em>" + esc(top.title) + "</em>"
        : F.length ? "<em>No mismatch</em>, " + n.low + " note" + (n.low === 1 ? "" : "s")
        : "<em>No mismatch</em> found";
      var sub = !r.haveAny ? "Type your planned figures in step 2 to see the gaps against what the department holds."
        : extra > 0 ? "Adding the income the AIS shows beyond your plan would raise your tax by about " + money(extra) + " (before capital gains), on top of the " + money(t0.total) + " on your plan."
        : "On salary, interest, dividends, rent and fees your plan covers what the AIS shows. Check the notes below.";

      var rowsT = [["Salary", p.sal, ai.sal], ["Interest", p.int, ai.int], ["Dividends", p.div, ai.div], ["Rent received", p.rent, ai.rent],
        ["Fees, commission, other", p.oth, ai.biz]].map(function (x) {
        var pl = +x[1] || 0, ac = +x[2] || 0;
        return [x[0], pl || "—", ac || "—", ac > pl ? ac - pl : "—"];
      });
      rowsT.push(["Sale of shares and units (value, not gain)", +p.cg || "—", +ai.sale || "—", "—"]);
      rowsT.push(["TDS", +p.tds || "—", +ai.tds || "—", (+ai.tds || 0) > (+p.tds || 0) ? ai.tds - (+p.tds || 0) : "—"]);

      // ---- BEGIN round-103 G25: with one kind filled in, the tax on it alone would mislead, so it is left out
      if (K1) {
        rowsT = [rowsT[K1[2]]];
        sub = !r.haveAny ? "Enter what you plan to " + (v.kind === "tds" ? "claim" : "report") + ". Type 0 if you plan none."
          : top ? (KIND[v.kind][2] < 5 ? "The extra tax depends on your other income. To see it, pick “Not sure: check it all” and add your salary." : "")
          : v.kind === "sale" ? "The sale value is not your gain, so the two need not match. See the note below." : "Your figure is close to what the statement shows, or higher. This page checks only the one thing you picked.";
      }
      // ---- END round-103 G25
      var fh = F.map(function (x) {
        return '<div class="ais-f ais-' + x.lvl + '"><p><span class="ais-l">' + L[x.lvl] + "</span><b>" + esc(x.title) + "</b></p><p>" + esc(x.why) + "</p>" +
          (x.eff > 0 && r.haveAny && (!K1 || x.id === "tds") ? "<p>" + (x.id === "tds" ? "Tax credit at stake: " : "Extra tax if you add it: about ") + money(x.eff) + "</p>" : "") +
          (x.next ? "<p><b>Next:</b> " + esc(x.next) + "</p>" : "") + "</div>";
      }).join("") || '<div class="ais-f ais-1"><p><b>Nothing to fix in what you entered.</b> That covers only the lines read from your file.</p></div>';

      var more = all > ded.length ? '<p class="small">Showing the first ' + ded.length + ' of ' + all + ' deductors. The totals above use all of them. <button type="button" class="lnk ais-showall">Show all ' + all + '</button></p>' : "";
      var dh = ded.length ? '<h3 class="small">Deductors found</h3>' + more + '<table class="ais-ded"><thead><tr><th>Deductor</th><th>TAN</th><th>Section</th><th class="r">Paid</th><th class="r">TDS</th></tr></thead><tbody>' +
        ded.map(function (d) { return "<tr><td>" + esc(d.name || "") + "</td><td>" + esc(d.tan || "") + "</td><td>" + esc(d.sec || "") + '</td><td class="r">' + money(d.paid) + '</td><td class="r">' + money(d.tds) + "</td></tr>"; }).join("") +
        "</tbody></table>" : "";
      var nx = '<div class="doc-box"><b>Next</b><ul class="doc-next"><li>Set the deductors against Form 16 and Form 26AS: ' + a("tds-reconciliation", "TDS reconciliation") + ".</li>" +
        "<li>Work out your tax with the figures: " + a("form-16-reader", "Form 16 reader") + " and the " + a("old-vs-new", "old vs new regime calculator") + ".</li>" +
        "<li>Before you file: " + a("tax-notice-risk-checker", "tax notice risk checker") + " and the " + a("check-ais-and-form-26as", "guide to checking AIS and Form 26AS") + ".</li></ul></div>";

      var csv = [["Level", "Mismatch", "Why", "Next step"]].concat(F.map(function (x) { return [L[x.lvl], x.title, x.why, x.next]; }));
      csv.push([], ["Head", "You plan to report", "AIS or 26AS", "Gap"]);
      rowsT.forEach(function (x) { csv.push(x); });
      csv.push([], ["TAN", "Deductor", "Section", "Paid", "TDS"]);
      dedAll.forEach(function (d) { csv.push([d.tan || "", d.name || "", d.sec || "", d.paid, d.tds]); });
      if (!K1) csv.push([], ["Tax on your plan", t0.total], ["Tax with AIS income added", t1.total], ["Extra tax", extra]);

      return {
        verdict: verdict, sub: top ? "<b>Do this first:</b> " + esc(top.next) : sub, hint: top ? sub : "",
        rows: (top ? [["Mismatches", counts]] : []).concat(K1 ? [["In the statement", +v[K1[1]] || 0], [v.kind === "tds" ? "You plan to claim" : "You plan to report", +v[K1[0]] || 0]] : [["Income in the AIS (salary, interest, dividends, rent, fees)", aisInc], ["Income you plan to report (same heads)", planInc],
          ["TDS and TCS in the statement", tdsNet], ["Tax on your plan", t0.total], ["Tax if the AIS income is added", t1.total], ["Extra tax from the gaps", extra]]),
        table: { head: ["Head", "You plan", "AIS or 26AS", "AIS is higher by"], rows: rowsT },
        html: "<h3 class=\"small\">Mismatches, most serious first</h3>" + fh + dh,
        next: nx,
        notes: K1 ? ["This looks at one kind of entry, from the figures you typed. Check them against your AIS."] : ["The tax figures use the same tax engine as the rest of the site, on salary, interest, dividends, rent (after 30%) and fees, in the " + (v.regime === "old" ? "old" : "new") +
          " regime. They leave out capital gains and, in the new regime, deductions.",
          "A reading of a PDF can miss or misread a line. Check each figure against your file, and change any that is wrong in step 3."],
        n: Object.assign({ total: F.length, high: n.high, med: n.med, low: n.low, extraTax: extra, aisIncome: aisInc, planIncome: planInc, tds: +ai.tds || 0, tcs: +ai.tcs || 0, deductors: ded.length }, lv),
        text: "AIS match: " + n.high + " High, " + n.med + " Medium, " + n.low + " Low.\n" + F.map(function (x) { return L[x.lvl] + ": " + x.title; }).join("\n"),
        share: "Match your AIS and Form 26AS with your return in your browser, with nothing uploaded.",
        csv: csv
      };
    },

    init: function (ctx) {
      if (EN && document.getElementById("tlinknote")) pickKind(ctx.form, "all");   // round-103 G25: figures from a link show as they always did
      var form = ctx.form, q = function (s) { return form.querySelector(s); };
      var status = q(".doc-status"), input = q(".doc-input"), pwrow = q(".doc-pwrow"), pw = q(".doc-pw"), pending = null, setting = false;
      var say = function (html, bad) { status.className = "doc-status" + (bad ? " bad" : ""); status.innerHTML = html; };
      var fire = function () { form.dispatchEvent(new Event("input", { bubbles: true })); };
      var setVal = function (id, val) { var el = form.querySelector("#" + id); if (el) el.value = val ? (+val).toLocaleString("en-IN") : ""; };
      var setSeg = function (name, v) { var b = form.querySelector('.seg[data-seg="' + name + '"] button[data-v="' + v + '"]'); if (b) b.click(); };

      var lib = null;
      function loadPdfJs() {
        if (!lib) lib = import(BASE + "vendor/pdfjs/pdf.min.mjs").then(function (m) {
          m.GlobalWorkerOptions.workerSrc = BASE + "vendor/pdfjs/pdf.worker.min.mjs";
          return m;
        });
        return lib;
      }
      function pdfText(bytes, password) {
        return loadPdfJs().then(function (pdfjs) {
          return pdfjs.getDocument({ data: bytes, password: password || undefined, isEvalSupported: false, disableFontFace: true, verbosity: 0 }).promise;
        }).then(function (doc) {
          var n = Math.min(doc.numPages, MAXPAGES), out = [], chain = Promise.resolve();
          for (var p = 1; p <= n; p++) (function (p) {
            chain = chain.then(function () { return doc.getPage(p); }).then(function (pg) { return pg.getTextContent(); })
              .then(function (c) { out.push(D.linesFromItems(c.content ? c.content.items : c.items).join("\n")); });
          })(p);
          return chain.then(function () { try { doc.destroy(); } catch (e) {} return { text: out.join("\n"), pages: n, total: doc.numPages }; });
        });
      }

      function apply(res, label, skipped) {
        setting = true;
        HELD = res.rows; SHOWALL = false;
        var c = res.cat;
        setVal("a_sal", c.salary); setVal("a_int", c.interest); setVal("a_div", c.dividend); setVal("a_rent", c.rent); setVal("a_biz", c.business);
        setVal("a_sale", c.sale); setVal("a_tds", res.tds); setVal("a_tcs", res.tcs);
        setVal("x_cash", c.cashdep); setVal("x_prop", c.property); setVal("x_card", c.card); setVal("x_forex", c.forex); setVal("x_inv", c.invest);
        setVal("a_vda", c.vda); setVal("a_refund", c.refund);
        var ta = q("#ded");
        if (ta) ta.value = res.rows.slice(0, ROWCAP).map(rowText).join("\n");
        setting = false;
        // The rarer heads are folded in step 2: show them when the file holds one, so the plan for it can be typed.
        var od = q("#p_rent") && q("#p_rent").closest("details");
        if (od && (c.rent || c.business || c.sale)) od.open = true;
        fire();
        var m = "<b>Read " + res.used + " line" + (res.used === 1 ? "" : "s") + "</b> from " + esc(label) + ", with " + res.rows.length + " deductor" + (res.rows.length === 1 ? "" : "s") + ". ";
        if (res.pan) m += "PAN shown as " + esc(res.pan) + ". ";
        if (res.year) m += "Year: " + esc(res.year) + ". ";
        if (res.rows.length > ROWCAP) m += "Only the first " + ROWCAP + " deductors are listed on screen; the totals use all " + res.rows.length + ". ";
        if (skipped) m += "<b>Only the first " + MAXPAGES + " of " + skipped + " pages were read</b>, so the totals may be too low. Download the CSV or JSON from the portal, or paste the text of the later pages. ";
        if (res.repeated) m += "<b>The same text appeared twice</b>, so one copy was used. ";
        m += "Look over the figures in step 3 and change any that is wrong. Where a summary and its detail both appear, the larger is kept.";
        say(m, !!skipped);
      }
      // A paste that cannot be read must not leave the last reading on screen as if it were this one.
      function clearRead() {
        setting = true; HELD = []; SHOWALL = false;
        ["a_sal", "a_int", "a_div", "a_rent", "a_biz", "a_sale", "a_tds", "a_tcs", "x_cash", "x_prop", "x_card", "x_forex", "x_inv", "a_vda", "a_refund", "ded"].forEach(function (id) { var el = form.querySelector("#" + id); if (el) el.value = ""; });
        setting = false; fire();
      }
      function fromText(text, label, skipped) {
        if (text.length > MAXTXT) { say("<b>That text is too large to read here</b> (" + mb(text.length) + "; the limit is " + mb(MAXTXT) + "). An AIS or Form 26AS is far smaller: check that you chose the right file, or paste only the part you need.", true); clearRead(); return null; }
        // A Form 16 holds salary lines too, and would be read as an AIS with wrong figures.
        if (/certificate under section 203|\bform\s*(?:no\.?\s*)?(?:16|130)\b/i.test(text) && !/annual information statement|\bAIS\b|26AS|form\s*(?:no\.?\s*)?168\b|taxpayer information summary/i.test(text)) {
          say("<b>This looks like a Form 16, not an AIS or Form 26AS.</b> Reading it here would give wrong figures. Use the " + a("form-16-reader", "Form 16 reader") + " for it, and download the AIS or Form 26AS from the e-filing portal for this page. If it really is an AIS, paste its text below.", true);
          clearRead(); return null;
        }
        var res = A.parse(text);
        if (res.used < 1) {
          say("<b>No AIS or Form 26AS lines found in this text.</b> It may not be one, or the columns may have scrambled. Paste the text, or type the figures in step 3. The figures from your earlier reading were cleared.", true);
          clearRead(); return null;
        }
        apply(res, label, skipped);
        return res;
      }
      function open(buf, name, password) {
        say("Reading " + esc(name) + " on this device…");
        pwrow.hidden = true;
        pdfText(new Uint8Array(buf.slice(0)), password).then(function (r) {
          if (r.text.replace(/\s/g, "").length < 40) {
            say("<b>This PDF has no text to read.</b> It looks like a scan or a photo, and reading pictures of text isn’t possible here without sending the file to a service, which this page never does. Download the CSV or JSON from the portal, or type the figures in step 3.", true);
            return;
          }
          pending = null; pw.value = "";
          fromText(r.text, name, r.total > r.pages ? r.total : 0);
        }).catch(function (e) {
          var nm = e && e.name;
          if (nm === "PasswordException") {
            pending = { buf: buf, name: name };
            pwrow.hidden = false; pw.value = ""; pw.focus();
            say(e.code === 2 ? "<b>That password didn’t open it.</b> Try again." : "<b>This PDF is password-protected.</b> Enter its password. It is used only here, on this device, and is not kept.", e.code === 2);
          } else if (nm === "InvalidPDFException" || nm === "FormatError") {
            say("<b>This doesn’t look like a PDF we can open.</b> Choose the file you downloaded, or paste its text below.", true);
          } else if (e && /import|fetch|Failed|load/i.test(String(e.message || e))) {
            say("<b>The PDF reader didn’t load.</b> Check your connection and try again, or paste the text below.", true);
          } else {
            say("<b>Couldn’t read this PDF.</b> Try the CSV or JSON, paste its text below, or type the figures.", true);
          }
        });
      }
      function readFile(f) {
        var isPdf = /\.pdf$/i.test(f.name) || f.type === "application/pdf";
        if (f.size > (isPdf ? MAXPDF : MAXTXT)) {
          say("<b>That file is too large to read here</b> (" + mb(f.size) + "; the limit is " + mb(isPdf ? MAXPDF : MAXTXT) + "). An AIS or Form 26AS is far smaller: check that you chose the right file.", true);
          input.value = ""; return;
        }
        var rd = new FileReader();
        rd.onerror = function () { say("<b>Couldn’t open that file.</b>", true); };
        if (isPdf) { rd.onload = function () { open(rd.result, f.name, ""); input.value = ""; }; rd.readAsArrayBuffer(f); return; }
        rd.onload = function () {
          var t = String(rd.result || ""), txt = t;
          input.value = "";
          if (/\.json$/i.test(f.name) || /^\s*[\[{]/.test(t)) {
            try { txt = A.flatten(JSON.parse(t)); } catch (e) { say("<b>This JSON file couldn’t be read.</b> It may be protected or not a plain JSON file. Paste the text from the PDF instead.", true); return; }
          } else if (/\.csv$/i.test(f.name)) txt = A.fromCsv(t);
          fromText(txt, f.name);
        };
        rd.readAsText(f);
      }
      input.addEventListener("change", function () { var f = input.files && input.files[0]; if (f) readFile(f); });
      var go = function () { if (pending) open(pending.buf, pending.name, pw.value); };
      q(".doc-pwgo").addEventListener("click", go);
      pw.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go(); } });
      var ta0 = q("#ded");
      if (ta0) ta0.addEventListener("input", function () { if (!setting) { HELD = []; SHOWALL = false; } });
      document.addEventListener("click", function (e) {
        if (!e.target.closest || !e.target.closest(".ais-showall")) return;
        SHOWALL = true;
        if (ta0 && HELD.length) { setting = true; ta0.value = HELD.map(rowText).join("\n"); setting = false; }
        fire();
      });
      q(".doc-read").addEventListener("click", function () { var t = q(".doc-text").value; if (t.trim()) fromText(t, "the text you pasted"); else say("Paste the text first.", true); });
      q(".doc-try").addEventListener("click", function () {
        var set = function (id, val) { var el = form.querySelector("#" + id); if (el) el.value = val; };
        fromText(A.SAMPLE, "a made-up statement");
        set("p_sal", "18,50,000"); set("p_int", "18,500"); set("p_div", "8,000"); set("t_claim", "2,27,930"); set("p_cg", "");
        fire();
      });

      // Bring in what this browser already holds: the profile (salary, regime, age go in by themselves) and a kept Form 16 reading.
      q(".ais-fill").addEventListener("click", function () {
        var pr = TB.profile ? TB.profile.get() : {}, f16 = {}, got = [];
        try { f16 = JSON.parse(localStorage.getItem("tb-doc-f16") || "{}") || {}; } catch (e) {}
        var num = function (x) { return +String(x == null ? "" : x).replace(/[^\d.]/g, "") || 0; };
        var sal = num(f16.s171) + num(f16.perq) + num(f16.prof) || num(pr.salary);
        setting = true;
        if (sal) { setVal("p_sal", sal); got.push("salary"); }
        if (num(f16.tds)) { setVal("t_claim", num(f16.tds)); got.push("TDS from your Form 16 reading"); }
        if (f16.regime || pr.regime) { setSeg("regime", f16.regime || pr.regime); got.push("regime"); }
        if (num(f16.age || pr.age)) { setVal("age", num(f16.age || pr.age)); got.push("age"); }
        setting = false; fire();
        say(got.length ? "Filled in: " + got.join(", ") + ". Change any that is out of date." : "Nothing saved in this browser to bring in. Type your figures, or read your Form 16 first.", !got.length);
      });

      // Keeping figures in this browser is the person's choice. The file and the password are never kept.
      var ksave = q(".doc-save"), kload = q(".doc-load"), kforget = q(".doc-forget");
      var snap = function () {
        var o = {};
        form.querySelectorAll("input[id],select[id],textarea[id]").forEach(function (el) { o[el.id] = el.type === "checkbox" ? (el.checked ? "1" : "0") : el.value; });
        form.querySelectorAll(".seg[data-seg]").forEach(function (s) { var b = s.querySelector('button[aria-pressed="true"]'); if (b) o[s.getAttribute("data-seg")] = b.getAttribute("data-v"); });
        return o;
      };
      var has = function () { try { return !!localStorage.getItem(KEEP); } catch (e) { return false; } };
      var paint = function () { kload.hidden = kforget.hidden = !has(); };
      ksave.addEventListener("click", function () {
        try { localStorage.setItem(KEEP, JSON.stringify(snap())); } catch (e) {}
        var w = ksave.textContent; ksave.textContent = "Kept in this browser"; setTimeout(function () { ksave.textContent = w; }, 1600); paint();
      });
      kload.addEventListener("click", function () {
        var o = {}; try { o = JSON.parse(localStorage.getItem(KEEP) || "{}"); } catch (e) {}
        setting = true;
        if (!o.kind) pickKind(form, "all");   // round-103 G25: kept before the first question existed
        Object.keys(o).forEach(function (id) { var el = form.querySelector("#" + id); if (el) { if (el.type === "checkbox") el.checked = o[id] === "1"; else el.value = o[id]; } else setSeg(id, o[id]); });
        setting = false; fire(); say("Loaded the figures you kept in this browser.");
      });
      kforget.addEventListener("click", function () { try { localStorage.removeItem(KEEP); } catch (e) {} paint(); say("Deleted the figures kept in this browser."); });
      paint();
    },
    reset: function (ctx) {
      HELD = []; SHOWALL = false;
      var s = ctx.form.querySelector(".doc-status"); if (s) { s.className = "doc-status"; s.textContent = ""; }
      var p = ctx.form.querySelector(".doc-pwrow"); if (p) p.hidden = true;
    }
  });
})();
