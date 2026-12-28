/* Form 16 / Form 130 reader. The PDF is read in the browser by pdf.js (vendored, loaded only when a file is picked);
   the text is turned into figures by TB.doc.parseForm16 (doc-parse.js); the report is TB.tax on those figures.
   Nothing is uploaded, and the figures are saved only if the person presses "Keep these figures". */
(function () {
  var T = TB.T, D = TB.doc, money = T.money, L = TB.tax.L;
  var SRC = (document.currentScript && document.currentScript.src) || "";
  var BASE = SRC ? SRC.replace(/t\/doc-form16\.js.*$/, "") : "/taxbachat/assets/";
  var KEEP = "tb-doc-f16";
  var DATA = null;
  var data = function () { return DATA || (DATA = T.data() || { brk: {}, links: {} }); };
  var r10 = function (x) { return Math.round(x / 10) * 10; };
  var esc = TB.esc || function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var link = function (slug, text) { var b = data().brk[slug]; return b ? '<a href="' + b.url + '">' + (text || esc(b.name)) + "</a>" : text || slug; };
  var tlink = function (slug, text) { var u = data().links[slug]; return u ? '<a href="' + u + '">' + text + "</a>" : text; };

  // The form's amount fields and what each is called in the parser's result.
  var MAP = ["s171", "perq", "prof", "exempt", "hra", "lta", "std", "ptax", "hp", "other", "c80", "nps1b", "nps2", "d80", "dother",
    "taxable", "taxon", "rebate", "surch", "cess", "relief", "net", "tds"];
  var PARSE_KEY = { net: "net", surch: "surch" };

  /* ---------- the report ---------- */
  // The form itself is which-itr-form's (TB.fguide.itr) on the facts this page asks; the reasons are this page's words for them.
  function itrForm(v, ti, res) {
    var why = [];
    if (v.biz) return { form: "ITR-3 or ITR-4", why: ["You have business or freelance income. ITR-4 is for the presumptive schemes, ITR-3 for everything else."] };
    var smallLt = v.cgains && v.cgkind === "lt";
    if (!res) why.push("ITR-1 is only for residents.");
    if (v.cgains && !smallLt) why.push("Capital gains: ITR-1 takes only long-term gains on listed shares and equity funds up to " + T.lakh(L.ltcgExempt) + ", and no short-term gains.");
    if (v.hp2) why.push("ITR-1 takes up to two house properties, and two only in the newer forms: check the form you open.");
    if (v.foreign) why.push("ITR-1 can’t be used with a foreign asset or foreign income.");
    if (v.dirsh) why.push("ITR-1 can’t be used by a company director or someone holding unlisted shares.");
    if (v.loss) why.push("ITR-1 can’t carry forward a loss.");
    if (v.agri) why.push("ITR-1 allows farm income up to ₹5,000 only.");
    if (ti > 5e6) why.push("ITR-1 is for total income up to ₹50 lakh.");
    var yn = function (b) { return b ? "yes" : ""; };
    var n = TB.fguide.itr({ rs: res ? "res" : "nr", who: "ind", sal: "yes", hp: v.hp2 ? "3" : "0", lt: smallLt ? "s" : "",
      oth: yn(v.cgains && !smallLt), fa: yn(v.foreign), dir: yn(v.dirsh), loss: yn(v.loss), agri: yn(v.agri), big: yn(ti > 5e6), biz: "none" }).n.form;
    if (n !== 1) return { form: "ITR-2", why: why };
    return { form: "ITR-1 (Sahaj)", why: ["Salary, house property (two houses are taken in the newer forms: check the form you open) and interest or dividends, with total income up to ₹50 lakh, a resident, and none of the other things you ticked, fit ITR-1." +
      (smallLt ? " ITR-1 also takes long-term gains on listed shares and equity funds of up to " + T.lakh(L.ltcgExempt) + "." : "")] };
  }

  function calc(v) {
    var gross = v.s171 + v.perq + v.prof;
    if (!gross && !v.taxable && !v.tds) return { empty: true, emptySub: "Choose your PDF above, or type the figures from your form." };
    if (!gross) return { empty: true, emptySub: "We could not read your gross salary (the total of Part B, section 17). Type it in the gross salary box and the result will follow. Without it the tax and refund would be wrong." };
    var negs = ["s171", "perq", "prof", "exempt", "hra", "lta", "ptax", "tds", "moretds", "adv"].filter(function (k) { return v[k] < 0; });
    if (negs.length) return { empty: true, emptySub: "A figure is negative (" + negs.join(", ") + "). Exemptions, TDS and salary figures on a Form 16 are not negative; check what was read or typed." };
    if (gross > 1e9) return { empty: true, emptySub: "That gross salary is more than ₹100 crore. Check the figure; it may be misread." };
    var age = v.age || 0, res = v.res !== "nr", other = v.other + v.more, paid = v.tds + v.moretds + v.adv;
    // Own NPS typed in the 80CCD(1B) box: TB.tax.npsOwn, the rule every page shares. Up to L.nps1b counts under 80CCD(1B); the
    // rest under 80CCD(1), up to 10% of basic pay (the form has no basic: half of the 17(1) salary is assumed), inside the 80C limit.
    var npsSp = TB.tax.npsOwn(v.nps1b, 0.1 * 0.5 * Math.max(0, v.s171), v.c80);
    var c80 = npsSp.c80, n1b = npsSp.b1, dedOld = c80 + n1b + v.nps2 + v.d80 + v.dother;
    function taxFor(rg, extra) {
      var exempt = rg === "old" ? v.exempt : Math.max(0, v.exempt - v.hra - v.lta);
      var o = { regime: rg, year: v.yr, age: age, resident: res, salary: Math.max(0, gross - exempt - (rg === "old" ? v.ptax : 0)), hp: v.hp, other: other };
      if (rg === "old") o.dedOld = dedOld + (extra || 0); else o.dedNew = v.nps2;
      return TB.tax.compute(o);
    }
    var nw = taxFor("new"), od = taxFor("old"), tNew = r10(nw.total), tOld = r10(od.total), late = !!v.late;
    var best = late ? "new" : tOld < tNew ? "old" : "new";
    var tBest = best === "new" ? tNew : tOld, dBest = tBest - paid, dNew = tNew - paid, dOld = tOld - paid;
    var bn = best === "new" ? "new regime" : "old regime";

    var verdict, sub;
    if (dBest < -9) verdict = "Your refund: <em>" + money(-dBest) + "</em>";
    else if (dBest > 9) verdict = "Tax still to pay: <em>" + money(dBest) + "</em>";
    else verdict = "Nothing to pay and nothing to claim";
    sub = "In the " + bn + " your tax on these figures is " + money(tBest) + ", and " + money(paid) + " has been deducted or paid." +
      (!late && Math.abs(tNew - tOld) >= 10 ? " The " + (best === "new" ? "old" : "new") + " regime would cost " + money(Math.abs(tNew - tOld)) + " more." : "") +
      (late ? " Filing late leaves only the new regime." : "");

    // Does the employer's own sum agree with ours? Then a figure may have been misread.
    var hints = [], eg = v.taxable ? (v.regime === "old" ? od : nw) : null;
    if (eg && Math.abs(eg.ti - v.taxable) > 10)
      hints.push("<b>Check your figures.</b> From the figures above your taxable income in the " + (v.regime === "old" ? "old" : "new") + " regime comes to " +
        money(eg.ti) + ", but the form says " + money(v.taxable) + ". A figure may have been misread, or the form used a different rule.");
    if (v.taxable && v.taxon && v.taxable <= 5e6) {
      var sl = TB.tax.compute({ regime: v.regime === "old" ? "old" : "new", year: v.yr, age: age, resident: res, other: v.taxable, std: 0 }).slabTax;
      if (Math.abs(sl - v.taxon) > 1) hints.push("<b>The form’s tax differs from the slab tax.</b> On a taxable income of " + money(v.taxable) + " the slabs give " +
        money(sl) + ", and the form shows " + money(v.taxon) + " before cess. Check the figure, or your age.");
    }
    var npsNote = !npsSp.ccd1 ? "" : "Your own NPS above " + money(L.nps1b) + ": " + money(npsSp.b1) + " counts under 80CCD(1B) and " + money(npsSp.ccd1) +
        " under 80CCD(1), inside the " + T.lakh(L.c80) + " 80C limit (taken as up to 10% of basic pay, with basic assumed to be half your 17(1) salary): " +
        money(npsSp.ccd1In) + " of it fits alongside your 80C of " + money(Math.min(L.c80, Math.max(0, v.c80))) + ".";
    if (v.net && Math.abs(r10(v.net) - r10(v.regime === "old" ? od.total : nw.total)) > 10 && !hints.length)
      hints.push("The net tax payable on your form is " + money(v.net) + ". We get " + money(v.regime === "old" ? tOld : tNew) + " in the regime it used, " +
        "as we add other income you entered and don’t apply rounding in the same way. Small differences are normal.");

    // Deductions not used: worth is what the old regime would save.
    var rows = [], extraNote = "";
    if (!late) {
      var worth = function (room) { return Math.max(0, tOld - r10(taxFor("old", room).total)); };
      var add = function (slug, label, claimed, room, note) {
        rows.push([link(slug, label), claimed == null ? "—" : claimed, room == null ? note || "Depends on your bills" : room, room == null ? "—" : worth(room)]);
      };
      var lim80d = age >= 60 ? L.d80Senior : L.d80;
      if (c80 < L.c80) add("section-80c", "80C (PPF, ELSS, fees)", c80, L.c80 - c80);
      if (n1b < L.nps1b) add("nps-extra-50000", "NPS, extra " + money(L.nps1b), n1b, L.nps1b - n1b);
      if (v.d80 < lim80d) add("health-insurance-80d", "Health insurance, family", v.d80, lim80d - v.d80);
      add("parents-health-insurance-80d", "Health insurance, parents", null, L.d80, "");
      if (v.hp >= 0) add("home-loan-interest-24b", "Home-loan interest", null, L.home24b);
      if (!v.hra && !v.exempt) add("hra-exemption", "HRA, if you pay rent", null, null, "Depends on your rent");
      add("education-loan-interest-80e", "Education-loan interest", null, null, "All of the interest");
      add("donations-80g", "Donations (80G)", null, null, "Half or all of the gift");
      if (!v.nps2) add("employer-nps-contribution", "Employer’s NPS", null, null, "Ask HR");
      if (best === "new" && tOld > tNew) {
        var lo = 0, hi = 5e6;
        if (r10(taxFor("old", hi).total) <= tNew) {
          while (hi - lo > 1000) { var mid = Math.floor((lo + hi) / 2000) * 1000 + 1000; if (mid >= hi) break; if (r10(taxFor("old", mid).total) <= tNew) hi = mid; else lo = mid; }
          extraNote = "The old regime would match the new one only if your deductions rose by about " + money(hi) + ", to " + money(dedOld + hi) + " in all.";
        }
      }
    }

    var itr = itrForm(v, best === "new" ? nw.ti : od.ti, res);
    var tbit = (v.tan || v.period || v.yr) ? "<p class=\"small\">From your form: " + [v.tan ? "employer TAN " + esc(v.tan) : "", v.period ? "period " + esc(v.period) : "", "tax year " + esc(v.yr)].filter(Boolean).join(", ") + ".</p>" : "";
    var html = tbit +
      '<div class="doc-box"><b>Return form: ' + itr.form + '</b><p>' + itr.why.join(" ") + " " + tlink("which-itr-form", "Check it with the ITR form finder") + ".</p></div>" +
      '<div class="doc-box"><b>Before you file</b><ul class="doc-next">' +
      "<li>Match the " + money(v.tds) + " of TDS with Form 26AS and the AIS: " + tlink("tds-reconciliation", "TDS reconciliation") + ".</li>" +
      "<li>Collect your proofs: " + tlink("documents-checklist", "documents checklist") + ".</li>" +
      (dBest < -9 ? "<li>To get the refund, validate your bank account on the e-filing portal: " + link("claim-a-tds-refund", "how to claim a TDS refund") + ".</li>" : "") +
      (dBest > 9 ? "<li>Pay the tax before you file, so interest doesn’t build up: " + link("pay-self-assessment-tax-before-filing") + ".</li>" : "") +
      "<li>The choice of regime is yours each year if you have no business income: " + link("choose-the-cheaper-regime") + ".</li></ul></div>";

    var work = taxFor(best).lines.map(function (l) { return [l[0], "", l[1]]; });
    work.push(["Tax rounded to the nearest ₹10", "", tBest], ["Less tax deducted or paid", "", -paid], [dBest < 0 ? "Refund" : "Tax still to pay", "", Math.abs(dBest)]);

    var mx = Math.max(tNew, tOld, 1);
    var box = function (label, t, d, ti, win) {
      return { label: label, value: t, win: win, bar: t / mx, rows: [["Taxable income", ti], ["Tax deducted or paid", paid], [d < -9 ? "Refund" : d > 9 ? "Still to pay" : "To pay or claim", Math.abs(d) < 10 ? "Nil" : Math.abs(d)]] };
    };
    return {
      verdict: verdict, sub: sub,
      cmp: [box("New regime", tNew, dNew, nw.ti, best === "new"), box(late ? "Old regime (not open if you file late)" : "Old regime", tOld, dOld, od.ti, best === "old")],
      hint: hints.join("<br>") || (extraNote ? extraNote : ""),
      table: rows.length ? { head: ["Old regime", "Have", "Room", "Saves up to"], rows: rows } : null,
      html: html, work: work,
      notes: ["Tax is rounded to the nearest ₹10, as section 288B requires for the tax in the return (the other calculators on this site show it to the rupee), and includes the 4% cess. It leaves out capital gains and business income.",
        "Deductions in the table help only in the old regime, and the saving is the most each could bring at your income.", npsNote].filter(Boolean),
      best: best, itr: itr.form,
      n: { taxNew: tNew, taxOld: tOld, paid: paid, diffNew: dNew, diffOld: dOld, diffBest: dBest, tiNew: nw.ti, tiOld: od.ti, gross: gross, rows: rows.length },
      share: "Read your Form 16 in your browser, with nothing uploaded, and see your tax in both regimes.",
      csv: [["", "New regime", "Old regime"], ["Taxable income", nw.ti, od.ti], ["Tax", tNew, tOld], ["Tax deducted or paid", paid, paid], ["Refund (minus) or to pay", dNew, dOld]]
    };
  }

  /* ---------- reading the file ---------- */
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
      var n = Math.min(doc.numPages, 30), out = [], chain = Promise.resolve();
      for (var p = 1; p <= n; p++) (function (p) {
        chain = chain.then(function () { return doc.getPage(p); }).then(function (pg) { return pg.getTextContent(); })
          .then(function (c) { out.push(D.linesFromItems(c.content ? c.content.items : c.items).join("\n")); });
      })(p);
      return chain.then(function () { try { doc.destroy(); } catch (e) {} return { text: out.join("\n"), pages: n }; });
    });
  }

  // What was sold is asked only once the capital-gains box is ticked.
  function kindShown(form) {
    var c = form.querySelector("#cgains"), k = form.querySelector("#cgkind");
    if (c && k) k.closest(".fld").hidden = !c.checked;
  }

  // ---- BEGIN round-101 form-16-reader
  // From 1 April 2027 the page starts on 2026-27 (Form 130), unless the address brings figures: an old link keeps its year.
  (function () {
    var s = document.getElementById("yr");
    if (!s || location.search || TB.todayIST() < "2027-04-01") return;
    [].forEach.call(s.options, function (o) { if (o.value === "2026-27") o.setAttribute("selected", ""); else o.removeAttribute("selected"); });
    s.value = "2026-27";
  })();
  // The note about Form 130 shows for the years that use it.
  function noteShown(form) {
    var n = form.querySelector(".doc-130"), y = form.querySelector("#yr");
    if (n && y) n.hidden = y.value < "2026-27";
  }
  // Open every fold that holds a figure; after a file is read, every fold with a tag, so "Not found" is seen too.
  function openFolds(form) {
    form.querySelectorAll("details:not(.doc-paste)").forEach(function (d) {
      if ([].some.call(d.querySelectorAll("input,select"), function (e) {
        return e.type === "checkbox" ? e.checked : e.tagName === "SELECT" ? false : e.value !== e.defaultValue;
      }) || d.querySelector(".doc-conf:not([hidden])") || d.querySelector('.seg button:not(:first-child)[aria-pressed="true"]')) d.open = true;
    });
  }
  function yearSaid(form, res) {
    var p = form.querySelector(".doc-yr"), y = form.querySelector("#yr");
    if (!p || !y) return;
    var nm = res.kind === "130" ? "Form 130" : res.kind === "16" ? "Form 16" : "your form", has = [].some.call(y.options, function (o) { return o.value === res.fy; });
    p.textContent = !res.fy ? "We could not find the year on " + nm + ". Check the tax year below: it says " + y.value + "." :
      !has ? "This form is for tax year " + res.fy + ", which this page does not cover. The answer below uses the rates of " + y.value + ", so do not rely on it." :
      res.fyFrom === "form" ? "We could not find the year on " + nm + ", so we set 2026-27, the first year of this form. Change it if yours is different." :
      res.fyFrom === "period" ? "Tax year set to " + res.fy + ", from the dates of your job on " + nm + ". Check it." :
      "Tax year set to " + res.fy + ", read from " + nm + ".";
    p.hidden = false;
  }
  // ---- END round-101 form-16-reader

  TB.tool({
    calc: calc,
    init: function (ctx) {
      var form = ctx.form, q = function (s) { return form.querySelector(s); };
      var status = q(".doc-status"), input = q(".doc-input"), pwrow = q(".doc-pwrow"), pw = q(".doc-pw"), pending = null, setting = false;
      var say = function (html, bad) { status.className = "doc-status" + (bad ? " bad" : ""); status.innerHTML = html; };
      var badge = function (id, c, text) {
        var b = q('.doc-conf[data-for="' + id + '"]'); if (!b) return;
        if (!c) { b.hidden = true; return; }
        b.hidden = false; b.setAttribute("data-c", c); b.textContent = text;
      };
      var clearBadges = function () { form.querySelectorAll(".doc-conf").forEach(function (b) { b.hidden = true; }); };
      var fire = function () { form.dispatchEvent(new Event("input", { bubbles: true })); };
      var setVal = function (id, val) { var el = form.querySelector("#" + id); if (el) el.value = val; };
      var setSeg = function (name, v) { var b = form.querySelector('.seg[data-seg="' + name + '"] button[data-v="' + v + '"]'); if (b) b.click(); };

      function apply(res, label) {
        setting = true;
        MAP.forEach(function (id) {
          var f = res.fields[id === "net" ? "net" : id];
          if (f) { setVal(id, (+f.v).toLocaleString("en-IN")); badge(id, f.conf, f.conf === "ok" ? "Read" : "Check"); }
          else { setVal(id, ""); badge(id, "none", "Not found"); }
        });
        setVal("tan", res.tan || ""); badge("tan", res.tan ? "ok" : "none", res.tan ? "Read" : "Not found");
        setVal("period", res.period || ""); badge("period", res.period ? "ok" : "none", res.period ? "Read" : "Not found");
        if (res.fy) { var sel = q("#yr"); if (sel && [].some.call(sel.options, function (o) { return o.value === res.fy; })) sel.value = res.fy; }
        if (res.regime) setSeg("regime", res.regime);
        setting = false;
        noteShown(form); yearSaid(form, res); openFolds(form);   // round-101
        fire();
        var checks = Object.keys(res.fields).filter(function (k) { return res.fields[k].conf === "check" && MAP.indexOf(k) >= 0; }).length;
        var shown = MAP.filter(function (k) { return res.fields[k]; }).length;
        var m = "<b>Read " + shown + " figures</b> from " + esc(label) + (res.kind !== "unknown" ? " (Form " + res.kind + ")" : "") + ". ";
        if (checks) m += "<b>" + checks + " to check</b>: they are tagged. ";
        m += "Look over every figure below and change any that is wrong.";
        if (res.kind === "130") m += " This looks like a Form 130. We haven’t checked its printed layout, so check each figure carefully.";
        if (res.notes.length) m += "<br>" + res.notes.map(esc).join("<br>");
        say(m);
      }
      function fromText(text, label) {
        var res = D.parseForm16(text);
        if (res.found < 3) {
          say("<b>No Form 16 figures found in this text.</b> It may not be a Form 16 or Form 130, or the columns may have scrambled. Type the figures from your form below.", true);
          return null;
        }
        apply(res, label);
        return res;
      }
      function open(buf, name, password) {
        say("Reading " + esc(name) + " on this device…");
        pwrow.hidden = true;
        pdfText(new Uint8Array(buf.slice(0)), password).then(function (r) {
          var chars = r.text.replace(/\s/g, "").length;
          if (chars < 40) {
            say("<b>This PDF has no text to read.</b> It looks like a scan or a photo, and reading pictures of text isn’t possible here without sending the file to a service, which this page never does. " +
              "Type the figures from your form below, or ask your employer for the digital Form 16.", true);
            var f1 = q("#s171"); if (f1) f1.focus();
            return;
          }
          fromText(r.text, name);
        }).catch(function (e) {
          var nm = e && e.name;
          if (nm === "PasswordException") {
            pending = { buf: buf, name: name };
            pwrow.hidden = false; pw.value = ""; pw.focus();
            say(e.code === 2 ? "<b>That password didn’t open it.</b> Try again." : "<b>This PDF is password-protected.</b> Enter its password. It is used only here, on this device.", e.code === 2);
          } else if (nm === "InvalidPDFException" || nm === "FormatError") {
            say("<b>This doesn’t look like a PDF we can open.</b> Choose the PDF file of your Form 16 or Form 130, or paste its text below.", true);
          } else if (e && /import|fetch|Failed|load/i.test(String(e.message || e))) {
            say("<b>The PDF reader didn’t load.</b> Check your connection and try again, or paste the text of the form below.", true);
          } else {
            say("<b>Couldn’t read this PDF.</b> Paste its text below, or type the figures.", true);
          }
        });
      }
      input.addEventListener("change", function () {
        var f = input.files && input.files[0];
        if (!f) return;
        if (!/pdf$/i.test(f.name) && f.type !== "application/pdf") { say("<b>That isn’t a PDF.</b> Choose the PDF file of your Form 16 or Form 130.", true); input.value = ""; return; }
        var rd = new FileReader();
        rd.onload = function () { open(rd.result, f.name, ""); input.value = ""; };
        rd.onerror = function () { say("<b>Couldn’t open that file.</b>", true); };
        rd.readAsArrayBuffer(f);
      });
      var go = function () { if (pending) open(pending.buf, pending.name, pw.value); };
      q(".doc-pwgo").addEventListener("click", go);
      pw.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go(); } });
      q(".doc-read").addEventListener("click", function () { var t = q(".doc-text").value; if (t.trim()) fromText(t, "the text you pasted"); else say("Paste the text of your form first.", true); });
      q(".doc-try").addEventListener("click", function () { fromText(D.SAMPLE, "a made-up Form 16"); });
      // What was sold is asked only once the capital-gains box is ticked.
      var showKind = function () { kindShown(form); };
      form.addEventListener("change", showKind);
      form.addEventListener("input", showKind);
      showKind();
      form.addEventListener("change", function () { noteShown(form); });   // round-101
      form.addEventListener("input", function () { noteShown(form); });
      noteShown(form);
      form.addEventListener("input", function (e) { if (!setting && e.target.id && e.target.closest) { var b = q('.doc-conf[data-for="' + e.target.id + '"]'); if (b && !b.hidden) { b.setAttribute("data-c", "none"); b.textContent = "Edited"; } } });

      // Keeping figures in this browser is the person's choice.
      var ksave = q(".doc-save"), kload = q(".doc-load"), kforget = q(".doc-forget");
      var snap = function () {
        var o = {};
        form.querySelectorAll("input[id],select[id]").forEach(function (el) { o[el.id] = el.type === "checkbox" ? (el.checked ? "1" : "0") : el.value; });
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
        Object.keys(o).forEach(function (id) {
          var el = form.querySelector("#" + id);
          if (el) { if (el.type === "checkbox") el.checked = o[id] === "1"; else el.value = o[id]; } else setSeg(id, o[id]);
        });
        setting = false; showKind(); openFolds(form); fire(); say("Loaded the figures you kept in this browser.");
      });
      kforget.addEventListener("click", function () { try { localStorage.removeItem(KEEP); } catch (e) {} paint(); say("Deleted the figures kept in this browser."); });
      paint();
    },
    reset: function (ctx) {
      ctx.form.querySelectorAll(".doc-conf").forEach(function (b) { b.hidden = true; });
      var s = ctx.form.querySelector(".doc-status"); if (s) { s.className = "doc-status"; s.textContent = ""; }
      var p = ctx.form.querySelector(".doc-pwrow"); if (p) p.hidden = true;
      kindShown(ctx.form);
      var yp = ctx.form.querySelector(".doc-yr"); if (yp) yp.hidden = true;   // round-101
      noteShown(ctx.form);
    }
  });
})();
