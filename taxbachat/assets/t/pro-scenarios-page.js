/* Compare your tax plan scenarios: the form, the side-by-side report, and the link with the other planning pages
   (localStorage "tb-pro" in, "tb-pro-scenarios" out). The sums are in pro-scenarios.js (TB.pro.scenarios).
   A scenario is Today with a few levers changed: a blank lever means "as Today". */
(function () {
  var T = TB.T, M = T.money, R = Math.round, P = TB.pro, esc = TB.esc || function (s) { return s; };
  var SHARED = ["ctc", "basic", "hra", "lta", "food", "phone", "car", "enps", "epfEr", "epf", "gratuity", "rent", "city", "age", "regime", "d80self", "d80par", "parSenior", "c80", "nps1b",
    "homeInt", "homePrin", "spouseIncome"];
  var NUMS = ["ctc", "inc", "bonusX", "enps", "food", "lta", "car", "rent", "homeInt", "homePrin", "c80", "d80self", "nps1b", "swM", "ctc2", "spouseIncome"], TEXTS = ["regime", "city"];
  var SC = ["scRise"];
  [1, 2, 3].forEach(function (n) { SC.push("sc" + n + "on", "sc" + n + "name"); NUMS.concat(TEXTS).forEach(function (k) { SC.push("sc" + n + k); }); });
  var DEF = { city: "metro", regime: "best", sc1regime: "same", sc2regime: "same", sc3regime: "same", sc1city: "same", sc2city: "same", sc3city: "same" };
  var LINK = location.search.length > 1, TOUCH = false, CHOSEN = 0;   // opened from a shared link: its values win this visit; nothing is saved until you edit
  var ctxRef = null;

  function setField(form, k, val) {
    var el = form.querySelector("#" + k), sg = form.querySelector("[data-seg=\"" + k + "\"]");
    if (el && el.type === "checkbox") el.checked = !!val;
    else if (el) el.value = typeof val === "number" && !el.hasAttribute("data-dec") ? val.toLocaleString("en-IN") : val;
    else if (sg) [].forEach.call(sg.querySelectorAll("button"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-v") === String(val) ? "true" : "false"); });
  }
  function readSaved() { try { var o = JSON.parse(localStorage.getItem("tb-pro-scenarios") || "{}"); return o && typeof o === "object" ? o : {}; } catch (e) { return {}; } }
  function prefill(form) {
    if (LINK) return;
    var s = P.store.read();
    SHARED.concat(SC).forEach(function (k) { if (s[k] !== undefined && s[k] !== null && s[k] !== "") setField(form, k, s[k]); });
    CHOSEN = +readSaved().chosen || 0;
  }
  // The levers a scenario sets: typed numbers (0 counts) and chosen segments other than "same".
  function overOf(v, n) {
    var o = {};
    NUMS.forEach(function (k) { var id = "sc" + n + k; if (v._given && v._given[id]) o[k] = v[id]; });
    TEXTS.forEach(function (k) { var x = v["sc" + n + k]; if (x && x !== "same") o[k] = x; });
    return o;
  }
  function todayOf(v) {
    var g = v._given || {}, t = {};
    ["ctc", "basic", "hra", "lta", "food", "phone", "car", "enps", "epfEr", "epf", "gratuity", "rent", "age", "d80self", "d80par", "c80", "nps1b", "homeInt", "homePrin", "spouseIncome"]
      .forEach(function (k) { t[k] = g[k] ? v[k] : ""; });
    t.city = v.city; t.regime = v.regime; t.parSenior = !!v.parSenior;
    return t;
  }
  function listOf(v) {
    var out = [];
    [1, 2, 3].forEach(function (n) { if (v["sc" + n + "on"]) out.push({ n: n, name: (v["sc" + n + "name"] || "").trim() || "Scenario " + n, over: overOf(v, n) }); });
    return out;
  }

  function save(v, r) {
    if (LINK || !TOUCH) return;
    try {
      var ch = {};
      SHARED.forEach(function (k) {
        if (typeof v[k] === "boolean") ch[k] = v[k];
        else if (typeof v[k] === "string") ch[k] = v[k] === DEF[k] && !(k in P.store.read()) ? "" : v[k];
        else ch[k] = v._given && v._given[k] ? v[k] : undefined;
      });
      SC.forEach(function (k) {
        if (typeof v[k] === "boolean") ch[k] = v[k];
        else if (typeof v[k] === "string") ch[k] = v[k] === DEF[k] ? "" : v[k];
        else ch[k] = v._given && v._given[k] ? v[k] : undefined;
      });
      if (+ch.ctc > 0) ch.gross = undefined;
      P.store.patch(ch);
      if (r && !r.empty) {
        var x = r.res, pro = x.pro, list = x.all.map(function (a, k) {
          var inp = k ? listOf(v)[k - 1].over : {};
          return { name: a.name, inputs: inp, result: { tax: a.tax, taxNew: a.taxNew, taxOld: a.taxOld, regime: a.used, takeHomeM: a.takeHomeM, locked: a.locked, wealth: a.wealth, tax3: a.tax3 } };
        });
        var out = pro ? { v: 1, at: pro.at, year: pro.year, regime: pro.regime, saving: pro.saving, headline: pro.headline, actions: pro.actions, list: list, chosen: x.chosen }
          : { v: 1, at: new Date().toISOString().slice(0, 10), year: x.year, regime: x.today.used, saving: 0, headline: "Scenarios compared; none chosen yet.", actions: [], list: list, chosen: null };
        localStorage.setItem("tb-pro-scenarios", JSON.stringify(out));
      }
    } catch (e) { /* storage full or off: the page still works */ }
  }

  var sg = function (x, good) { return x === 0 ? "No change" : (x > 0 ? "+" : "−") + M(Math.abs(x)); };
  var li = function (a) { return "<li>" + a + "</li>"; };
  var pc = function (x) { return x == null ? "" : x; };

  function work(a, T0) {
    var u = a.used === "old" ? "old" : "new", rows = [];
    rows.push(li("Package " + M(a.gross - a.bonus) + (a.bonus ? " plus extra bonus " + M(a.bonus) : "") + (a.parts > 1 ? ", paid by two employers this year; the standard deduction is taken once on the combined salary" : "")));
    rows.push(li("Employer PF " + M(a.erPF) + " and gratuity " + M(a.grat) + " are in the package but not paid out; salary taxed before the standard deduction and any HRA or LTA: " + M(a.salaryTaxed)));
    rows.push(li("Standard deduction " + M(a.std) + (u === "old" ? " (old regime), HRA exemption " + M(a.hraEx) + ", 80C " + M(a.c80) + ", 80D " + M(a.d80) + ", own NPS " + M(a.nps1b) + ", home-loan interest " + M(a.intr) : " (new regime: HRA, 80C, 80D and loan interest do not count)") +
      (a.npsEr ? ", employer NPS deduction " + M(a.npsEr) : "")));
    rows.push(li("Taxable income " + M(a.ti) + "; tax " + M(a.taxNew) + " in the new regime and " + M(a.taxOld) + " in the old; used: " + u + " regime, " + M(a.tax) + (a.used !== a.best ? " (you chose it; the " + a.best + " regime would cost " + M(Math.abs(a.taxNew - a.taxOld)) + " less)" : "")));
    rows.push(li("In hand after tax " + M(a.inHand) + " = package and bonus less gratuity, employer PF, employer NPS " + M(a.enps) + ", car lease " + M(a.car) + ", your own PF " + M(a.eePF) + " and tax"));
    rows.push(li("Left to spend " + M(a.spend) + " = in hand less your own 80C, NPS and loan principal " + M(a.own) + ", health premiums " + M(a.prem) + ", rent and loan interest " + M(a.housing) + (a.spouseNet ? ", plus your spouse’s salary after tax " + M(a.spouseNet) : "") + "; that is " + M(a.takeHomeM) + " a month"));
    rows.push(li("Locked in " + M(a.locked) + " = employer PF " + M(a.erPF) + " + your PF " + M(a.eePF) + " + employer NPS " + M(a.enps) + " + your own 80C, NPS and loan principal " + M(a.own) + "; gratuity is not counted"));
    var lines = (a.rowT.lines || []).map(function (l) { return li(l[0] + ": " + M(l[1])); }).join("");
    return "<details><summary>" + esc(a.name) + ": how this is worked out</summary><ul>" + rows.join("") + "</ul><p class=\"sc-n\">Tax computation, " + u + " regime</p><ul>" + lines + "</ul></details>";
  }

  TB.tool({
    reset: function () { P.store.clearStep(SC, "scenarios"); CHOSEN = 0; try { localStorage.removeItem("tb-pro-scenarios"); } catch (e) {} },
    init: function (ctx) {
      ctxRef = ctx;
      prefill(ctx.form);
      var go = function (e) { if (e.isTrusted) { TOUCH = true; if (LINK) { LINK = false; ctx.update(); } } };
      ctx.form.addEventListener("input", go); ctx.form.addEventListener("change", go);
      ctx.form.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("[data-preset]");
        if (!b) return;
        e.preventDefault(); TOUCH = true; LINK = false; applyPreset(ctx, b.getAttribute("data-preset"));
      });
      var out = document.getElementById("tout");
      if (out) out.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("[data-pick]");
        if (!b) return;
        e.preventDefault(); TOUCH = true; LINK = false; CHOSEN = +b.getAttribute("data-pick"); ctx.update();
      });
    },
    calc: function (v) {
      var today = todayOf(v), sc = listOf(v);
      var x = P.scenarios({ today: today, list: sc.map(function (s) { return { name: s.name, over: s.over }; }), rise: v._given && v._given.scRise ? v.scRise : "", chosen: CHOSEN });
      if (x.empty) return { empty: true, emptySub: "Enter your yearly pay package (CTC) to start." };
      if (CHOSEN >= x.all.length) { CHOSEN = 0; x = P.scenarios({ today: today, list: sc.map(function (s) { return { name: s.name, over: s.over }; }), rise: v._given && v._given.scRise ? v.scRise : "", chosen: 0 }); }
      var all = x.all, hasSp = all.some(function (a) { return a.spouseNet > 0; }), hasSw = all.some(function (a) { return a.parts > 1; });
      var best = function (k, key) { return k === x[key] && all.length > 1 ? " class=\"sc-best\"" : ""; };
      var head = ["Per year unless stated"].concat(all.map(function (a, k) { return esc(a.name) + (k === CHOSEN && k ? " (chosen)" : ""); }));
      var row = function (label, f, cls) { return { cls: cls || "", cells: [label].concat(all.map(function (a, k) { return f(a, k); })) }; };
      var rows = [
        row("Gross pay (package and bonus)", function (a) { return M(a.gross); }),
        row("Taxable income (regime used)", function (a) { return M(a.ti); }),
        row("Tax in the new regime", function (a) { return M(a.taxNew); }),
        row("Tax in the old regime", function (a) { return M(a.taxOld); }),
        row("Cheaper regime", function (a) { return a.best === "old" ? "Old" : "New"; }),
        row("Tax you pay (regime used)", function (a) { return M(a.tax) + (a.used !== a.best ? " (" + a.used + ", by choice)" : ""); }, "hi"),
        row("Left to spend a month" + (hasSp ? ", with spouse’s pay" : ""), function (a, k) { return "<span" + best(k, "bestTake") + ">" + M(a.takeHomeM) + (k === x.bestTake && all.length > 1 ? " (most)" : "") + "</span>"; }, "hi"),
        row("Money locked in (PF, NPS, 80C, loan principal)", function (a) { return M(a.locked); }),
        row("Total wealth: left to spend plus locked in", function (a, k) { return "<span" + best(k, "bestWealth") + ">" + M(a.wealth) + (k === x.bestWealth && all.length > 1 ? " (most)" : "") + "</span>"; }, "hi"),
        row("Tax over three years", function (a) { return M(a.tax3); }),
        row("Total wealth over three years", function (a) { return M(a.wealth3); })
      ];
      if (all.length > 1) {
        rows.push(row("Tax vs Today (minus is less tax)", function (a, k) { return k ? sg(a.diff.tax) : "—"; }),
          row("Left to spend a month vs Today", function (a, k) { return k ? sg(a.diff.takeHomeM) : "—"; }),
          row("Total wealth vs Today, a year", function (a, k) { return k ? sg(a.diff.wealth) : "—"; }),
          row("Tax over three years vs Today", function (a, k) { return k ? sg(a.diff.tax3) : "—"; }));
        rows.push(row("", function (a, k) { return k ? "<button type=\"button\" class=\"lnk\" data-pick=\"" + k + "\">" + (k === CHOSEN ? "Chosen: saved to your plan" : "Choose this scenario") + "</button>" : (CHOSEN ? "<button type=\"button\" class=\"lnk\" data-pick=\"0\">Clear my choice</button>" : ""); }));
      }
      var tbl = T.table({ head: head, rows: rows, cls: "sc-t" });
      var warn = "";
      if (x.differ && all.length > 1) warn = "<p class=\"sc-w\"><b>Different winners.</b> “" + esc(all[x.bestTake].name) + "” leaves the most to spend each month; “" + esc(all[x.bestWealth].name) +
        "” leaves you with the most in total once what is locked in (PF, NPS, loan principal, investments) is counted. Which matters more depends on whether you need the cash now.</p>";
      else if (all.length > 1) warn = "<p class=\"sc-n\">“" + esc(all[x.bestTake].name) + "” is best both for what you keep to spend each month and for total wealth.</p>";
      if (all.length === 1) warn = "<p class=\"sc-n\">Only Today so far. Add a scenario below, or start from one of the examples, to see the two side by side.</p>";

      var drv = x.list.map(function (a) {
        var lst = a.drv.list.map(function (d) {
          return li("<b>" + d.label + "</b>: " + esc(d.what.join("; ")) + ". On its own: tax " + (d.taxAlone === 0 ? "unchanged" : d.taxAlone < 0 ? "down " + M(-d.taxAlone) : "up " + M(d.taxAlone)) + ", left to spend " + sg(d.takeAlone) + " a month, total wealth " + sg(d.wealthAlone) + " a year.");
        }).join("");
        var rest = Math.abs(a.drv.restWealth) > 1 ? "<li>The changes act on each other too: together they add " + sg(a.drv.restWealth) + " to total wealth beyond the sum of the parts.</li>" : "";
        return "<h4>" + esc(a.name) + ": what drives the difference</h4>" + (lst ? "<ul>" + lst + rest + "</ul>" : "<p class=\"sc-n\">No lever differs from Today yet, so the two match.</p>") +
          (a.notes.length ? "<p class=\"sc-n\">" + a.notes.map(esc).join(" ") + "</p>" : "");
      }).join("");

      var yrs = T.table({ head: ["Tax year"].concat(all.map(function (a) { return esc(a.name); })), cls: "sc-t",
        rows: [0, 1, 2].map(function (k) { return [all[0].years[k].year + (k && hasSw ? " (new employer for the whole year)" : "")].concat(all.map(function (a) { return M(a.years[k].tax) + " (" + a.years[k].used + ")"; })); })
          .concat([{ cls: "hi", cells: ["Total tax"].concat(all.map(function (a) { return M(a.tax3); })) }]) });
      var works = all.map(function (a) { return work(a); }).join("");
      var html = "<h3>Side by side</h3>" + tbl + warn + (drv ? "<h3>What drives each difference</h3>" + drv : "") +
        "<h3>This year and the next two</h3>" + yrs + "<p class=\"sc-n\">Pay grows " + x.rise + "% a year in every column (change it under “Three years ahead”). Later years assume today’s slabs, limits and rebate, the same investments, rent and loan, and, after a job switch, the new employer’s package for the whole year. Budgets change these.</p>" +
        "<h3>How each column is worked out</h3>" + works;
      var w2 = [["Today: tax in the " + all[0].used + " regime", "", all[0].tax], ["Today: left to spend a year", "", all[0].spend], ["Today: locked in", "", all[0].locked]];
      var verdict = all.length > 1 ? "Best for what you keep each month: <em>" + esc(all[x.bestTake].name) + "</em>; best for total wealth: <em>" + esc(all[x.bestWealth].name) + "</em>" : "Today: tax <em>" + M(all[0].tax) + "</em> a year";
      var csv = [["", "Tax a year", "Left to spend a month", "Locked in", "Total wealth", "Tax over 3 years"]].concat(all.map(function (a) { return [a.name, a.tax, a.takeHomeM, a.locked, a.wealth, a.tax3]; }));
      return { verdict: verdict, sub: all.length > 1 ? "Today tax " + M(all[0].tax) + " a year; " + (all.length - 1) + " scenario" + (all.length > 2 ? "s" : "") + " compared." : "Add a scenario to compare.",
        html: html, work: w2, csv: csv, res: x,
        notes: ["Information, not advice. A shared link holds the figures you typed (pay, rent, loan, deductions) in its address, so anyone you send it to sees them. Scenario names are not in the link."],
        share: "I compared " + (all.length - 1) + " tax plan scenario" + (all.length > 2 ? "s" : "") + " against today's. Tax today: " + M(all[0].tax) + " a year.",
        n: { count: all.length, bestTake: x.bestTake, bestWealth: x.bestWealth, tax0: all[0].tax, takeHomeM0: all[0].takeHomeM, chosen: CHOSEN } };
    },
    render: function (r, v) { save(v, r); }
  });

  function clearSlot(form, n) {
    NUMS.forEach(function (k) { setField(form, "sc" + n + k, ""); });
    TEXTS.forEach(function (k) { setField(form, "sc" + n + k, "same"); });
    setField(form, "sc" + n + "name", "");
  }
  function applyPreset(ctx, key) {
    var form = ctx.form, v = T.read(form), t = todayOf(v), n = 3, k;
    for (k = 1; k <= 3; k++) if (!v["sc" + k + "on"]) { n = k; break; }
    var f = P.fill({ ctc: t.ctc, basic: t.basic, hra: t.hra, epfEr: t.epfEr, epf: t.epf, city: t.city }, TB.year ? TB.year() : "2026-27");
    var rent = +t.rent || 0, ctc = +t.ctc || 0, o, name;
    if (key === "job") { name = "Take the new job offer"; o = { swM: 6, ctc2: Math.round(ctc * 1.25 / 1000) * 1000 }; }
    else if (key === "home") { name = "Buy a home"; o = { homeInt: 200000, homePrin: 150000, rent: 0 }; }
    else if (key === "max") { name = "Max out old-regime deductions"; var LT = TB.tax.L; o = { regime: "old", c80: Math.max(0, LT.c80 - f.epf - (+t.homePrin || 0)), nps1b: LT.nps1b, d80self: (+t.age >= 60 ? LT.d80Senior : LT.d80) }; }
    else { name = "Move to a metro"; o = { city: "metro", rent: rent > 0 ? Math.round(rent * 1.5) : 360000 }; }
    clearSlot(form, n);
    Object.keys(o).forEach(function (kk) { setField(form, "sc" + n + kk, o[kk]); });
    setField(form, "sc" + n + "name", name); setField(form, "sc" + n + "on", true);
    var d = form.querySelector("#sc" + n + "on"); d = d && d.closest("details"); if (d) d.open = true;
    ctx.update();
  }
})();
