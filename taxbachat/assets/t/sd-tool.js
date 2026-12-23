/* Salary slip and offer letter decoder: the figures you correct, and what they come to in both regimes.
   Reading the document is sd-parse.js (text), sd-ocr.js (PDF and photo). The tax is TB.tax. Nothing is uploaded. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc || function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var data = function () { return T.data() || { links: {} }; };
  var link = function (slug, text, q) { var h = (data().links || {})[slug]; return h ? '<a href="' + h + (q || "") + '">' + text + "</a>" : text; };
  var KEYS = ["basic", "da", "hra", "lta", "special", "conv", "medical", "bonus", "meal", "tel", "gross", "ctc", "epfer", "npser", "grat", "ins", "epfee", "pt", "tds", "net"];
  var EARN = ["basic", "da", "hra", "lta", "special", "conv", "medical", "bonus", "meal", "tel"];
  // A meal card is tax-free up to ₹200 a meal (TB.tax.L.meal, rule 15): meals a month (default 22 working days, at
  // most 31) × 12, as salary-structure-optimiser and employer-perks-tax-checker count it.
  var mealYear = function (v) { var k = +v.meals > 0 ? Math.min(31, +v.meals) : 22; return { k: k, cap: ((TB.tax.L && TB.tax.L.meal) || 200) * k * 12 }; };
  var ceil1 = function (x) { return Math.round(x); };

  function calc(v) {
    var m = v.basis === "year" ? 1 : 12, A = {}, sumAll = 0, i;
    var n = function (k) { return +v[k] || 0; };
    EARN.forEach(function (k) { A[k] = n(k) * m; sumAll += A[k]; });
    var ctc = n("ctc"), gross = Math.max(n("gross") * m, sumAll);
    var erpf = n("epfer") * m, nps = n("npser") * m, grat = n("grat") * m, ins = n("ins") * m;
    var metro = v.city !== "other", est = false, notes = [], hints = [];

    if (gross <= 0 && ctc > 0) { // only a CTC: assume a usual break-up
      est = true;
      A.basic = ceil1(ctc * 0.5);
      if (!erpf) erpf = ceil1(A.basic * 0.12);
      if (!grat) grat = ceil1(A.basic * 0.0481);
      gross = Math.max(0, ctc - erpf - grat - nps - ins);
      A.hra = Math.min(ceil1(A.basic * (metro ? 0.5 : 0.4)), Math.max(0, gross - A.basic));
      A.special = Math.max(0, gross - A.basic - A.hra);
      sumAll = gross;
      hints.push("<b>Only a CTC was found.</b> We assumed basic pay is half of it, employer PF and gratuity on that basic, HRA at " + (metro ? "50%" : "40%") + " of basic and the rest as special allowance. Type your real break-up to replace this.");
    }
    if (!(gross > 0)) return { empty: true, emptySub: "Enter your basic pay and allowances, or paste a payslip or offer letter." };

    var other = Math.max(0, gross - sumAll); // pay the document counted in gross that no line explains
    if (other > 1 && sumAll > 0) notes.push("Gross pay is " + M(other / m) + (m === 12 ? " a month" : " a year") + " more than the parts add up to; the difference is counted as taxable allowance.");
    var bd = A.basic + A.da;
    var eepfGiven = v._given && v._given.epfee;
    var eepf = eepfGiven ? n("epfee") * m : (erpf > 0 ? erpf : 0);
    if (!eepfGiven && erpf > 0) notes.push("Your own PF was not given, so we took it as equal to your employer’s, " + M(erpf) + " a year.");
    var pt = n("pt") * m, rent = n("rent");
    var L = TB.tax.L || {};
    var capNew = (L.enpsNew || 0.14) * bd, capOld = (L.enpsOld || 0.1) * bd, retire = L.retireCap || 750000;
    var agg = Math.max(0, erpf + nps - retire);
    var extra = function (cap) { return Math.max(Math.max(0, nps - cap), agg); };
    var MY = mealYear(v), MEAL_YEAR = MY.cap;
    var mealEx = Math.min(A.meal, MEAL_YEAR);
    var hraEx = rent > 0 && A.hra > 0 ? Math.max(0, Math.min(A.hra, rent - 0.1 * bd, (metro ? 0.5 : 0.4) * bd)) : 0;
    var c80 = Math.min(TB.tax.L.c80, eepf + n("c80x"));
    var dedOld = c80 + Math.min(2500, pt) + n("ded");
    var age = n("age");

    var taxNew = function (gr) { return TB.tax.compute({ regime: "new", salary: Math.max(0, gr - mealEx + extra(capNew)), age: age }); };
    var taxOld = function (gr) { return TB.tax.compute({ regime: "old", salary: Math.max(0, gr - mealEx - hraEx + extra(capOld)), dedOld: dedOld, age: age }); };
    var tn = taxNew(gross), to = taxOld(gross);
    var cash = gross - eepf - pt;
    var hNew = cash - tn.total, hOld = cash - to.total;
    var best = hOld > hNew ? "old" : "new", diff = Math.abs(hOld - hNew);
    if (Math.max(hNew, hOld) < 0) return { empty: true, emptySub: (eepf + pt > gross ? "Your PF and professional tax (" + M(eepf + pt) + " a year) are more than your gross pay of " + M(gross) + "."
      : "With these figures your PF, professional tax and the income tax on your pay, including employer PF and NPS above the tax-free limits, come to more than your gross pay of " + M(gross) + ".") +
      " Nothing would be left to take home. Check those lines, and the month or year choice." };
    var mo = function (x) { return Math.round(x / 12); };

    var verdict = "You take home about <em>" + M(mo(best === "new" ? hNew : hOld)) + "</em> a month";
    var sub = "That is " + M(best === "new" ? hNew : hOld) + " a year after tax in the " + best + " regime, on gross pay of " + M(gross) + " a year. " +
      (diff < 12 ? "The two regimes come to the same." : "The " + best + " regime leaves you " + M(diff) + " a year more" + (best === "old" ? ", with the rent, PF and deductions you gave." : "."));

    var box = function (label, t, h, win, rows) {
      return { label: label, value: Math.round(h / 12), win: win, bar: Math.max(0.05, h / Math.max(hNew, hOld, 1)), rows: [["Take-home a month", Math.round(h / 12)], ["Take-home a year", Math.round(h)], ["Income tax a year", Math.round(t.total)]].concat(rows || []) };
    };
    var cmp = [box("New regime", tn, hNew, best === "new"), box("Old regime", to, hOld, best === "old", [hraEx ? ["HRA tax-free", Math.round(hraEx)] : null].filter(Boolean))];

    // the slip against our sums
    var tdsA = n("tds") * m, slipRows = [];
    if (tdsA > 0) {
      var near = Math.abs(tdsA - tn.total) <= Math.max(1500, tn.total * 0.08) ? "new" : Math.abs(tdsA - to.total) <= Math.max(1500, to.total * 0.08) ? "old" : "";
      hints.push("<b>Your TDS.</b> The slip’s tax of " + M(n("tds")) + (m === 12 ? " a month" : " a year") + " is " + M(tdsA) + " over a year; on this pay we get " + M(tn.total) + " in the new regime and " + M(to.total) + " in the old. " +
        (near ? "That is close to the " + near + " regime." : "It matches neither, which is common when pay changes mid-year or you declared investments: " + link("payslip-checker", "check the slip", "") + ".") );
    }

    // Money left on the table
    var save = [], sNew = tn.total;
    var cut = function (amt) { return Math.max(0, sNew - taxNew(gross - amt).total); };
    if (nps <= 0 && bd > 0) {
      var x = Math.round(capNew), s1 = cut(x);
      if (s1 > 0) save.push("<b>No employer NPS.</b> Your employer can put up to 14% of basic pay and DA, " + M(x) + " a year for you, into NPS. In the new regime that is tax-free, and here it would cut your tax by about " + M(s1) + " a year. The money stays yours at retirement, locked until then. " + link("employer-nps-calculator", "Employer NPS calculator") + ".");
    }
    if (A.meal <= 0) {
      var mealAmt = Math.min(MEAL_YEAR, A.special + other);
      var s2 = mealAmt > 0 ? cut(mealAmt) : 0;
      if (s2 > 0) save.push("<b>No meal card.</b> Meal vouchers are tax-free up to ₹200 a meal. Moving " + M(mealAmt) + " a year of special allowance into a meal card would cut your tax by about " + M(s2) + ", if your employer offers one. " + link("salary-structure-optimiser", "Salary structure optimiser") + ".");
    }
    if (A.hra > 0 && !(rent > 0)) save.push("<b>HRA with no rent given.</b> You get " + M(A.hra) + " a year of HRA, and with no rent typed in it is taxed in full. In the old regime part of it is tax-free if you pay rent. If you pay rent to your parents, see " + link("rent-to-parents-calculator", "rent to parents") + ". " + link("hra-calculator", "HRA calculator") + ".");
    else if (A.hra > 0 && rent > 0 && best === "new" && hraEx > 0) save.push("<b>HRA only helps in the old regime.</b> Your HRA exemption is worth " + M(hraEx) + " a year in the old regime, but the new regime still leaves you with more after tax. " + link("old-vs-new", "Old vs new regime calculator") + ".");
    if (A.lta > 0) save.push("<b>LTA unclaimed.</b> The " + M(A.lta) + " of LTA is taxed here. In the old regime the fare for trips within India on leave is tax-free, with bills, for two journeys in a four-year block. " + link("leave-travel-allowance", "How LTA works") + ".");
    if (gross > 0 && (A.special + other) / gross > 0.4 && bd / gross < 0.5) save.push("<b>A large special allowance.</b> It is " + Math.round((A.special + other) / gross * 100) + "% of your pay and basic pay is " + Math.round(bd / gross * 100) + "%. A structure that routes part of it into employer NPS, a meal card or other tax-free pay can raise your take-home. " + link("salary-structure-optimiser", "Salary structure optimiser") + ".");
    if (A.meal > MEAL_YEAR) save.push("<b>Meal card above the limit.</b> Only " + M(MEAL_YEAR) + " a year (₹200 a meal, " + MY.k + " meals a month) is tax-free here; the rest is taxed. If you have more meals on it, change the meals a month.");

    // Buttons
    var totalCtc = ctc > 0 ? ctc : gross + erpf + nps + grat + ins;
    var bonusInCtc = Math.min(A.bonus, totalCtc);
    var q = "?name_1=" + encodeURIComponent("Current pay") + "&fixed_1=" + Math.round(Math.max(0, totalCtc - bonusInCtc)) + (bonusInCtc ? "&vr_1=" + Math.round(bonusInCtc) : "") +
      (rent > 0 ? "&rent_1=" + Math.round(rent) + "&city_1=" + (metro ? "metro" : "other") : "") + "&regime=" + best;
    var pq = "";
    if (m === 12) {
      var pm = function (x) { return Math.round(x / 12); };
      pq = "?basic=" + pm(bd) + "&hra=" + pm(A.hra) + "&special=" + pm(Math.max(0, gross - bd - A.hra)) + "&pf=" + pm(eepf) + "&pt=" + pm(pt) + "&tds=" + Math.round(n("tds")) + "&net=" + Math.round(n("net")) + "&regime=" + best;
    }
    var offerLink = data().links && data().links["compare-job-offers"];
    var acts = '<div class="sd-acts">' +
      (offerLink ? '<a class="btn" href="' + offerLink + q + '">Compare with another offer</a>' : "") +
      '<button type="button" class="btn ghost sd-save" data-salary="' + Math.round(gross) + '" data-basic="' + Math.round(A.basic) + '" data-hra="' + Math.round(A.hra) + '">Save salary, basic and HRA to my profile</button>' +
      (pq && data().links && data().links["payslip-checker"] ? '<a class="btn ghost" href="' + data().links["payslip-checker"] + pq + '">Check this slip</a>' : "") + "</div>";

    var html = '<div class="sd-box"><h3>' + (save.length ? "Tax breaks your pay structure misses" : "Tax breaks") + "</h3>" +
      (save.length ? "<ul>" + save.map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ul>"
        : "<p>Nothing obvious is missed: you already have the usual structure, or the figures are not enough to tell. Type your rent, NPS and meal card if you have them.</p>") + "</div>" + acts;

    // what we read, in a year and a month
    var rows = [];
    var lbl = { basic: "Basic pay", da: "Dearness allowance", hra: "House rent allowance", lta: "Leave travel allowance", special: "Special and other allowances", conv: "Conveyance", medical: "Medical allowance", bonus: "Bonus and variable pay", meal: "Meal card", tel: "Telephone and internet" };
    EARN.forEach(function (k) { var a = k === "special" ? A.special + other : A[k]; if (a > 0) rows.push([lbl[k], Math.round(a), Math.round(a / 12)]); });
    rows.push({ cls: "hi", cells: ["Gross pay", Math.round(gross), Math.round(gross / 12)] });
    if (eepf) rows.push(["Less your PF", -Math.round(eepf), -Math.round(eepf / 12)]);
    if (pt) rows.push(["Less professional tax", -Math.round(pt), -Math.round(pt / 12)]);
    var taxMine = best === "new" ? tn : to;
    rows.push(["Less income tax, " + best + " regime", -Math.round(taxMine.total), -Math.round(taxMine.total / 12)]);
    rows.push({ cls: "hi", cells: ["Take-home", Math.round(best === "new" ? hNew : hOld), mo(best === "new" ? hNew : hOld)] });

    if (ctc > 0 && !est) {
      var parts = gross + erpf + nps + grat + ins, gap = ctc - parts;
      if (Math.abs(gap) > Math.max(1000, ctc * 0.01)) notes.push("The CTC of " + M(ctc) + " is " + M(Math.abs(gap)) + (gap > 0 ? " more" : " less") + " than the parts you gave add up to (" + M(parts) + "). " + (gap > 0 ? "Insurance, bonus or other benefits may be missing." : "Check for a figure counted twice."));
    }
    if (A.meal > 0) notes.push("The meal card is treated as vouchers, tax-free up to ₹200 a meal. A cash meal allowance would be fully taxed.");
    var warn = hints.join("<br>");

    var work = [["Gross pay", m === 12 ? "Monthly figures times 12" : "As given", gross]];
    if (mealEx) work.push(["Less tax-free meal card", "Up to ₹200 a meal, " + MY.k + " meals a month: " + M(MEAL_YEAR) + " a year", -mealEx]);
    if (extra(capNew)) work.push(["Add employer money above the limit", "NPS over 14% of basic and DA, or PF and NPS over ₹7.5 lakh", extra(capNew)]);
    tn.lines.forEach(function (l) { work.push(["New regime: " + l[0], "", l[1]]); });
    if (hraEx) work.push(["Old regime: HRA tax-free", "Least of HRA, rent less 10% of basic and DA, and 50% or 40% of basic and DA", -hraEx]);
    to.lines.forEach(function (l) { work.push(["Old regime: " + l[0], "", l[1]]); });
    work.push(["Take-home, new regime", "Gross less your PF and professional tax less tax", hNew], ["Take-home, old regime", "", hOld]);

    var csv = [["", "Year", "Month"]].concat(rows.map(function (x) { var c = x.cells || x; return [c[0], c[1], c[2]]; }));
    return {
      verdict: verdict, sub: sub, cmp: cmp, hint: warn, table: { head: ["What we worked from", "A year", "A month"], rows: rows },
      html: html, work: work, notes: notes.concat(["Tax is for the whole year on this pay, for a resident with no other income, with 4% cess. Your employer’s TDS follows your declarations."]),
      n: { gross: Math.round(gross), basicA: Math.round(A.basic), hraA: Math.round(A.hra), takeNew: Math.round(hNew), takeOld: Math.round(hOld), taxNew: Math.round(tn.total), taxOld: Math.round(to.total),
        monthNew: mo(hNew), monthOld: mo(hOld), hraEx: Math.round(hraEx), eepf: Math.round(eepf), flags: save.length, est: est ? 1 : 0 },
      best: best, csv: csv,
      share: "I decoded my payslip in my browser: nothing was uploaded."
    };
  }

  /* ---------- reading the document ---------- */
  TB.tool({
    calc: calc,
    init: function (ctx) {
      var form = ctx.form, q = function (s) { return form.querySelector(s); }, SD = TB.sd, setting = false;
      var status = q(".sd-status"), pwrow = q(".sd-pwrow"), pw = q(".sd-pw"), pending = null;
      var wrap = q(".sd-progwrap"), prog = q(".sd-prog"), plab = q(".sd-proglabel");
      var say = function (html, bad) { status.className = "sd-status" + (bad ? " bad" : ""); status.innerHTML = html; };
      var bar = function (label, f) { wrap.hidden = false; plab.textContent = label; prog.value = Math.round(Math.max(0, Math.min(1, f || 0)) * 100); };
      var barOff = function () { wrap.hidden = true; };
      var badge = function (id, c, t) { var b = q('.sd-conf[data-for="' + id + '"]'); if (!b) return; if (!c) { b.hidden = true; return; } b.hidden = false; b.setAttribute("data-c", c); b.textContent = t; };
      var setVal = function (id, val) { var el = form.querySelector("#" + id); if (el) el.value = val; };
      var setSeg = function (name, val) { var b = form.querySelector('.seg[data-seg="' + name + '"] button[data-v="' + val + '"]'); if (b) b.click(); };
      var fire = function () { form.dispatchEvent(new Event("input", { bubbles: true })); };

      function apply(res, label) {
        setting = true;
        KEYS.forEach(function (k) {
          var f = res.fields[k];
          if (f) { setVal(k, f.v.toLocaleString("en-IN")); badge(k, f.conf, f.conf === "ok" ? "Read" : "Check"); }
          else { setVal(k, ""); badge(k, null); }
        });
        setSeg("basis", res.basis);
        setting = false; fire();
        var checks = Object.keys(res.fields).filter(function (k) { return res.fields[k].conf === "check"; }).length;
        var msg = (res.duplicate ? "<b>This text seems to contain the same lines more than once</b> (the slip may be pasted twice, or pages repeated), so some figures may be added up twice and look too high. Paste it once and read again. " : "") +
          "<b>Read " + res.found + " figures</b> from " + esc(label) + ", in " + (res.basis === "year" ? "a year" : "a month") + ". " + (checks ? "<b>" + checks + " to check</b>: they are tagged. " : "") +
          "Look over each figure and change any that is wrong.";
        if (extra) msg += "<br>" + esc(extra);
        if (res.notes.length) msg += "<br>" + res.notes.map(esc).join("<br>");
        if (res.skipped.length) msg += "<br>Not used: " + res.skipped.map(esc).join("; ") + ".";
        say(msg);
        var first = q("#basic"); if (first && !res.fields.basic) first.focus();
      }
      var extra = "";
      function fromText(text, label) {
        text = String(text == null ? "" : text);
        if (text.length > SD.MAXCHARS) { say("<b>That text is too long to read here</b> (over " + Math.round(SD.MAXCHARS / 1000) + " KB). A payslip or offer letter is far shorter. Paste just the slip, or type the figures.", true); return null; }
        var res = SD.parse(text);
        if (res.found < 2) { say("<b>No pay figures found in this text.</b> It may not be a payslip or offer letter, or the columns may be scrambled. Type the figures below.", true); return null; }
        apply(res, label); return res;
      }
      TB.sd.fromText = fromText;
      var wait = function (e) { return String((e && e.message) || e); };
      function readPdf(buf, name, password) {
        say("Reading " + esc(name) + " on this device…"); pwrow.hidden = true;
        SD.pdfText(new Uint8Array(buf.slice(0)), password).then(function (r) {
          if (r.text.replace(/\s/g, "").length < 40) { say("<b>This PDF has no text.</b> It looks like a scan. Open “Read a photo or scanned PDF” above and choose it there.", true); var d = q(".sd-ocrbox"); if (d) d.open = true; return; }
          extra = r.total > r.pages ? "This PDF has " + r.total + " pages: only the first " + r.pages + " were read." : "";
          fromText(r.text, name); extra = "";
        }).catch(function (e) {
          if (e && e.name === "PasswordException") {
            pending = { buf: buf, name: name }; pwrow.hidden = false; pw.value = ""; pw.focus();
            say(e.code === 2 ? "<b>That password didn’t open it.</b> Try again." : "<b>This PDF is password-protected.</b> Enter its password. It is used only here, on this device.", e.code === 2);
          } else say("<b>Couldn’t read this PDF.</b> Paste its text, or type the figures.", true);
        });
      }
      function fileBuf(f, cb) {
        var rd = new FileReader(); rd.onload = function () { cb(rd.result); }; rd.onerror = function () { say("<b>Couldn’t open that file.</b>", true); }; rd.readAsArrayBuffer(f);
      }
      q(".sd-pdf").addEventListener("change", function (e) {
        var f = e.target.files && e.target.files[0]; if (!f) return;
        if (!/pdf$/i.test(f.name) && f.type !== "application/pdf") { say("<b>That isn’t a PDF.</b> For a photo use “Read a photo or scanned PDF”.", true); e.target.value = ""; return; }
        fileBuf(f, function (b) { readPdf(b, f.name, ""); e.target.value = ""; });
      });
      var go = function () { if (!pending) return; if (pending.ocr) { say("Reading " + esc(pending.name) + "…"); bar("Reading the text", 0); ocrPdf(pending.buf, pw.value, pending.fail, pending.done); } else readPdf(pending.buf, pending.name, pw.value); };
      q(".sd-pwgo").addEventListener("click", go);
      pw.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go(); } });
      q(".sd-read").addEventListener("click", function () { var t = q(".sd-text").value; if (t.trim()) fromText(t, "the text you pasted"); else say("Paste the text first.", true); });
      q(".sd-try").addEventListener("click", function () { q(".sd-text").value = SD.SAMPLE; fromText(SD.SAMPLE, "a made-up payslip"); });

      /* The photo reader loads only when this button is pressed. */
      var runId = 0, cancelBtn = q(".sd-cancel");
      if (cancelBtn) cancelBtn.addEventListener("click", function () {
        runId++; barOff(); say("Cancelled. Nothing was read. Choose another file, paste the text, or type the figures.");
        try { var p = SD.ocrStop(); if (p && p.catch) p.catch(function () {}); } catch (x) {}
        pick.hidden = false;
      });
      var goBtn = q(".sd-ocr-go"), pick = q(".sd-ocr-pick"), img = q(".sd-img");
      goBtn.addEventListener("click", function () {
        goBtn.disabled = true; say("Loading the reader from this site. It runs on your device.");
        SD.loadOcr(function (st, f) { if (st !== "ready") bar(st, f); }).then(function () {
          barOff(); goBtn.hidden = true; pick.hidden = false; pick.setAttribute("data-ready", "1");
          say("The reader is ready. Choose a photo or a scanned PDF. It is read here and never uploaded.");
        }).catch(function (e) {
          barOff(); goBtn.disabled = false;
          say("<b>The reader could not start.</b> " + (/SIMD|wasm|WebAssembly|Aborted|CompileError/i.test(wait(e)) ? "This browser may be too old for it (it needs WebAssembly SIMD). " : "") + (/SIMD|wasm|WebAssembly|Aborted|CompileError/i.test(wait(e)) ? "" : "The reader files could not be loaded (perhaps you are offline). ") + "Paste the text, or type the figures.", true);
        });
      });
      img.addEventListener("change", function (e) {
        var f = e.target.files && e.target.files[0]; if (!f) return;
        if (f.size > SD.MAXIMG) { say("<b>That file is over 20 MB.</b> Choose a smaller photo, or type the figures.", true); e.target.value = ""; return; }
        if (f.size === 0) { say("<b>That file is empty.</b> Choose another photo or PDF, or type the figures.", true); e.target.value = ""; return; }
        var run = ++runId;
        var done = function (text) { if (run !== runId) return; barOff(); fromText(text, f.name) && (q("#sd-text").value = String(text).slice(0, SD.MAXCHARS)); };
        var fail = function (err) {
          if (run !== runId) return; barOff();
          if (err && err.name === "PasswordException") {
            pending = { buf: err._buf, name: f.name, ocr: true, fail: fail, done: done }; pwrow.hidden = false; pw.value = ""; pw.focus();
            say(err.code === 2 ? "<b>That password didn’t open it.</b> Try again." : "<b>This PDF is password-protected.</b> Enter its password. It is used only here, on this device.", err.code === 2);
            return;
          }
          var m = wait(err);
          say("<b>Couldn’t read that.</b> " + (/image|empty|zero|invalid|format|Missing PDF|corrupt/i.test(m) ? "It does not look like a clear photo or a PDF we can read." : /20 MB/.test(m) ? esc(m) : "Something went wrong while reading it.") + " Try a clearer picture, or type the figures.", true);
        };
        var kind = function (u) {
          var h = function (i, arr) { return arr.every(function (x, j) { return u[i + j] === x; }); };
          if (h(0, [0x25, 0x50, 0x44, 0x46])) return "pdf";
          if (h(0, [0x89, 0x50, 0x4e, 0x47]) || h(0, [0xff, 0xd8, 0xff]) || h(0, [0x47, 0x49, 0x46]) || h(0, [0x42, 0x4d]) || (h(0, [0x52, 0x49, 0x46, 0x46]) && h(8, [0x57, 0x45, 0x42, 0x50])) || h(0, [0x49, 0x49, 0x2a, 0x00]) || h(0, [0x4d, 0x4d, 0x00, 0x2a])) return "img";
          return "";
        };
        var hd = new FileReader();
        hd.onerror = function () { say("<b>Couldn’t open that file.</b>", true); e.target.value = ""; };
        hd.onload = function () {
          var k = kind(new Uint8Array(hd.result));
          if (!k) { say("<b>That is not a photo or a PDF we can read.</b> Choose a JPG, PNG or PDF, or type the figures.", true); e.target.value = ""; return; }
          say("Reading " + esc(f.name) + "…"); bar("Reading the text", 0);
          if (k === "pdf") fileBuf(f, function (b) { ocrPdf(b, "", fail, done); e.target.value = ""; });
          else { SD.ocr(f, bar).then(done, fail); e.target.value = ""; }
        };
        hd.readAsArrayBuffer(f.slice(0, 16));
      });
      function ocrPdf(b, password, fail, done) {
        SD.ocrPdf(new Uint8Array(b.slice(0)), password, bar).then(done, function (err) { if (err && typeof err === "object") err._buf = b; fail(err); });
      }

      form.addEventListener("input", function (e) {
        if (setting || !e.target.id) return;
        var b = q('.sd-conf[data-for="' + e.target.id + '"]'); if (b && !b.hidden) { b.setAttribute("data-c", "none"); b.textContent = "Edited"; }
      });
      document.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest(".sd-save"); if (!b) return;
        TB.profile.set({ salary: +b.getAttribute("data-salary") || "", basic: +b.getAttribute("data-basic") || "", hra: +b.getAttribute("data-hra") || "" });
        var was = b.textContent; b.textContent = "Saved to your profile"; setTimeout(function () { b.textContent = was; }, 1800);
      });
    },
    reset: function (ctx) {
      ctx.form.querySelectorAll(".sd-conf").forEach(function (b) { b.hidden = true; });
      var s = ctx.form.querySelector(".sd-status"); if (s) { s.className = "sd-status"; s.textContent = ""; }
      var t = ctx.form.querySelector(".sd-text"); if (t) t.value = "";
    }
  });
})();
