/* Payroll declaration helper: the declaration sheet, the proofs to keep, and monthly TDS before and after declaring.
   Fields come from TB.profile (the data-p fields) and from the savings tracker (tb-tracker) in init. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, L = TB.tax.L;

  // Calendar months left in the tax year, this one included: 4 on 11 December (December to March). The date is in India.
  function monthsLeft(iso, year) {
    var y = +iso.slice(0, 4), m = +iso.slice(5, 7), end = parseInt(year, 10) + 1;
    return Math.max(0, Math.min(12, end * 12 + 2 - (y * 12 + m - 1) + 1));
  }
  // Proof season: which declared items have their proof ready, the landlord's PAN, and the employer's proofs date. Kept in this browser.
  var PKEY = "tb-pd-proofs";
  function proofState() {
    try { var o = JSON.parse(localStorage.getItem(PKEY) || "null"); if (o && typeof o === "object" && !Array.isArray(o)) return { t: o.t && typeof o.t === "object" ? o.t : {}, d: typeof o.d === "string" ? o.d : "" }; } catch (e) {}
    return { t: {}, d: "" };
  }
  function saveProofs(o) {
    try { if (!Object.keys(o.t).length && !o.d) localStorage.removeItem(PKEY); else localStorage.setItem(PKEY, JSON.stringify(o)); } catch (e) { if (TB.fullNotice) TB.fullNotice(e); }
  }
  TB.payroll = { monthsLeft: monthsLeft, PKEY: PKEY };

  var PROOF = {
    hra: "Rent receipts or a rent agreement with bank transfers. Landlord’s name, address and PAN if rent is over ₹1,00,000 a year.",
    epf: "Usually already on your payslip. Otherwise the PF statement.",
    prin: "Home-loan certificate from the lender, showing principal and interest.",
    c80x: "Premium receipts, PPF passbook or statement, ELSS statement, school or college fee receipts.",
    nps: "NPS statement or contribution receipt showing your PRAN.",
    enps: "Payslip or NPS statement showing your employer’s contribution. Nothing else is usually asked.",
    d80: "Premium receipt or insurer’s certificate. Not cash, except a small preventive check-up.",
    d80p: "Premium receipt or insurer’s certificate in your name as payer, with your parent’s age proof if they are 60 or older.",
    home: "Interest certificate from the lender. The rules also ask for the lender’s name, address and PAN.",
    lta: "Tickets or boarding passes and the travel bills for the trip.",
    std: "None: it is given automatically."
  };

  // ---- BEGIN round-102 G16. No sums here.
  // The tax year a date falls in: "2027-28" from 1 April 2027.
  function yearOf(iso) { var y = +iso.slice(0, 4) - (+iso.slice(5, 7) < 4 ? 1 : 0); return y + "-" + String(y + 1).slice(2); }
  // Show the boxes for the regime picked. A block holding anything (a link, a saved visit, the profile) always stays in view.
  function typed(el) {
    if (el.type === "checkbox") return el.checked !== el.defaultChecked;
    if (el.classList.contains("seg")) return el.querySelector("button").getAttribute("aria-pressed") !== "true";
    return el.value.trim() !== el.defaultValue && el.value !== "";
  }
  function only(v) {
    var on = [v.regime === "old" ? "old" : "new", v.enps ? "nps" : ""];
    document.querySelectorAll("#tf .pd-if").forEach(function (d) {
      d.hidden = !d.getAttribute("data-if").split("|").some(function (w) { return on.indexOf(w) >= 0; }) &&
        ![].some.call(d.querySelectorAll("input,select,.seg"), typed) && !d.contains(document.activeElement);
    });
  }
  // ---- END round-102 G16

  function tax(base, regime, extra) {
    return TB.tax.compute(Object.assign({ year: TB.year(), regime: regime }, base, extra)).total;
  }

  // ---- round-90 E3: the reader's own proof worksheet, in the order of the table in rule 205(2) of the Income-tax Rules,
  // 2026: 1 rent ("Name, address and Permanent Account Number of the landlord or landlords, where the aggregate rent paid
  // during the tax year exceeds ₹ 100000 and relationship with the landlord, if any"), 2 leave travel ("Evidence of
  // expenditure"), 3 house-property interest ("Name, address and Permanent Account Number of the lender"), 4 Chapter VIII
  // ("Evidence of investment or expenditure"). The html holds blanks (.pd-w); render() fills them with textContent, so
  // typed names and PANs are never in the result, a link, saved data, copied text or the CSV.
  var BLANK = "____________", PAN_RENT = 100000, WIDS = ["w_ln", "w_la", "w_lp", "w_lr", "w_bn", "w_ba", "w_bp"];
  function said(v, k) { return String(v[k] == null ? "" : v[k]).replace(/\s+/g, " ").trim(); }
  function pan(s) { return s.replace(/\s/g, "").toUpperCase(); }
  function panOk(s) { return /^[A-Z]{5}[0-9]{4}[A-Z]$/.test(pan(s)); }
  // c: { old, left, paid, afterAnn, afterWith, items: plist, ticks }
  function sheet(v, c) {
    var by = {}, miss = [], drop = {}, any = 0, out = [];
    c.items.forEach(function (x) { by[x.k] = x; });
    function gap(id) { return "<span class=\"pd-w\" lang=\"en-IN\" data-w=\"" + id + "\">" + BLANK + "</span>"; }
    function dl(a) { return "<dl>" + a.map(function (r) { return "<dt>" + r[0] + "</dt><dd>" + r[1] + "</dd>"; }).join("") + "</dl>"; }
    function need(k, what) { miss.push(what); drop[k] = 1; }
    function panNeed(k, id, who, ticked) {
      var s = said(v, id);
      if (s ? !panOk(s) : !ticked) need(k, who + "’s PAN" + (s ? ": check it. A PAN is 5 letters, 4 digits and 1 letter" : ""));
    }
    function st(k) { return by[k].ok ? "Ready (ticked above)" : "Not ticked yet"; }
    if (by.hra) {
      any = 1;
      var over = v.rent > PAN_RENT, rows = [["Rent for the year", M(v.rent)], ["Landlord’s name", gap("w_ln")], ["Address", gap("w_la")],
        ["PAN", gap("w_lp")], ["Relationship", gap("w_lr")], ["Rent receipts or agreement", st("hra")]];
      if (over) {
        if (!said(v, "w_ln")) need("hra", "Landlord’s name");
        if (!said(v, "w_la")) need("hra", "Landlord’s address");
        panNeed("hra", "w_lp", "Landlord", c.ticks.pan);
        if (!said(v, "w_lr")) need("hra", "Whether the landlord is related to you");
      }
      if (!by.hra.ok) need("hra", "Rent receipts or the rent agreement");
      out.push("<b>House rent allowance</b>" + dl(rows) + (over ? "" : "<p class=\"small\">Rent is not over " + M(PAN_RENT) + " for the year, so the rule does not ask for the landlord’s PAN. Your employer may still ask for these details.</p>"));
    } else out.push("<b>House rent allowance</b><p class=\"small\">No claim entered. It needs both HRA and rent.</p>");
    if (by.lta) {
      any = 1; if (!by.lta.ok) need("lta", "Leave travel tickets and bills");
      out.push("<b>Leave travel</b>" + dl([["Amount claimed", M(v.lta)], ["Tickets and bills", st("lta")]]));
    } else out.push("<b>Leave travel</b><p class=\"small\">No claim entered.</p>");
    if (by.home) {
      any = 1;
      if (!said(v, "w_bn")) need("home", "Lender’s name");
      if (!said(v, "w_ba")) need("home", "Lender’s address");
      panNeed("home", "w_bp", "Lender", false);
      if (!by.home.ok) need("home", "Interest certificate from the lender");
      out.push("<b>Home-loan interest</b>" + dl([["Interest for the year", M(v.home)], ["Lender’s name", gap("w_bn")], ["Address", gap("w_ba")], ["PAN", gap("w_bp")], ["Interest certificate", st("home")]]));
    } else out.push("<b>Home-loan interest</b><p class=\"small\">No claim entered.</p>");
    var DED = [["prin", "Home-loan principal", v.prin, "Principal certificate from the lender"], ["c80x", "Other 80C items (now section 123)", v.c80x, "Receipts or statements for your 80C items"],
      ["nps", "Your own NPS", v.nps, "NPS receipt or statement"], ["d80", "Health insurance, self and family", v.d80, "Health insurance receipt, self and family"],
      ["d80p", "Health insurance, parents", v.d80p, "Health insurance receipt, parents"]].filter(function (x) { return by[x[0]]; });
    var own = [["epf", "Your PF", v.epf], ["enps", "Employer’s NPS", v.enps]].filter(function (x) { return by[x[0]]; });
    DED.forEach(function (x) { any = 1; if (!by[x[0]].ok) need(x[0], x[3]); });
    if (own.length) any = 1;
    out.push("<b>Deductions (Chapter VIII)</b>" + (DED.length || own.length ? dl(DED.map(function (x) { return [x[1], M(x[2]) + ". Receipt: " + st(x[0]).toLowerCase()]; })
      .concat(own.map(function (x) { return [x[1], M(x[2]) + ". Payroll usually has this already"]; }))) : "<p class=\"small\">No claim entered.</p>"));

    // Tax at risk: the page's own working with every claim that still misses something left out together.
    var gone = Object.keys(drop).length, risk = gone ? Math.max(0, c.afterWith(drop) - c.afterAnn) : 0, w = c.afterAnn + risk;
    var riskM = c.left ? R((Math.max(0, w - c.paid) - Math.max(0, c.afterAnn - c.paid)) / c.left) : 0, line;
    if (!any) line = "Enter a claim above, such as rent or 80C, to fill this worksheet.";
    else if (!gone) line = "<b>Nothing is missing</b> from this list. Your employer may still ask for more.";
    else if (!risk) line = c.old ? "On these figures the missing items do not change your tax for the year." : "In the new regime these claims do not lower your tax, so no extra TDS is at risk. They matter only if you use the old regime.";
    else line = "<b>At risk: about " + M(risk) + " more tax for the year</b> if payroll drops every claim with something missing." +
      (!c.left ? " No months are left, so claim what you are due in your return." : riskM ? " That is about " + M(riskM) + " more TDS a month over " + c.left + " month" + (c.left > 1 ? "s" : "") + "." : " The TDS already cut covers it, so your monthly TDS may not rise, but your refund would be smaller.");
    return { n: { missing: miss.length, risk: risk, riskM: riskM }, miss: miss, html: "<div lang=\"en-IN\"><div class=\"pd-ws\"><h3>My proof worksheet</h3><p class=\"small\"><b>My own notes, not Form 124.</b> Do not hand this in as the form. Copy the details into the form or portal your employer gives you.</p>" +
      "<ol>" + out.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ol>" +
      (miss.length ? "<p><b>Still missing</b></p><ul class=\"bullets\">" + miss.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>" : "") + "<p>" + line + "</p></div>" +
      (gone && risk ? "<p class=\"small\">Can’t get a proof in time? See <a href=\"" + TB.base + "proof-gap-rescue/\">what you can still fix or claim later</a>.</p>" : "") + "</div>" };
  }
  function fillSheet(v) {
    document.querySelectorAll("#tx .pd-w").forEach(function (el) {
      var k = el.getAttribute("data-w"), s = said(v, k);
      if (s) el.textContent = /p$/.test(k) ? pan(s) : s;
    });
  }
  function printSheet() {
    var doc = document.querySelector("#tx .pd-ws"), box = document.createElement("div"); if (!doc) return;
    var end = function () { document.body.classList.remove("pd-one"); box.remove(); window.removeEventListener("afterprint", end); };
    box.id = "pd-print"; box.appendChild(doc.cloneNode(true)); document.body.appendChild(box); document.body.classList.add("pd-one");
    window.addEventListener("afterprint", end); window.print();
  }
  if (typeof document !== "undefined") document.addEventListener("click", function (e) { if (e.target && e.target.id === "pd-go") printSheet(); });
  // ---- end round-90 E3

  function calc(v) {
    var salary = v.salary;
    if (!salary) return { empty: true, emptySub: "Enter your gross salary to see the sheet." };
    var year = TB.year(), left;
    // Round 102 G16: once the newest year on the site is over (from 1 April 2027), a declaration is for the year that has begun.
    // Its rates are not known here, so the sums stay on `year` and the result says so.
    var now = v._today || TB.todayIST(), roll = year === TB.years[0] && yearOf(now) > year ? yearOf(now) : "";
    if (v._given.months) left = v.months; else left = monthsLeft(now, roll || year);
    if (!left) roll = "";
    // A minus sign is read as 0 by the number parser, so look at what was typed.
    var raw = typeof document !== "undefined" && document.getElementById("months"), neg = !!(raw && v._given.months && /^\s*[-\u2212(]/.test(raw.value));
    if (neg || v._negMonths || !(left >= 0) || left > 12) return { verdict: "Check the months left", sub: "Months left should be from 0 to 12. Leave it blank to count from today’s date." };
    var elapsed = 12 - left, old = v.regime === "old";
    // A typed basic pay is used as typed, 0 included (then no HRA is exempt and employer NPS gets no room); only a
    // blank field is taken as 40% of the salary.
    var basic = v._given.basic ? v.basic : R(salary * 0.4);
    var age = v.age;

    // Each item: what you declare, what counts in the chosen regime, the limit.
    var hraEx = 0, hraBy = "";
    if (v.hra && v.rent) {
      var a = v.hra, b = Math.max(0, v.rent - 0.1 * basic), c = basic * (v.city === "other" ? 0.4 : 0.5);
      hraEx = R(Math.min(a, b, c));
    }
    // Your own NPS: ₹50,000 under 80CCD(1B), the rest under 80CCD(1) up to 10% of basic, inside the 80C limit (TB.tax.npsOwn).
    var sp = TB.tax.npsOwn(v.nps, L.enpsOld * basic, v.epf + v.prin + v.c80x), ccd1 = sp.ccd1;
    var c80d = sp.c80, nps = sp.b1;
    var lim80 = (age >= 60 || v.sr) ? L.d80Senior : L.d80, lim80p = v.srp ? L.d80Senior : L.d80;
    var d80 = Math.min(lim80, v.d80), d80p = Math.min(lim80p, v.d80p);
    var home = Math.min(L.home24b, v.home), lta = v.lta;
    var enpsCap = R(basic * (old ? L.enpsOld : L.enpsNew)), enps = Math.min(v.enps, enpsCap);

    var rows = [];
    function add(k, name, declared, counts, limit, oldOnly) {
      if (!declared && k !== "std") return;
      rows.push([name, declared, oldOnly && !old ? 0 : counts, oldOnly && !old ? "Old regime only" : limit, PROOF[k]]);
    }
    add("std", "Standard deduction", old ? L.stdOld : L.stdNew, old ? L.stdOld : L.stdNew, "₹" + (old ? "50,000" : "75,000") + " a year, given automatically");
    add("enps", "Employer’s NPS", v.enps, enps, (old ? "10%" : "14%") + " of basic pay and DA: " + M(enpsCap));
    add("hra", "HRA, rent paid " + M(v.rent), v.rent, hraEx, "Least of HRA received, rent less 10% of basic, " + (v.city === "other" ? "40%" : "50%") + " of basic", true);
    add("epf", "80C: your PF", v.epf, v.epf, "All 80C items together up to " + M(L.c80), true);
    add("prin", "80C: home-loan principal", v.prin, v.prin, "Within the same " + M(L.c80), true);
    add("c80x", "80C: other items", v.c80x, v.c80x, "Within the same " + M(L.c80), true);
    add("nps", "Your own NPS, 80CCD(1B)", v.nps, nps + ccd1, ccd1 || v.nps > L.nps1b ? "Up to " + M(L.nps1b) + " under 80CCD(1B); the rest under 80CCD(1), up to 10% of basic (" + M(L.enpsOld * basic) + "), within the same " + M(L.c80) + " as 80C" : "Up to " + M(L.nps1b) + ", over and above 80C", true);
    add("d80", "Health insurance, 80D: self and family", v.d80, d80, "Up to " + M(lim80), true);
    add("d80p", "Health insurance, 80D: parents", v.d80p, d80p, "Up to " + M(lim80p), true);
    add("home", "Home-loan interest", v.home, home, "Up to " + M(L.home24b) + " for a home you live in", true);
    add("lta", "Leave travel allowance", v.lta, lta, "Actual fare for trips in India; usually two in a block of four years", true);
    // The 80C items are capped together: show the part that counts on the 80C lines.
    if (old && v.epf + v.prin + v.c80x + ccd1 > L.c80) {
      var over = v.epf + v.prin + v.c80x + ccd1 - L.c80;
      rows.push(["80C above the limit", 0, -over, "Counts for nothing", "None: do not declare more than " + M(L.c80) + "."]);
    }

    var counted = rows.reduce(function (s, r) { return s + (typeof r[2] === "number" ? r[2] : 0); }, 0);

    // Tax. Before: what payroll uses with no declaration, but with employer NPS. After: everything counted.
    var base = { salary: salary, age: age };
    var enpsFor = function (rg) { return Math.min(v.enps, R(basic * (rg === "old" ? L.enpsOld : L.enpsNew))); };
    var beforeAnn = old ? tax(base, "old", { dedOld: enpsFor("old") }) : tax(base, "new", { dedNew: enpsFor("new") });
    var afterOld = tax({ salary: salary - hraEx - lta, age: age }, "old", { dedOld: c80d + nps + d80 + d80p + enpsFor("old"), hp: -home });
    var afterNew = tax(base, "new", { dedNew: enpsFor("new") });
    var afterAnn = old ? afterOld : afterNew;
    var bm = R(beforeAnn / 12);
    var paid = v._given.paid ? v.paid : R(beforeAnn / 12 * elapsed);
    var remBefore = Math.max(0, beforeAnn - paid), remAfter = Math.max(0, afterAnn - paid);
    var nowM = left ? R(remBefore / left) : 0, aftM = left ? R(remAfter / left) : 0;
    var saveM = nowM - aftM, saveY = beforeAnn - afterAnn;
    var best = afterOld < afterNew ? "old" : "new";

    // Proofs: for each declared item, the extra tax for the year if it is not proven (the same working with that item left out).
    function afterWith(d) {
      if (!old) return tax(base, "new", { dedNew: d.enps ? 0 : enpsFor("new") });
      var c = Math.min(L.c80, (d.epf ? 0 : v.epf) + (d.prin ? 0 : v.prin) + (d.c80x ? 0 : v.c80x) + (d.nps ? 0 : ccd1));
      return tax({ salary: salary - (d.hra ? 0 : hraEx) - (d.lta ? 0 : lta), age: age }, "old",
        { dedOld: c + (d.nps ? 0 : nps) + (d.d80 ? 0 : d80) + (d.d80p ? 0 : d80p) + (d.enps ? 0 : enpsFor("old")), hp: -(d.home ? 0 : home) });
    }
    var ps = v._proofs || proofState(), pt = ps.t || {}, today = v._today || TB.todayIST();
    var PITEMS = [["hra", "HRA: rent receipts", v.hra && v.rent, true], ["epf", "80C: your PF", v.epf, true], ["prin", "80C: home-loan principal", v.prin, true],
      ["c80x", "80C: other items", v.c80x, true], ["nps", "Your own NPS, 80CCD(1B)", v.nps, true], ["enps", "Employer’s NPS", v.enps, false],
      ["d80", "80D: self and family", v.d80, true], ["d80p", "80D: parents", v.d80p, true], ["home", "Home-loan interest", v.home, true], ["lta", "Leave travel allowance", v.lta, true]];
    var pf = {}, plist = PITEMS.filter(function (x) { return x[2] > 0; }).map(function (x, i) {
      var d = {}; d[x[0]] = 1;
      var extra = !old && x[3] ? 0 : Math.max(0, afterWith(d) - afterAnn);
      pf[x[0]] = extra;
      return { k: x[0], name: x[1], extra: extra, none: !old && x[3], ok: !!pt[x[0]], i: i };
    });
    plist.sort(function (a, b) { return (a.ok - b.ok) || (a.i - b.i); });
    var pReady = plist.filter(function (x) { return x.ok; }).length, pText = "Proofs ready: " + pReady + " of " + plist.length;
    var pDays = null, pDate = "";
    if (ps.d && /^\d{4}-\d{2}-\d{2}$/.test(ps.d)) {
      pDays = Math.round((Date.parse(ps.d + "T00:00:00Z") - Date.parse(today + "T00:00:00Z")) / 864e5);
      pDate = pDays < 0 ? "Date passed: you can still claim what you are due in your income tax return, with the documents."
        : pDays === 0 ? "The proofs date is today." : pDays + " day" + (pDays === 1 ? "" : "s") + " left to the proofs date.";
    }
    var pOpen = plist.filter(function (x) { return !x.ok; }).reduce(function (s2, x) { return s2 + x.extra; }, 0);
    var phtml = "<h3>Proofs</h3><p><b id=\"pdpcount\">" + pText + "</b>" + (plist.length ? "" : ". Declare an item above to track its proof") + "</p>" +
      "<div class=\"fld\"><label for=\"pddate\">Employer’s proof date <small>Optional. Your employer sets the date and which proofs it accepts.</small></label>" +
      "<input type=\"date\" id=\"pddate\" data-nosave" + (ps.d ? " value=\"" + ps.d.replace(/[^0-9-]/g, "") + "\"" : "") + "></div>" +
      (pDate ? "<p class=\"small\" id=\"pdpdate\">" + pDate + "</p>" : "") +
      "<ul class=\"pd-chk\" id=\"pdproofs\">" + plist.map(function (x) {
        var eff = x.none ? "no effect in the new regime" : !x.extra ? "no effect on these figures"
          : "if not proven, about " + M(x.extra) + " more tax for the year" + (left ? ", " + M(R(x.extra / left)) + " a month over " + left + " month" + (left > 1 ? "s" : "") : "");
        var pan = x.k === "hra" && old && v.rent > 100000
          ? "<br><label><input type=\"checkbox\" data-pf=\"pan\" data-nosave" + (pt.pan ? " checked" : "") + "> <span>Landlord’s PAN in hand</span></label>" +
            (pt.pan ? "" : " <b>Rent over ₹1 lakh a year:</b> without the landlord’s PAN, payroll may refuse the HRA claim.") : "";
        return "<li><label><input type=\"checkbox\" data-pf=\"" + x.k + "\" data-nosave" + (x.ok ? " checked" : "") + "> <span><b>" + x.name + "</b>: proof ready " +
          "<span class=\"mu\">(" + eff + ")</span></span></label>" + pan + "</li>";
      }).join("") + "</ul>" +
      (pOpen && old ? "<p class=\"small\">Not yet ready: about " + M(pOpen) + " more tax for the year if none of these is proven (each figure above is on its own).</p>" : "") +
      "<p class=\"small mu\">Your employer sets the date and which proofs it accepts. An estimate, not your payslip.</p>";

    // round-90 E3: only when asked for, or once one of its fields is filled.
    var ws = v.ws || WIDS.some(function (k) { return said(v, k); }) ? sheet(v, { old: old, left: left, paid: paid, afterAnn: afterAnn, afterWith: afterWith, items: plist, ticks: pt }) : null;

    var verdict, sub;
    if (!left) { verdict = "The tax year is over"; sub = "No months are left to spread TDS. Claim what you are due in your income tax return."; }
    else {
      verdict = saveM > 0 ? "Declaring cuts your monthly TDS by about <em>" + M(saveM) + "</em>" : "Monthly TDS stays near <em>" + M(nowM) + "</em>";
      sub = "Over " + left + " month" + (left > 1 ? "s" : "") + ": " + M(nowM) + " a month now, " + M(aftM) + " a month after declaring. " +
        (old ? "" : "In the new regime nearly nothing counts beyond the standard deduction and employer NPS, so declaring changes little. ") +
        (afterOld === afterNew ? "For the full year the two regimes cost the same on these figures." : "For the full year the " + (best === "old" ? "old" : "new") + " regime costs less, by " + M(Math.abs(afterOld - afterNew)) + " on these figures.");
    }
    var rollText = !roll ? "" : "This is for tax year " + roll + ", worked on " + year + " rates and limits: this page does not have those for " + roll + " yet, so your TDS may differ." +
      (v._given.months || v._given.paid ? " Check that the months left and TDS you typed are for " + roll + "." : "");
    var hint = "";
    if (old && v.rent > 100000 && v.hra) hint += "<b>Rent over ₹1 lakh a year:</b> give your landlord’s name, address and PAN with the rent receipts. ";
    if (v.hra && !v.rent && old) hint += "<b>HRA with no rent:</b> without rent you get no HRA exemption. ";
    if (old && paid > afterAnn && left) hint += "<b>You may have paid more than needed:</b> the extra can come back as a refund in your return. ";
    if (!old && (v.hra || v.c80x || v.nps || v.d80 || v.home || v.lta || v.prin)) hint += "<b>Items left out:</b> in the new regime HRA, 80C, 80D, your own NPS, home-loan interest and LTA do not count. Switch the regime to compare. ";
    if (!v._given.paid && elapsed) hint += "TDS so far is a guess. Put the figure from your payslip for a sharper estimate.";

    var checks = [
      ["Fill in the declaration (Form 124, earlier Form 12BB) at the start of the year, with your regime", "April to June, usually. Your employer sets the date."],
      ["Keep rent receipts and the landlord’s PAN if rent is over ₹1 lakh a year", "Proofs: January to February. Your employer sets the date."],
      ["Gather premium receipts, PPF and ELSS statements, fee receipts", "Proofs: January to February. Your employer sets the date."],
      ["Get the home-loan interest certificate from your lender", "Usually available after 31 March; ask for a provisional one for payroll."],
      ["Get your NPS statement for your own contribution", "Before the proofs date; invest before 31 March for the year to count."],
      ["Keep LTA tickets and bills", "With the proofs, if your employer allows LTA in the year."],
      ["Check the March payslip against the sheet", "After March. Claim anything missed in your return."]
    ];
    var html = "<h3>Proof checklist</h3><ul class=\"pd-chk\">" + checks.map(function (c) {
      return "<li><label><input type=\"checkbox\"> <span>" + c[0] + " <span class=\"mu\">(" + c[1] + ")</span></span></label></li>";
    }).join("") + "</ul>";

    var tcsv = [["Item", "Declared", "Counts", "Limit", "Proof usually asked"]].concat(rows.map(function (r) { return [r[0], r[1], r[2], r[3], r[4]]; }));
    tcsv.push(["Total that counts", "", counted, "", ""], [], ["Monthly TDS", "Now", "After declaring"], ["Per month, " + left + " months left", nowM, aftM],
      ["Tax for the year, old regime", afterOld], ["Tax for the year, new regime", afterNew]);

    return {
      verdict: verdict, sub: sub,
      cmp: left ? [
        { label: "Monthly TDS now", value: nowM, bar: 1 },
        { label: "After declaring", value: aftM, win: aftM < nowM, bar: nowM ? Math.min(1, aftM / nowM) : 0 }
      ] : null,
      table: { head: ["Item", "You declare", "Counts", "Limit", "Proof usually asked"], rows: rows, foot: ["Total that counts", "", counted, "", ""] },
      rows: [["Tax for the year, no declaration", beforeAnn], ["Tax for the year, after declaring", afterAnn], ["Old regime, after declaring", afterOld], ["New regime", afterNew],
        ["TDS assumed paid so far", paid]],
      hint: hint,
      html: "<p class=\"small\">Months left in the tax year: <b>" + left + "</b>.</p>" + (ws ? ws.html : "") + phtml + html,
      proofs: { text: pText, date: pDate }, ws: ws, roll: rollText,
      work: [
        ["HRA exemption", old ? "Least of HRA " + M(v.hra) + ", rent less 10% of basic " + M(R(Math.max(0, v.rent - 0.1 * basic))) + ", " + (v.city === "other" ? "40%" : "50%") + " of basic " + M(R(basic * (v.city === "other" ? 0.4 : 0.5))) : "Not in the new regime", old ? hraEx : 0],
        ["Old regime deductions", "80C " + M(c80d) + " + NPS " + M(nps) + " + 80D " + M(d80 + d80p) + " + employer NPS " + M(enpsFor("old")), c80d + nps + d80 + d80p + enpsFor("old")],
        ["Tax now, whole year", "Standard deduction and employer NPS only, regime chosen", beforeAnn],
        ["Tax after declaring, whole year", "All items that count", afterAnn],
        ["TDS paid so far", v._given.paid ? "As you entered" : "Even spread of the tax now over " + elapsed + " month" + (elapsed === 1 ? "" : "s"), paid],
        ["Monthly TDS after declaring", "Tax left over " + left + " month" + (left === 1 ? "" : "s"), aftM]
      ],
      notes: ["Information, not advice: your employer’s payroll works the final TDS from its own records and the form you give it.",
        "Form 124 (earlier Form 12BB; your employer may use its own version). Limits are the site’s figures for the year shown; see sources.",
        "Items that do not count in your regime are listed at zero so you can see what you would leave out."],
      n: { counted: counted, hraEx: hraEx, c80: c80d, nps: nps, d80: d80, d80p: d80p, home: home, enps: enps, left: left, beforeAnn: beforeAnn,
        afterAnn: afterAnn, afterOld: afterOld, afterNew: afterNew, paid: paid, nowM: nowM, aftM: aftM, saveM: saveM, saveY: saveY, bm: bm, rows: rows.length,
        pReady: pReady, pTotal: plist.length, pf: pf, pDays: pDays },
      share: "I worked out my payroll investment declaration for the tax year.",
      csv: tcsv
    };
  }

  // Fill what is blank from the savings tracker: this year's plan for the active profile.
  function fromTracker(ctx) {
    var s = function (k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } };
    var all = s("tb-tracker"), act = s("tb-profile-active"), y = TB.year();
    var e = all && all[y] && typeof all[y] === "object" ? all[y][act] || all[y][Object.keys(all[y])[0]] : null;
    if (!e || !e.v) return;
    var changed = false, get = function (k) { var r = e.v[k]; if (!r) return 0; var p = r.plan != null && r.plan !== "" ? +r.plan : +r.done; return p > 0 ? p : 0; };
    var set = function (id, n) {
      var el = document.getElementById(id);
      if (!el || !n || el.value.trim()) return;
      el.value = TB.inr ? n.toLocaleString("en-IN") : String(n);
      el.dispatchEvent(new Event("input", { bubbles: true })); changed = true;
      var fold = el.closest("details"); if (fold) fold.open = true;   // round 102 G16: a filled box is never out of sight
    };
    var epf = TB.tax.parse((TB.profile.get() || {}).epf) || 0, prin = TB.tax.parse((TB.profile.get() || {}).prin) || 0;
    set("c80x", Math.max(0, get("c80") - epf - prin));
    set("nps", get("nps")); set("d80", get("d80")); set("d80p", get("d80p")); set("home", get("home"));
    if (changed && ctx && ctx.update) ctx.update();
  }

  // Ticks and the date are saved as they change; the page's Reset clears them.
  function render(r, v, ctx) {
    var box = document.getElementById("tx");
    only(v);   // round 102 G16
    // Which year this is for, under the answer. English on every language version, so it has its own element.
    var rl = document.getElementById("pd-roll"), ts = document.getElementById("tsub");
    if (!rl && r.roll && ts) { rl = document.createElement("p"); rl.id = "pd-roll"; rl.className = "small"; rl.lang = "en-IN"; ts.parentNode.insertBefore(rl, ts.nextSibling); }
    if (rl) { rl.textContent = r.roll || ""; rl.hidden = !r.roll; }
    // round-90 E3. The print button sits in the form: leaving a field redraws the result, which would lose a click on a button there.
    var go = document.getElementById("pd-go"); if (go) go.hidden = !r.ws;
    if (r.ws) fillSheet(v);
    if (!box || r.empty) return;
    box.querySelectorAll("input[data-pf]").forEach(function (cb) {
      cb.addEventListener("change", function () {
        var o = proofState(), k = cb.getAttribute("data-pf");
        if (cb.checked) o.t[k] = 1; else delete o.t[k];
        saveProofs(o); ctx.update();
        var again = document.querySelector('#tx input[data-pf="' + k + '"]'); if (again) again.focus();
      });
    });
    var dt = document.getElementById("pddate");
    if (dt) dt.addEventListener("change", function () {
      var o = proofState(); o.d = /^\d{4}-\d{2}-\d{2}$/.test(dt.value) ? dt.value : "";
      saveProofs(o); ctx.update();
      var again = document.getElementById("pddate"); if (again) again.focus();
    });
  }

  TB.tool({ calc: calc, init: fromTracker, render: render, reset: function () { try { localStorage.removeItem(PKEY); } catch (e) {} } });
})();
