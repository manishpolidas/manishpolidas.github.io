/* Professional tax planning: "Fill from your documents". Offers values for the planner's fields from what is already on this device:
   the saved profile (TB.profile), a Form 16 PDF (TB.doc.parseForm16, the reader the Form 16 page uses) and a payslip or offer letter
   (TB.sd.parse, the slip decoder's reader). Every value is offered field by field with a tick; nothing is written until the person accepts.
   TB.pro.importMap(sources) is pure (no page, no storage, no network). Nothing leaves the browser. Not advice. */
(function () {
  var TB = window.TB, P = (TB.pro = TB.pro || {}), K = Math.round;
  var E = function (s) { return TB.esc ? TB.esc(s) : String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;" }[c]; }); };
  var money = function (n) { return TB.T && TB.T.money ? TB.T.money(n) : "₹" + K(n).toLocaleString("en-IN"); };

  var SRC = { form16: "Form 16", payslip: "Payslip or offer letter", profile: "Your saved profile" };
  // Which source wins when two give the same field. Pay parts: the payslip is the closest to how the employer splits pay.
  var PAYKEYS = { basic: 1, hra: 1, lta: 1, food: 1, phone: 1, bonus: 1, epfEr: 1, enps: 1, gratuity: 1, epf: 1, special: 1, ctc: 1 };
  var ORDER_DEFAULT = ["form16", "payslip", "profile"], ORDER_PAY = ["payslip", "form16", "profile"];
  var LABEL = { ctc: "Cost to company a year", gross: "Pay a year, before tax", basic: "Basic with DA, a year", hra: "HRA, a year", lta: "LTA, a year", food: "Food coupons, a year",
    phone: "Phone and internet, a year", bonus: "Bonus, a year", epfEr: "Employer PF, a year", enps: "Employer NPS, a year", gratuity: "Gratuity, a year", special: "Special allowance, a year",
    epf: "Your PF, a year", rent: "Rent you pay, a year", city: "City", age: "Age", regime: "Regime", homeInt: "Home loan interest, a year", homePrin: "Home loan principal, a year",
    c80: "Other 80C, a year", nps1b: "Your extra NPS, a year", d80self: "Health cover: self and family, a year" };
  var AMOUNT = { ctc: 1, gross: 1, basic: 1, hra: 1, lta: 1, food: 1, phone: 1, bonus: 1, epfEr: 1, enps: 1, gratuity: 1, special: 1, epf: 1, rent: 1, homeInt: 1, homePrin: 1, c80: 1, nps1b: 1, d80self: 1 };

  // A usable rupee figure: a finite number above zero and below 100 crore. Text like "1,20,000" is accepted; junk is not.
  function amt(x) {
    if (x == null || x === "" || typeof x === "boolean") return null;
    if (typeof x === "string") x = x.replace(/[₹,\s]/g, "");
    x = Number(x);
    return isFinite(x) && x > 0 && x < 1e9 ? K(x) : null;
  }
  function validPlain(k, x) {
    if (k === "city") return x === "metro" || x === "other" ? x : null;
    if (k === "regime") return x === "old" || x === "new" ? x : null;
    if (k === "age") { x = Number(x); return isFinite(x) && x >= 18 && x <= 100 ? K(x) : null; }
    return null;
  }

  // sources: { profile, form16: {fields, regime}, payslip: {fields, basis}, current } -> { rows, skipped }
  // A row: { key, label, value, source, sourceLabel, old, conf, note, same, alts: [{source, sourceLabel, value}] }
  P.importMap = function (S) {
    S = S || {};
    var cands = {}, skipped = [];
    var add = function (key, src, value, conf, note) {
      if (value == null) return;
      (cands[key] = cands[key] || []).push({ source: src, value: value, conf: conf || "ok", note: note || "" });
    };

    // ----- saved profile: yearly rupees, as My Tax Folder keeps them
    var pr = S.profile && typeof S.profile === "object" ? S.profile : null;
    if (pr) {
      [["salary", "gross"], ["basic", "basic"], ["hra", "hra"], ["rent", "rent"], ["home", "homeInt"], ["prin", "homePrin"], ["epf", "epf"]].forEach(function (m) {
        var v = amt(pr[m[0]]);
        if (v == null) { if (pr[m[0]] != null && pr[m[0]] !== "") skipped.push(SRC.profile + ": " + m[0] + " is not a usable amount, ignored."); return; }
        add(m[1], "profile", v, "ok", m[0] === "salary" ? "Your profile’s gross salary is cash pay, so it is offered as pay before tax, not as CTC." : "");
      });
      ["city", "age", "regime"].forEach(function (k) {
        if (pr[k] == null || pr[k] === "") return;
        var v = validPlain(k, pr[k]);
        if (v == null) skipped.push(SRC.profile + ": " + k + " is not a usable value, ignored."); else add(k, "profile", v);
      });
    }

    // ----- Form 16 (TB.doc.parseForm16 result)
    var f16 = S.form16 && S.form16.fields ? S.form16 : null;
    if (f16) {
      var F = f16.fields, g = function (k) { return F[k] && amt(F[k].v) != null ? { v: amt(F[k].v), c: F[k].conf === "check" ? "check" : "ok", n: F[k].note || "" } : null; };
      var gr = g("gross");
      if (gr) add("gross", "form16", gr.v, gr.c, "Gross salary on the form for the year it covers (a part-year if you joined or left in it)." + (gr.n ? " " + gr.n : ""));
      else {
        var s = ["s171", "perq", "prof"].map(g).filter(Boolean);
        if (s.length) add("gross", "form16", s.reduce(function (t, x) { return t + x.v; }, 0), "check", "Added up from the salary lines of the form.");
      }
      var np = g("nps1b"); if (np) add("nps1b", "form16", np.v, np.c, "Deduction claimed on the form (80CCD(1B)).");
      var dh = g("d80"); if (dh) add("d80self", "form16", dh.v, "check", "The form shows one health figure; it may include your parents’ premium. Check before you accept.");
      var c80 = g("c80");
      if (c80) {
        // The planner’s 80C field is "other 80C", beside your PF; the form’s figure includes PF, so take the PF off when it is known.
        var pf = (cands.epf || []).filter(function (c) { return c.source !== "form16"; })[0];
        if (pf && c80.v - pf.value > 0) add("c80", "form16", c80.v - pf.value, "check", "The form’s 80C total of " + money(c80.v) + " less your PF of " + money(pf.value) + " (" + SRC[pf.source] + ").");
        else skipped.push("Form 16: the 80C total includes your PF, and your PF is not known from another source, so other 80C is not offered. Enter it by hand.");
      }
      var rg = validPlain("regime", f16.regime);
      if (rg) add("regime", "form16", rg, "check", "Read from the form; some forms do not state it.");
    }

    // ----- payslip or offer letter (TB.sd.parse result). A month is multiplied by 12.
    var ps = S.payslip && S.payslip.fields ? S.payslip : null;
    if (ps) {
      var mult = ps.basis === "month" ? 12 : 1, Q = ps.fields;
      var q = function (k) { return Q[k] && amt(Q[k].v) != null ? { v: amt(Q[k].v) * mult, c: Q[k].conf === "check" ? "check" : "ok" } : null; };
      var yr = ps.basis === "month" ? "Monthly figure times 12; pay that changes month to month will differ." : "";
      var put = function (key, parts, note, force) {
        var xs = parts.map(q).filter(Boolean);
        if (!xs.length) return;
        add(key, "payslip", xs.reduce(function (t, x) { return t + x.v; }, 0), force || xs.some(function (x) { return x.c === "check"; }) ? "check" : "ok", note);
      };
      put("basic", ["basic", "da"], "Basic plus DA. " + yr);
      put("hra", ["hra"], yr); put("lta", ["lta"], yr); put("food", ["meal"], yr); put("phone", ["tel"], yr);
      put("special", ["special"], "Used by the planner only as a check. " + yr);
      put("bonus", ["bonus"], "Variable pay differs by month, so check it. " + yr, ps.basis === "month");
      put("epfEr", ["epfer"], yr); put("enps", ["npser"], yr); put("gratuity", ["grat"], yr); put("epf", ["epfee"], yr);
      if (ps.basis === "month") put("gross", ["gross"], "Gross of one month times 12. " + yr, true);
      else put("gross", ["gross"], "");
      var ct = Q.ctc && amt(Q.ctc.v) != null ? amt(Q.ctc.v) : null;   // a CTC is always a year
      if (ct != null) add("ctc", "payslip", ct, Q.ctc.conf === "check" ? "check" : "ok", "CTC on the letter (always a year).");
    }

    // ----- rows: the best source, the others kept as alternatives
    var cur = S.current && typeof S.current === "object" ? S.current : {}, rows = [];
    Object.keys(cands).forEach(function (key) {
      var order = PAYKEYS[key] ? ORDER_PAY : ORDER_DEFAULT, list = cands[key].slice().sort(function (a, b) { return order.indexOf(a.source) - order.indexOf(b.source); });
      var top = list[0], old = cur[key] == null || cur[key] === "" ? null : cur[key];
      var oldN = AMOUNT[key] ? amt(old) : old;
      var alts = list.slice(1).filter(function (a) { return a.value !== top.value; }).map(function (a) { return { source: a.source, sourceLabel: SRC[a.source], value: a.value }; });
      rows.push({ key: key, label: LABEL[key] || key, value: top.value, source: top.source, sourceLabel: SRC[top.source], old: oldN, conf: top.conf, note: top.note.trim(),
        same: oldN != null && String(oldN) === String(top.value), conflict: alts.length > 0, alts: alts });
    });
    var ord = Object.keys(LABEL);
    rows.sort(function (a, b) { return ord.indexOf(a.key) - ord.indexOf(b.key); });
    return { rows: rows, skipped: skipped };
  };

  // Rows that should start ticked: they differ from what is saved, are read with confidence and have no rival figure.
  P.importDefault = function (r) { return !r.same && r.conf === "ok" && !r.conflict; };

  var show = function (key, v) { return v == null ? "Blank" : AMOUNT[key] ? money(v) : key === "city" ? (v === "metro" ? "Metro" : "Other city") : key === "regime" ? (v === "old" ? "Old regime" : "New regime") : String(v); };
  P.importShow = show;

  /* ---------- the panel on the report page ---------- */
  P.importPanel = function (root, onDone) {
    var state = { profile: null, form16: null, payslip: null, rows: [], skipped: [], msg: "" };
    var box = document.createElement("section"), id = "pi-" + Math.random().toString(36).slice(2, 7);
    box.className = "pr-sec pi-box"; root.appendChild(box);
    var cur = function () { return TB.pro.store.read(); };
    var remap = function () {
      var m = P.importMap({ profile: state.profile, form16: state.form16, payslip: state.payslip, current: cur() });
      state.rows = m.rows; state.skipped = m.skipped;
    };
    var draw = function () {
      var h = "<h2 class=\"pi-h\">Fill from your documents</h2><p class=\"pr-note\">Offer the planner’s fields from what you already have on this device. Each value shows where it came from and what is saved now; tick the ones you accept. " +
        "Files are read in this browser and nothing is uploaded. This is information, not advice, and a read figure can be wrong, so check each one.</p>" +
        "<p class=\"pi-src\"><button type=\"button\" class=\"btn ghost\" data-pi=\"profile\">Use my saved profile</button> " +
        "<label class=\"btn ghost\">Form 16 PDF <input type=\"file\" accept=\"application/pdf,.pdf\" data-pi=\"f16\" hidden></label> " +
        "<label class=\"btn ghost\">Payslip or offer letter PDF <input type=\"file\" accept=\"application/pdf,.pdf\" data-pi=\"slip\" hidden></label></p>" +
        "<p class=\"pr-note\" role=\"status\" aria-live=\"polite\">" + E(state.msg) + "</p>";
      if (state.skipped.length) h += "<ul class=\"pr-note\">" + state.skipped.map(function (s) { return "<li>" + E(s) + "</li>"; }).join("") + "</ul>";
      if (state.rows.length) {
        h += "<table class=\"pi-t\"><thead><tr><th>Use</th><th>Field</th><th>Source</th><th>Saved now</th><th>From the document</th></tr></thead><tbody>";
        state.rows.forEach(function (r, i) {
          h += "<tr><td><input type=\"checkbox\" id=\"" + id + i + "\" data-row=\"" + E(r.key) + "\"" + (P.importDefault(r) ? " checked" : "") + (r.same ? " disabled" : "") + " aria-label=\"Use " + E(r.label) + "\"></td>" +
            "<td><label for=\"" + id + i + "\">" + E(r.label) + "</label></td><td>" + E(r.sourceLabel) + (r.conf === "check" ? " <b>(check)</b>" : "") + "</td><td>" + E(show(r.key, r.old)) + "</td><td><b>" + E(show(r.key, r.value)) + "</b>" +
            (r.same ? " (same)" : "") + "</td></tr>";
          var n = (r.note ? [r.note] : []).concat(r.alts.map(function (a) { return a.sourceLabel + " says " + show(r.key, a.value) + "."; }));
          if (n.length) h += "<tr class=\"pi-n\"><td></td><td colspan=\"4\">" + n.map(E).join(" ") + "</td></tr>";
        });
        h += "</tbody></table><p><button type=\"button\" class=\"btn\" data-pi=\"apply\">Save the ticked fields</button></p>";
      }
      box.innerHTML = h;
    };
    var loadPdf = function (file, kind) {
      state.msg = "Reading " + file.name + " on this device…"; draw();
      var rd = new FileReader();
      rd.onerror = function () { state.msg = "Could not open that file."; draw(); };
      rd.onload = function () {
        if (!TB.sd || !TB.sd.pdfText) { state.msg = "The PDF reader did not load."; draw(); return; }
        TB.sd.pdfText(new Uint8Array(rd.result)).then(function (r) {
          if (r.text.replace(/\s/g, "").length < 40) { state.msg = "This PDF has no text to read (a scan or photo). The Form 16 and payslip pages explain the options; or type the figures into step 1."; draw(); return; }
          if (kind === "f16") {
            var res = TB.doc.parseForm16(r.text);
            if (res.found < 3) { state.msg = "No Form 16 figures were found in that file."; draw(); return; }
            state.form16 = res; state.msg = "Read " + res.found + " figures from " + file.name + ". Tick what you accept.";
          } else {
            var sp = TB.sd.parse(r.text);
            if (!sp.found) { state.msg = "No pay figures were found in that file."; draw(); return; }
            state.payslip = sp; state.msg = "Read " + sp.found + " figures from " + file.name + (sp.basis === "month" ? " (a month; offered times 12)" : " (a year)") + ". Tick what you accept.";
          }
          remap(); draw();
        }, function (e) { state.msg = e && e.name === "PasswordException" ? "That PDF is password protected. Open it, save an unprotected copy, and try again." : "Could not read that PDF."; draw(); });
      };
      rd.readAsArrayBuffer(file);
    };
    box.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest("[data-pi]"); if (!b) return;
      var k = b.getAttribute("data-pi");
      if (k === "profile") {
        state.profile = TB.profile ? TB.profile.get() : {}; remap();
        state.msg = state.rows.some(function (r) { return r.source === "profile"; }) ? "Read your saved profile." : "Your saved profile has nothing to offer yet.";
        draw();
      } else if (k === "apply") {
        var ch = {}, n = 0;
        box.querySelectorAll("[data-row]:checked").forEach(function (c) {
          var r = state.rows.filter(function (x) { return x.key === c.getAttribute("data-row"); })[0];
          if (r) { ch[r.key] = r.value; n++; }
        });
        if (n) TB.pro.store.patch(ch);
        state.msg = n ? "Saved " + n + (n === 1 ? " field" : " fields") + " to your planner inputs." : "Nothing was ticked, so nothing was saved.";
        remap(); draw(); if (n && onDone) onDone();
      }
    });
    box.addEventListener("change", function (e) {
      var t = e.target; if (!t || !t.getAttribute) return;
      var k = t.getAttribute("data-pi");
      if ((k === "f16" || k === "slip") && t.files && t.files[0]) { loadPdf(t.files[0], k); t.value = ""; }
    });
    draw();
  };
})();
