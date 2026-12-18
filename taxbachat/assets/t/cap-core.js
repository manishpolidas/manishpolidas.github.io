/* CA hand-off pack, the part that does the sums: reads what a "store" holds ({key: the raw string localStorage holds})
   and returns the pack's sections, the documents to bring, an HTML document and spreadsheet rows. It never touches
   localStorage or the page, so tests can call TB.cap.assemble on a fixture. cap-page.js reads, draws and downloads. */
(function () {
  var TB = window.TB, cap = (TB.cap = TB.cap || {});
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function json(raw, d) { if (raw == null) return d; try { var x = JSON.parse(raw); return x == null ? d : x; } catch (e) { return d; } }
  function isObj(x) { return !!x && typeof x === "object" && !Array.isArray(x); }
  function keys(o) { return isObj(o) ? Object.keys(o) : []; }
  function esc(s) { return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function words(slug) { var s = String(slug).replace(/-/g, " "); return s.charAt(0).toUpperCase() + s.slice(1); }
  function clip(s, n) { return String(s == null ? "" : s).replace(/\s+/g, " ").trim().slice(0, n || 200); }
  function num(x) { return TB.tax && TB.tax.parse ? TB.tax.parse(x) || 0 : (+x || 0); }
  function inr(n) { return (n < 0 ? "−₹" : "₹") + Math.abs(Math.round(n)).toLocaleString("en-IN"); }
  cap.inr = inr;

  cap.SECTIONS = [["profile", "Profile"], ["regime", "Regime comparison"], ["scen", "Saved scenarios"], ["audit", "Tax-break audit"],
    ["saved", "Saved calculator results"], ["docs", "Documents to bring"], ["q", "Open questions"]];
  // Calculators whose saved result the pack lists first, in this order.
  cap.FOCUS = ["income-tax-calculator", "old-vs-new", "hra-calculator", "home-loan-tax-calculator", "capital-gains-statement-analyser",
    "share-capital-gains-calculator", "mutual-fund-tax-calculator", "salary-slip-decoder", "form-16-reader", "tds-reconciliation"];
  var PINNED = { "tb-calc": "old-vs-new", "tb-sim": "salary-simulator" };
  var LABEL = { salary: "Gross salary a year", basic: "Basic pay a year", hra: "HRA a year", rent: "Rent paid a year", city: "City",
    age: "Age", regime: "Regime in use", home: "Home-loan interest a year", prin: "Home-loan principal a year", epf: "Your EPF a year",
    res: "Residence for tax", state: "State" };
  var CHOICE = { city: { metro: "Metro", other: "Other city" }, regime: { "new": "New regime", old: "Old regime" }, res: { res: "Resident", nr: "Non-resident" } };
  var ORDER = ["salary", "basic", "hra", "rent", "city", "age", "regime", "home", "prin", "epf", "res", "state"];
  var AMT = { salary: 1, basic: 1, hra: 1, rent: 1, home: 1, prin: 1, epf: 1 };

  cap.dateWords = function (t, off) {
    var d = new Date((t || 0) + (off == null ? 330 : off) * 60000);
    return d.getUTCDate() + " " + MONTHS[d.getUTCMonth()] + " " + d.getUTCFullYear();
  };
  // PAN with the middle hidden: ABCDE1234F becomes ABCXXXXXXF. Anything else keeps its first 3 and last character.
  cap.maskPan = function (p) {
    p = String(p || "").replace(/\s+/g, "").toUpperCase();
    if (!p) return "";
    if (p.length < 6) return new Array(p.length + 1).join("X");
    return p.slice(0, 3) + new Array(p.length - 3).join("X") + p.slice(-1);
  };
  cap.panOk = function (p) { return /^[A-Z]{5}[0-9]{4}[A-Z]$/.test(String(p || "").replace(/\s+/g, "").toUpperCase()); };

  // The profile in use: tb-profile (the live copy), else the active one in tb-profiles. {name, p}
  cap.profile = function (store) {
    var live = json(store["tb-profile"], null), list = json(store["tb-profiles"], []), a = store["tb-profile-active"], act = json(a, a), name = "";
    if (Array.isArray(list)) {
      var cur = list.filter(function (x) { return isObj(x) && x.id === act; })[0] || list[0];
      if (cur) { name = clip(cur.name, 40); if (!isObj(live) && isObj(cur.p)) live = cur.p; }
    }
    return { name: name, p: isObj(live) ? live : {} };
  };
  function show(k, v) {
    if (CHOICE[k]) return CHOICE[k][v] || String(v);
    if (AMT[k]) return inr(num(v));
    if (k === "age") return String(num(v));
    return String(v);
  };

  // Saved calculator results: tb-t-<slug> as {v, at, name, summary}, plus the older pinned keys. Newest focus first.
  // Results of the document readers can carry names and PANs in their summary line.
  var DOCSLUG = /^(form-16-reader|salary-slip-decoder|tds-reconciliation|ais-matcher|capital-gains-statement-analyser)$/;
  var PANG = /\b[A-Za-z]{5}\d{4}[A-Za-z]\b/g;
  cap.activePid = function (store) { var a = json(store["tb-profile-active"], ""); return typeof a === "string" ? a : ""; };
  cap.saved = function (store, tools, o) {
    var out = [], anon = !!(o && o.anon), mask = !!(o && o.maskPan), act = cap.activePid(store);
    var clean = function (s, slug) {
      if (anon && DOCSLUG.test(slug)) return s ? "Result saved (summary left out to remove personal details)" : "";
      return s.replace(PANG, function (m) { return anon ? "[PAN removed]" : mask ? cap.maskPan(m) : m; });
    };
    keys(store).forEach(function (k) {
      var slug = k.indexOf("tb-t-") === 0 && k !== "tb-t-index" && k !== "tb-t-ca-handoff-pack" ? k.slice(5) : PINNED[k];
      if (!slug) return;
      if (PINNED[k] && isObj(json(store["tb-t-" + slug], null))) return;   // the page also keeps its Recent entry: use that one
      var x = json(store[k], null);
      if (!isObj(x)) return;
      if (typeof x.pid === "string" && x.pid && x.pid !== act) return;   // saved under another profile: the tools do not load it either
      var pinned = !!PINNED[k];
      out.push({ slug: slug, name: (tools && tools[slug]) || (!pinned && typeof x.name === "string" && clip(x.name, 80)) || words(slug),
        summary: !pinned && typeof x.summary === "string" ? clean(clip(x.summary, 240), slug) : "", at: +x.at > 0 ? +x.at : 0, v: pinned ? x : isObj(x.v) ? x.v : {} });
    });
    out.sort(function (a, b) {
      var fa = cap.FOCUS.indexOf(a.slug), fb = cap.FOCUS.indexOf(b.slug);
      fa = fa < 0 ? 99 : fa; fb = fb < 0 ? 99 : fb;
      return (fa - fb) || (b.at - a.at) || (a.name < b.name ? -1 : 1);
    });
    return out;
  };
  cap.scenarios = function (store) {
    var o = json(store["tb-scenarios"], null), a = Array.isArray(o) ? o : isObj(o) && Array.isArray(o.list) ? o.list : [], out = [];
    a.forEach(function (e) {
      if (!isObj(e) || typeof e.slug !== "string" || !/^[a-z0-9-]{1,80}$/.test(e.slug) || !clip(e.name, 40)) return;
      var facts = [];
      (Array.isArray(e.facts) ? e.facts : []).slice(0, 6).forEach(function (p) {
        if (Array.isArray(p) && typeof p[0] === "string") facts.push([clip(p[0], 80), typeof p[1] === "number" && isFinite(p[1]) ? p[1] : clip(p[1], 120)]);
      });
      out.push({ slug: e.slug, name: clip(e.name, 40), at: +e.at > 0 ? +e.at : 0, summary: clip(e.summary, 200), facts: facts });
    });
    out.sort(function (p, q) { return q.at - p.at; });
    return out;
  };
  // The audit marks (key tb-audit): {slug: "a" | "n" | "i"}, newest first within each status.
  cap.audit = function (store, breaks) {
    var o = json(store["tb-audit"], null), s = isObj(o) && isObj(o.s) ? o.s : {}, by = { a: [], i: [], n: [] };
    keys(s).forEach(function (k) {
      var e = s[k];
      if (/^[\w-]{1,80}$/.test(k) && isObj(e) && by[e.s]) by[e.s].push({ slug: k, name: (breaks && breaks[k]) || words(k), at: +e.at > 0 ? +e.at : 0 });
    });
    keys(by).forEach(function (k) { by[k].sort(function (p, q) { return q.at - p.at; }); });
    return by;
  };

  // HRA exemption from the profile: the least of the HRA received, rent less 10% of basic, and 50% (metro) or 40% of basic.
  cap.hraExempt = function (p) {
    var basic = num(p.basic), hra = num(p.hra), rent = num(p.rent);
    if (!basic || !hra || !rent) return 0;
    return Math.max(0, Math.min(hra, rent - 0.1 * basic, (p.city === "metro" ? 0.5 : 0.4) * basic));
  };
  // Tax in each regime from the profile alone. null when there is no salary.
  cap.regime = function (p, year) {
    var S = num(p.salary);
    if (!S || !TB.tax || !TB.tax.compute) return null;
    var hra = cap.hraExempt(p), c80 = Math.min(TB.tax.L.c80, num(p.prin) + num(p.epf));
    var base = { age: num(p.age), resident: p.res !== "nr", year: year };
    var nw = TB.tax.compute(Object.assign({ regime: "new", salary: S }, base));
    var od = TB.tax.compute(Object.assign({ regime: "old", salary: Math.max(0, S - hra), dedOld: c80, hp: -num(p.home) }, base));
    return { nw: nw.total, od: od.total, best: od.total < nw.total ? "old" : "new", diff: Math.abs(nw.total - od.total), hra: hra, c80: c80, home: Math.min(TB.tax.L.home24b, num(p.home)) };
  };

  // Documents to bring, from what the profile, saved results and audit show applies. [[document, why]]
  cap.docs = function (p, saved, audit, breaks) {
    var D = [], has = function (re) { return saved.some(function (s) { return re.test(s.slug); }); };
    D.push(["PAN card and Aadhaar", "To log in, e-verify and link your return."]);
    D.push(["Bank account details, with the IFSC code", "For a refund. The account should be validated on the e-filing portal."]);
    D.push(["AIS and Form 26AS from the e-filing portal", "So the income and tax deducted in your return match what the department holds."]);
    var sal = num(p.salary) > 0 || has(/^(salary-slip-decoder|form-16-reader|income-tax-calculator|old-vs-new|salary-simulator)$/);
    if (sal) {
      D.push(["Form 16 (Form 130 from tax year 2026-27) from each employer", "Salary and TDS for the year. Confirm the form name for your year with your employer."]);
      D.push(["Salary slips, March and one other month", "To check allowances and deductions."]);
    }
    D.push(["Bank and post-office interest statements or certificates", "Interest is income even where no TDS was cut."]);
    if (num(p.rent) > 0 || num(p.hra) > 0 || has(/^hra-calculator$|rent/)) {
      D.push(["Rent receipts and the rent agreement", "For an HRA claim."]);
      if (num(p.rent) > 100000) D.push(["Landlord’s name and PAN", "Rent above ₹1 lakh a year; the HRA declaration asks for it."]);
    }
    if (num(p.home) > 0 || num(p.prin) > 0 || has(/^home-loan/)) {
      D.push(["Home-loan interest and principal certificate from the lender", "For interest and principal claims."]);
      D.push(["Sale or possession documents for the house", "Where a home-loan claim is made."]);
    }
    if (p.res === "nr") D.push(["Passport pages and travel dates; foreign tax details", "To settle residential status and any foreign tax credit."]);
    if (has(/capital-gains|share|mutual-fund|sip|crypto|gold|property|esop|rsu/))
      D.push(["Broker or fund capital-gains statements, with buy and sell dates", "To work out gains. Property: sale and purchase deeds, and improvement bills."]);
    if (has(/tds-reconciliation/)) D.push(["Printouts of your TDS match from Form 16, Form 26AS and AIS", "To show how the TDS credit was matched."]);
    (audit.a || []).forEach(function (b) { D.push(["Proof for " + b.name, "You marked this break as applied."]); });
    return D;
  };

  // The pack. o: {name, pan, maskPan, anon, questions, on: {profile, regime, scen, audit, saved, docs, q}}
  // ctx: {now, off, year, tools: {slug: name}, breaks: {slug: name}}
  cap.assemble = function (store, o, ctx) {
    store = store || {}; o = o || {}; ctx = ctx || {};
    var on = o.on || {}, anon = !!o.anon, year = ctx.year || (TB.year ? TB.year() : "2026-27");
    var prof = cap.profile(store), p = prof.p, S = [], sv = cap.saved(store, ctx.tools, { anon: anon, maskPan: o.maskPan }), sc = cap.scenarios(store), au = cap.audit(store, ctx.breaks);
    var want = function (k) { return on[k] !== false; };
    var head = [["Prepared on", cap.dateWords(ctx.now, ctx.off)], ["Tax year", year]];
    if (!anon && clip(o.name, 60)) head.push(["Name", clip(o.name, 60)]);
    var pan = String(o.pan || "").replace(/\s+/g, "").toUpperCase();
    var panBad = !!pan && !cap.panOk(pan);
    if (!anon && pan && !panBad) head.push(["PAN", o.maskPan ? cap.maskPan(pan) : pan]);

    if (want("profile")) {
      var kv = [];
      ORDER.forEach(function (k) {
        if (p[k] == null || p[k] === "" || (anon && k === "state")) return;
        kv.push([LABEL[k], show(k, p[k])]);
      });
      S.push({ id: "profile", title: "Profile" + (!anon && prof.name ? ": " + prof.name : ""), kv: kv, empty: "No profile figures are saved in this browser. Fill in the profile on My TaxBachat." });
    }
    if (want("regime")) {
      var r = cap.regime(p, year), s = { id: "regime", title: "Regime comparison, tax year " + year, empty: "Add a salary to your profile to compare the regimes." };
      if (r) {
        s.table = { head: ["", "New regime", "Old regime"], rows: [["Total tax with cess", inr(r.nw), inr(r.od)]] };
        s.kv = [["Lower of the two", (r.best === "old" ? "Old regime" : "New regime") + ", by " + inr(r.diff)]];
        if (p.regime) s.kv.push(["Regime you noted in your profile", show("regime", p.regime)]);
        s.note = "Worked from the profile only: the standard deduction, " + (r.hra ? "an estimated HRA exemption of " + inr(r.hra) + ", " : "") +
          (r.home ? "home-loan interest of " + inr(r.home) + ", " : "") + (r.c80 ? "EPF and loan principal of " + inr(r.c80) + " under 80C (old regime), " : "") +
          "and no other income or deduction. A chartered accountant will work from your documents.";
      }
      S.push(s);
    }
    if (want("scen")) {
      S.push({ id: "scen", title: "Saved scenarios", empty: "No scenarios are saved. Use “Save as scenario” on a calculator.",
        table: sc.length ? { head: ["Scenario", "Calculator", "Result", "Saved"], rows: sc.map(function (x, i) {
          return [anon ? "Scenario " + (i + 1) : x.name, (ctx.tools && ctx.tools[x.slug]) || words(x.slug),
            x.summary || x.facts.map(function (f) { return f[0] + ": " + (typeof f[1] === "number" ? inr(f[1]) : f[1]); }).join("; ") || "No result saved", x.at ? cap.dateWords(x.at, ctx.off) : ""];
        }) } : null });
    }
    if (want("audit")) {
      var n = au.a.length + au.i.length + au.n.length, rows = [];
      [["a", "Applied"], ["i", "Interested"], ["n", "Not applicable"]].forEach(function (g) { au[g[0]].forEach(function (b) { rows.push([b.name, g[1]]); }); });
      S.push({ id: "audit", title: "Tax-break audit", empty: "No breaks are marked yet. Mark them on the list or on each break’s page.",
        table: n ? { head: ["Break", "Status you set"], rows: rows } : null,
        note: n ? au.a.length + " applied, " + au.i.length + " interested, " + au.n.length + " not applicable." : "" });
    }
    if (want("saved")) {
      S.push({ id: "saved", title: "Saved calculator results", empty: "No calculator results are saved in this browser yet.",
        table: sv.length ? { head: ["Calculator", "Result", "Saved"], rows: sv.map(function (x) { return [x.name, x.summary || "Figures saved, no result line", x.at ? cap.dateWords(x.at, ctx.off) : ""]; }) } : null,
        note: "Where a calculator or tool has no saved state here, it is left out. Re-run it to add it." });
    }
    var docs = cap.docs(p, sv, au);
    if (want("docs")) S.push({ id: "docs", title: "Documents to bring", list: docs.map(function (d) { return d[0] + ". " + d[1]; }), docs: docs });
    if (want("q")) {
      var qs = String(o.questions || "").split(/\n+/).map(function (x) { return clip(x, 300); }).filter(Boolean).slice(0, 30);
      S.push({ id: "q", title: "Open questions for my CA", list: qs, blanks: qs.length ? 0 : 6 });
    }
    return { title: "Tax pack for my chartered accountant", panBad: panBad && !anon, head: head, sections: S, anon: anon, year: year };
  };

  cap.html = function (m) {
    var h = '<div class="cap-doc"><h2 class="cap-t">' + esc(m.title) + "</h2><dl class=\"cap-head\">" +
      m.head.map(function (x) { return "<div><dt>" + esc(x[0]) + "</dt><dd>" + esc(x[1]) + "</dd></div>"; }).join("") + "</dl>";
    m.sections.forEach(function (s) {
      h += '<section class="cap-s" data-s="' + s.id + '"><h3>' + esc(s.title) + "</h3>";
      if (s.kv && s.kv.length) h += '<dl class="cap-kv">' + s.kv.map(function (x) { return "<div><dt>" + esc(x[0]) + "</dt><dd>" + esc(x[1]) + "</dd></div>"; }).join("") + "</dl>";
      if (s.table) h += '<table class="cap-tt"><thead><tr>' + s.table.head.map(function (c) { return "<th>" + esc(c) + "</th>"; }).join("") + "</tr></thead><tbody>" +
        s.table.rows.map(function (r) { return "<tr>" + r.map(function (c) { return "<td>" + esc(c) + "</td>"; }).join("") + "</tr>"; }).join("") + "</tbody></table>";
      if (s.id === "docs") h += '<ul class="cap-ck">' + s.docs.map(function (d) { return "<li><b>" + esc(d[0]) + "</b> " + esc(d[1]) + "</li>"; }).join("") + "</ul>";
      else if (s.list && s.list.length) h += "<ol>" + s.list.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ol>";
      if (s.blanks) { h += '<div class="cap-box">'; for (var i = 0; i < s.blanks; i++) h += "<i></i>"; h += "</div>"; }
      var has = (s.kv && s.kv.length) || s.table || (s.list && s.list.length) || s.blanks;
      if (!has && s.empty) h += '<p class="cap-none">' + esc(s.empty) + "</p>";
      if (s.note) h += '<p class="cap-note">' + esc(s.note) + "</p>";
      h += "</section>";
    });
    return h + '<p class="cap-foot">Made in the browser from figures saved on this device, with TaxBachat (' + esc(TB.site || "") +
      "). Information, not advice. Not an official document: check every figure against your own records and the e-filing portal.</p></div>";
  };

  // Spreadsheet rows with the same content.
  cap.rows = function (m) {
    var R = [[m.title]];
    m.head.forEach(function (x) { R.push(x); });
    m.sections.forEach(function (s) {
      R.push([], [s.title]);
      var had = false;
      (s.kv || []).forEach(function (x) { R.push(x); had = true; });
      if (s.table) { R.push(s.table.head); s.table.rows.forEach(function (r) { R.push(r); }); had = true; }
      if (s.id === "docs") s.docs.forEach(function (d) { R.push(["[ ] " + d[0], d[1]]); had = true; });
      else (s.list || []).forEach(function (x, i) { R.push([(i + 1) + ". " + x]); had = true; });
      if (s.blanks) { R.push(["(space for your questions)"]); had = true; }
      if (!had && s.empty) R.push([s.empty]);
      if (s.note) R.push([s.note]);
    });
    R.push([], ["Information, not advice. Not an official document."]);
    return R;
  };
})();
