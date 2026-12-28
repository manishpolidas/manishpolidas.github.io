/* TaxBachat: the most a salaried person can cut their tax in 2026-27, step by step, in each regime. */
(function () {
  var TB = window.TB, total = TB.tax.total, num = TB.tax.num, L = TB.tax.L;
  var $ = function (s) { return document.querySelector(s); };
  var D = JSON.parse(document.getElementById("tb-sim").textContent);
  var ids = ["salary", "rent", "home", "prin", "basic", "hra", "epf", "lta", "pt", "edu"];
  var F = {};
  ids.forEach(function (id) { F[id] = document.getElementById(id); });
  var state = { age: 0, emp: "pvt", city: "big", par: "u60" };
  var off = {};
  var money = function (n) { return TB.inr(n, true); };
  // ₹12 lakh, ₹12.75 lakh, ₹1.5 lakh: figures read from tax.js, for the notes.
  var lakh = function (n) { return "₹" + Math.round(n / 1e3) / 100 + " lakh"; };
  var yr = function () { return TB.year ? TB.year() : "2026-27"; };
  // Dated text: true once an India-time date is past (site.js TB.daysLeft); the wording switches the day after.
  var gone = function (iso) { return !!(TB.daysLeft && TB.daysLeft(iso) < 0); };
  var MEAL = 52800, PHONE = 24000, GIFTS = 14999, RET_CAP = 750000;

  function given(id) { return F[id].value.trim() !== ""; }

  // The salary and the typical pay structure that fills any blank field.
  function facts() {
    var v = {};
    ids.forEach(function (id) { v[id] = num(F[id].value); });
    var S = v.salary;
    var basic = Math.min(S, given("basic") ? v.basic : Math.round(S * 0.5));
    var hra = Math.min(Math.max(0, S - basic), given("hra") ? v.hra : Math.round(basic * (state.city === "big" ? 0.5 : 0.4)));
    var lta = Math.min(v.lta, Math.max(0, S - basic - hra));
    return {
      S: S, basic: basic, hra: hra, lta: lta,
      epf: given("epf") ? v.epf : Math.round(basic * 0.12),
      pt: given("pt") ? Math.min(v.pt, 2500) : 0,
      rent: v.rent * 12, home: v.home, prin: v.prin, edu: v.edu,
      flex: Math.max(0, S - basic - hra - lta)
    };
  }

  // Each step gives a: rupees off taxable pay, what: what you do, put: what it takes, cost: money you put in.
  // flex: it is switched out of the allowance part of your pay. teaser: shown, not counted. null: left out.
  var STEPS = {
    enps: function (c, rg) {
      if (state.emp === "govt") return { fixed: true, what: "Your employer’s 14% is already in your pay: it is added to your salary and taken off again, so nothing changes here." };
      var pct = rg === "new" ? 14 : 10;
      var a = Math.min(Math.round(c.basic * pct / 100), Math.max(0, RET_CAP - c.epf));
      if (!a) return null;
      return { a: a, flex: true, what: "Ask HR to pay " + money(a) + " a year of your pay into NPS instead of allowance, " + pct + "% of basic.", put: "Locked until 60" };
    },
    meal: function () {
      return { a: MEAL, flex: true, what: "Swap " + money(MEAL) + " of allowance for meal cards: one ₹200 meal a working day.", put: "Spent on food at work" };
    },
    phone: function () {
      return { a: PHONE, flex: true, what: "Have your employer pay or repay your phone and internet bills, up to ₹2,000 a month.", put: "Keep the bills" };
    },
    gifts: function () {
      return { a: GIFTS, flex: true, what: "Take " + money(GIFTS) + " a year as gift vouchers, if your employer offers them.", put: "Under ₹15,000 in all" };
    },
    hra: function (c) {
      var lim = c.basic * (state.city === "big" ? 0.5 : 0.4);
      if (!c.hra) return c.rent ? { teaser: true, what: "Your pay has no HRA. With no HRA at all, rent can come off under section 80GG instead, up to ₹60,000 a year." } : null;
      if (!c.rent) {
        var best = Math.round(Math.min(c.hra, lim));
        var rent = Math.ceil((best + c.basic * 0.1) / 1200) * 100;
        return { teaser: true, ask: ["rent", "Add your rent"], what: "Not counted: you entered no rent. Paying rent of " + money(rent) + " a month would make up to " + money(best) + " of your HRA tax-free." };
      }
      var a = Math.round(Math.max(0, Math.min(c.hra, c.rent - c.basic * 0.1, lim)));
      if (!a) return { teaser: true, what: "Your rent is less than 10% of your basic pay, so none of your HRA is tax-free." };
      return { a: a, what: "Declare your rent of " + money(c.rent / 12) + " a month to your employer: " + money(a) + " of your HRA becomes tax-free.", put: "Rent receipts" };
    },
    lta: function (c) {
      if (!c.lta) return { teaser: true, ask: ["lta", "Add your LTA"], what: "If your pay includes LTA, the fare for a trip in India is tax-free twice between 2026 and 2029." };
      return { a: c.lta, what: "Take a trip in India on leave and claim " + money(c.lta) + " of fares against your LTA.", put: "Tickets as proof" };
    },
    c80: function (c) {
      // Your EPF and home-loan principal count first; only the gap needs new money.
      var cap = L.c80, epf = Math.min(c.epf, cap), prin = Math.min(c.prin, cap - epf), more = cap - epf - prin;
      if (!more) return { a: cap, put: "Nothing extra", what: epf && prin
        ? "Your EPF and home-loan principal fill the " + lakh(cap) + " limit by themselves."
        : (epf ? "Your EPF of " + money(c.epf) : "Your home-loan principal of " + money(c.prin)) + " fills the " + lakh(cap) + " limit by itself." };
      var have = epf && prin ? "Your EPF and home-loan principal cover " + money(epf + prin) + ". "
        : epf ? "Your EPF covers " + money(epf) + ". " : prin ? "Your home-loan principal covers " + money(prin) + ". " : "";
      return { a: cap, cost: more, put: money(more) + " invested",
        what: have + "Invest " + money(more) + (have ? " more" : "") + " by 31 March: ELSS, PPF or a tax-saver FD, or count " +
          (c.prin ? "children’s tuition fees" : "tuition fees and home-loan principal") + " you already pay." };
    },
    nps1b: function () {
      return { a: L.nps1b, cost: L.nps1b, what: "Put " + money(L.nps1b) + " into your own NPS account, on top of 80C.", put: "Locked until 60" };
    },
    d80: function () {
      var a = state.age >= 60 ? L.d80Senior : L.d80;
      return { a: a, cost: a, put: money(a) + " premium",
        what: "Pay up to " + money(a) + " a year for health insurance for you, your spouse and children; up to " + money(L.checkup) + " of check-ups counts within it." };
    },
    d80p: function () {
      if (state.par === "none") return null;
      var a = state.par === "60" ? L.d80Senior : L.d80;
      return { a: a, cost: a, put: money(a) + " premium",
        what: "Pay up to " + money(a) + " a year for your parents’ health insurance" +
          (state.par === "60" ? ", the higher limit as one of them is 60 or over." : "; the limit is " + money(L.d80Senior) + " if one of them is 60 or over.") };
    },
    home: function (c, rg) {
      if (rg === "new") return c.home ? { teaser: true, what: "Not in the new regime: interest on a home you live in comes off only in the old regime." } : null;
      if (!c.home) return { teaser: true, ask: ["home", "Add your home loan"], what: "Paying interest on a loan for a home you live in? Up to " + lakh(L.home24b) + " of it a year comes off." };
      var a = Math.min(c.home, L.home24b);
      return { a: a, put: "Lender’s certificate",
        what: "Claim " + money(a) + " of home-loan interest" + (c.home > L.home24b ? ", the limit for a home you live in." : ".") +
          (c.prin ? " Your principal is counted in 80C above." : " The principal you repay counts in 80C too: enter it above.") };
    },
    edu: function (c) {
      if (!c.edu) return null;
      return { a: c.edu, what: "Claim all " + money(c.edu) + " of education-loan interest; there is no limit.", put: "Lender’s certificate" };
    }
  };
  var ORDER = {
    new: ["meal", "phone", "gifts", "enps", "home"],
    old: ["hra", "lta", "meal", "phone", "gifts", "enps", "c80", "nps1b", "d80", "d80p", "home", "edu"]
  };

  // Tax with no planning, then each step in turn, so the savings add up to the total. Steps that cost
  // nothing come first; once the tax is ₹0, the steps after it are marked as not needed.
  function plan(c, rg, only) {
    var base = Math.max(0, rg === "new" ? c.S - Math.min(L.stdNew, c.S) : c.S - Math.min(L.stdOld, c.S) - c.pt);
    var ti = base, tax0 = total(ti, rg, state.age), tax = tax0, flex = c.flex, cost = 0, rows = [];
    ORDER[rg].forEach(function (k) {
      var s = STEPS[k](c, rg);
      if (!s) return;
      s.k = k;
      if (s.flex && !s.fixed && !s.teaser) {
        s.a = Math.min(s.a, flex);
        if (!s.a) { s.teaser = true; s.what = "Your allowances are used up by the steps above, so there is nothing left to switch."; }
      }
      var can = !s.teaser && !s.fixed && s.a > 0;
      if (can && !tax) { s.none = true; s.what = "Not needed: the steps above already bring your tax to ₹0."; }
      s.on = can && !s.none && (only ? only.indexOf(k) >= 0 : !off[k]);
      if (s.on) {
        if (s.flex) flex -= s.a;
        ti = Math.max(0, ti - s.a);
        var t = total(ti, rg, state.age);
        s.saved = tax - t;
        tax = t;
        cost += s.cost || 0;
      }
      rows.push(s);
    });
    rows.forEach(function (s) {
      if (!s.on && !s.none && !s.teaser && !s.fixed && s.a > 0) s.would = tax - total(Math.max(0, ti - s.a), rg, state.age);
    });
    return { rows: rows, base: base, tax0: tax0, tax: tax, ti: ti, cost: cost, saved: tax0 - tax };
  }

  function rowsHtml(P) {
    var h = '<div class="pr base"><span class="pn">No planning</span><span class="pa">' + money(P.base) +
      '<small>taxable</small></span><span class="ps"><b>' + money(P.tax0) + "</b><small>tax</small></span><span></span></div>";
    P.rows.forEach(function (s) {
      var name = D.lv[s.k].name;
      var dim = s.teaser || s.fixed || s.none;
      var box = dim ? '<span class="pk0" aria-hidden="true"></span>'
        : '<input type="checkbox" data-k="' + s.k + '"' + (s.on ? " checked" : "") + ">";
      h += '<div class="pr' + (dim ? " mu" : s.on ? "" : " offd") + '"><label class="pk">' + box + '<span><span class="pn">' +
        TB.esc(name) + '</span><span class="pw">' + TB.esc(s.what) + (s.put && !dim ? " <i>" + TB.esc(s.put) + "</i>" : "") +
        (s.ask ? ' <button class="lnk" type="button" data-ask="' + s.ask[0] + '">' + s.ask[1] + "</button>" : "") +
        "</span></span></label>" +
        '<span class="pa">' + (s.a && !dim ? money(s.a) + "<small>off taxable pay</small>" : "") + "</span>" +
        '<span class="ps">' + (s.on ? "<b>" + money(s.saved) + "</b><small>saved</small>"
          : s.would ? "<b>" + money(s.would) + "</b><small>if you add it</small>" : "") + "</span>" +
        '<a class="ph" href="#how-' + s.k + '">How</a></div>';
    });
    return h + '<div class="pr tot"><span class="pn">Your plan</span><span class="pa">' + money(P.ti) +
      '<small>taxable</small></span><span class="ps"><b>' + money(P.tax) + "</b><small>tax</small></span><span></span></div>";
  }

  function dl(o) {
    return o.map(function (x) { return "<dt>" + x[0] + "</dt><dd>" + x[1] + "</dd>"; }).join("");
  }

  function placeholders(c) {
    var fmt = function (n) { return n ? n.toLocaleString("en-IN") : "0"; };
    F.basic.placeholder = c.S ? fmt(c.basic) : "auto";
    F.hra.placeholder = c.S ? fmt(c.hra) : "auto";
    F.epf.placeholder = c.S ? fmt(c.epf) : "auto";
  }

  function link(here) {
    var p = [];
    ids.forEach(function (id) { if (given(id)) p.push(id + "=" + num(F[id].value)); });
    p.push("age=" + state.age, "emp=" + state.emp, "city=" + state.city, "par=" + state.par);
    var o = Object.keys(off).filter(function (k) { return off[k]; });
    if (o.length) p.push("off=" + o.join(","));
    return (here ? location.origin + location.pathname : TB.site + "/salary-simulator/") + "#?" + p.join("&");
  }

  var last = null;
  function render() {
    var c = facts();
    placeholders(c);
    var N = plan(c, "new"), O = plan(c, "old"), reb = TB.tax.rebateFor(yr());
    var base = N.tax0, best = Math.min(N.tax, O.tax);
    var win = O.tax < N.tax ? "old" : "new", save = base - best;
    last = { c: c, N: N, O: O, base: base, best: best, win: win };
    var cardBtn = $("#egcard");
    if (!cardBtn) {
      cardBtn = document.createElement("button");
      cardBtn.type = "button"; cardBtn.id = "egcard"; cardBtn.className = "btn ghost"; cardBtn.textContent = "Make a share card";
      $("#swa").parentNode.appendChild(cardBtn);
      cardBtn.addEventListener("click", function () {
        var o = last && last.c.S && TB.card.saving(last.base - last.best, "by planning my salary with the " + (last.win === "new" ? "New" : "Old") + " regime", last.win);
        if (o) TB.card(o);
      });
    }
    cardBtn.hidden = !(c.S && save > 0);

    var v = $("#sv"), sub = $("#ssub");
    if (!c.S) {
      v.innerHTML = "Enter your salary to see your plan.";
      sub.textContent = "";
    } else if (!base) {
      v.innerHTML = "You pay <em>no tax</em> in the new regime.";
      sub.textContent = "With the " + money(L.stdNew) + " standard deduction, salary up to " + lakh(reb.upto + L.stdNew) + " is tax-free through the rebate. " +
        "Invest for your goals, not for tax.";
    } else if (save > 0) {
      v.innerHTML = "You could cut your tax by up to <em>" + money(save) + "</em> a year.";
      sub.textContent = "From " + money(base) + " with no planning in the new regime, the default, to " + money(best) +
        " in the " + win + " regime with the steps you ticked: " + money(Math.round(save / 12)) + " a month less tax taken from your pay.";
    } else {
      v.innerHTML = "Tick a step below to see what it saves.";
      sub.textContent = "Your tax with no planning is " + money(base) + " in the new regime, the default.";
    }

    // No tax in the new regime: nothing to plan, so compare the two regimes as they stand.
    var show = c.S > 0, zero = show && !base;
    var nT = N.tax, oT = zero ? O.tax0 : O.tax, max = Math.max(nT, oT, 1);
    $("#sv").parentNode.toggleAttribute("data-empty", !show);   // no answer yet: no buttons or small print (site.css)
    $("#nBox").className = show && (zero || (win === "new" && N.tax < O.tax)) ? "win" : "";
    $("#oBox").className = show && !zero && win === "old" ? "win" : "";
    $("#nLab").textContent = "New regime, " + (zero ? "no planning" : "your plan");
    $("#oLab").textContent = "Old regime, " + (zero ? "no planning" : "your plan");
    // Round 62: nothing typed yet shows a dash, not a ₹0 tax (as the other calculators' empty state).
    $("#nTax").textContent = show ? money(nT) : "—";
    $("#oTax").textContent = show ? money(oT) : "—";
    $("#nBar").style.width = (nT / max) * 100 + "%";
    $("#oBar").style.width = (oT / max) * 100 + "%";
    $("#nDl").innerHTML = !show ? "" : zero ? dl([["Taxable income", money(N.base)]])
      : dl([["No planning", money(N.tax0)], ["Your steps save", money(N.saved)], ["Taxable income", money(N.ti)]]);
    $("#oDl").innerHTML = !show ? "" : zero ? dl([["Taxable income", money(O.base)]])
      : dl([["No planning", money(O.tax0)], ["Your steps save", money(O.saved)], ["Taxable income", money(O.ti)],
        ["New money you put in", money(O.cost)]]);

    var hint = "";
    if (zero) hint = "<b>Nothing to plan.</b> No investment or pay switch can beat ₹0, so the old regime can only cost you more. " +
      "If your salary rises above " + lakh(reb.upto + L.stdNew) + ", come back: just above that line, each rupee you move out of taxable pay cuts your tax by about a rupee.";
    else if (show) {
      if (win === "old") hint = "<b>The old regime wins by " + money(N.tax - O.tax) + "</b>" +
        (O.cost ? ", but only with " + money(O.cost) + " of new investments and premiums this year." : ".") +
        (gone("2027-07-31") ? " Tell your employer at the start of the year, or choose it in your return. The due date, 31 July 2027, has passed; a late return is taxed in the new regime." :
          " Tell your employer at the start of the year, or choose it when you file by 31 July 2027.");
      else if (O.tax > N.tax) hint = "<b>The new regime wins by " + money(O.tax - N.tax) + "</b>, even with every old-regime step you ticked. " +
        "Skip investing just for tax; the pay switches below are what help.";
      else hint = "<b>Both regimes cost the same</b> with these steps.";
      if (N.base > reb.upto && N.ti <= reb.upto && N.rows.some(function (s) { return s.on; }))
        hint += " Your new-regime steps bring taxable income to " + lakh(reb.upto) + " or less, so the rebate wipes out the tax.";
      else if (N.ti > reb.upto && N.ti < Math.floor(TB.tax.reliefEnd(yr())))
        hint += " Just above " + lakh(reb.upto) + ", marginal relief caps your tax at the amount over " + lakh(reb.upto) + ", so each rupee you move out of taxable pay cuts tax by about a rupee.";
    }
    $("#shint").innerHTML = hint;
    $("#shint").hidden = !hint;

    $("#lvNew").innerHTML = rowsHtml(N);
    $("#lvOld").innerHTML = rowsHtml(O);
    $("#pnSum").textContent = show ? (win === "new" ? "Best for you. " : "") + "Tax " + money(N.tax) : "";
    $("#poSum").textContent = show ? (win === "old" ? "Best for you. " : "") + "Tax " + money(O.tax) : "";
    $("#plans").hidden = !show || zero;

    // "Your plan" on each how-to card: once if both regimes say the same, else one line for each.
    document.querySelectorAll("[data-how]").forEach(function (p) {
      var k = p.getAttribute("data-how"), got = [], h = "";
      [["new regime", N], ["old regime", O]].forEach(function (x) {
        x[1].rows.forEach(function (s) {
          if (s.k === k && !s.teaser && !s.fixed && !s.none) got.push([x[0], s.what]);
        });
      });
      var line = function (label, what) { return "<b>" + label + ":</b> " + TB.esc(what); };
      if (got.length === 2 && got[0][1] === got[1][1]) h = line("Your plan, both regimes", got[0][1]);
      else if (got.length === 2) h = line("Your plan, new regime", got[0][1]) + "<br>" + line("Old regime", got[1][1]);
      else if (got.length === 1) h = line(ORDER.new.indexOf(k) >= 0 ? "Your plan, " + got[0][0] : "Your plan", got[0][1]);
      p.innerHTML = h;
      p.hidden = !show || zero || !h;
    });

    if (TB.whatifPanel) TB.whatifPanel.refresh();
    try {
      var keep = { s: state, off: off };
      ids.forEach(function (id) { keep[id] = F[id].value; });
      var ks = JSON.stringify(keep);
      if (ks !== savedStr) { localStorage.setItem("tb-sim", ks); savedStr = ks; }
      TB.recent("salary-simulator", c.S > 0 ? keep : null, $("#sv").textContent, ks !== lastRec);
      lastRec = ks;
    } catch (e) {}
  }
  var savedStr = null, lastRec = null;
  try { savedStr = lastRec = localStorage.getItem("tb-sim"); } catch (e) {}

  function planText() {
    var L = last, c = L.c;
    var out = ["My tax plan for " + yr() + ", from TaxBachat’s salary simulator", "",
      "Salary " + money(c.S) + (c.rent ? ", rent " + money(c.rent / 12) + " a month" : "") + ".",
      "Tax with no planning, new regime (the default): " + money(L.base) + "."];
    if (!L.base) {
      out.push("Salary up to " + lakh(TB.tax.rebateFor(yr()).upto + TB.tax.L.stdNew) + " is tax-free in the new regime through the rebate, so there is nothing to plan. " +
        "The old regime with no planning: " + money(L.O.tax0) + ".", "");
      out.push("Figures assume salary is my only income. Open it: " + link());
      return out.join("\n");
    }
    out.push("Best: the " + L.win + " regime at " + money(L.best) + ", saving " + money(L.base - L.best) + " a year.", "");
    [["New regime", L.N], ["Old regime", L.O]].forEach(function (x) {
      out.push(x[0] + ", tax " + money(x[1].tax) + ":");
      x[1].rows.forEach(function (s) {
        if (s.on) out.push("- " + D.lv[s.k].name + ": " + s.what + " Saves " + money(s.saved) + ".");
      });
      out.push("");
    });
    out.push("Figures assume salary is my only income. Open it: " + link());
    return out.join("\n");
  }


  // ---- What-if chips. Each is worked out on a COPY of the facts, starting from the no-planning tax, in both regimes.
  // TB.whatifSim(c, id): c is facts(); id is one of c80 nps d80 combo home enps. Typed values are never changed here.
  var WI_KEYS = { c80: ["c80"], nps: ["nps1b"], d80: ["d80"], combo: ["c80", "nps1b", "d80"], home: ["home"], enps: ["enps"] };
  TB.whatifSim = function (c, id) {
    var W = TB.whatifUI, keys = WI_KEYS[id], w = {}, k, lines = [];
    for (k in c) w[k] = c[k];
    if (id === "home" && c.home < L.home24b) { w.home = L.home24b; lines.push(["Home-loan interest", c.home, L.home24b]); }
    var side = function (rg) {
      var P = plan(w, rg, keys), rows = P.rows.filter(function (s) { return keys.indexOf(s.k) >= 0 && s.on; });
      var mv = rows.reduce(function (a, s) { return a + (s.flex ? s.a : 0); }, 0);
      return W.shape(plan(w, rg, []).tax0, P.tax, mv, P.cost);
    };
    var out = { old: side("old"), new: side("new"), lines: lines };
    var wr = Object.keys(off).filter(function (x) { return off[x] && keys.indexOf(x) >= 0; });
    out.keep = lines.length || wr.length ? function () {
      if (lines.length) F.home.value = w.home.toLocaleString("en-IN");
      keys.forEach(function (x) { off[x] = false; });
      render();
    } : null;
    out.note = "Measured from your tax with no planning. " + (id === "enps"
      ? "The new regime allows 14% of basic; the old allows 10% (14% for government staff)."
      : id === "home" ? "Interest on a home you live in comes off only in the old regime."
      : "The new regime has no deduction for this, so it stays as it is.") +
      (out.keep ? " Keeping it fills in your form and ticks the step in your plan." : " It is already part of your plan below.");
    return out;
  };
  (function mountWhatIf() {
    var base = document.currentScript && document.currentScript.src ? document.currentScript.src.replace(/[^\/]*$/, "") : TB.base + "assets/";
    var s = document.createElement("script");
    s.src = base + "t/dg-whatif.js?v=1bd8d010";
    s.onload = function () {
      TB.whatifPanel = TB.whatifUI.mount({
        after: $("#scp").parentNode,
        ready: function () { return facts().S > 0; },
        run: function (id) { return TB.whatifSim(facts(), id); }
      });
    };
    document.head.appendChild(s);
  })();

  function seg(name, val) {
    state[name] = name === "age" ? +val : val;
    document.querySelectorAll('[data-seg="' + name + '"] button').forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-v") === String(val));
    });
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-seg] button");
    if (!b) return;
    e.preventDefault();
    var name = b.parentNode.getAttribute("data-seg"), val = b.getAttribute("data-v");
    seg(name, val);
    // At 60 or over, your parents are too.
    if (name === "age" && +val >= 60 && state.par === "u60") seg("par", "60");
    render();
  });
  // "Add your LTA" and the like: open the part of the form with that field and put the cursor in it.
  document.addEventListener("click", function (e) {
    var a = e.target.closest("[data-ask]");
    if (!a) return;
    e.preventDefault();
    var f = F[a.getAttribute("data-ask")], d = f.closest("details");
    if (d) d.open = true;
    f.focus();
    f.scrollIntoView({ block: "center" });
  });
  document.addEventListener("change", function (e) {
    var k = e.target.getAttribute && e.target.getAttribute("data-k");
    if (!k) return;
    off[k] = !e.target.checked;
    var where = e.target.closest(".pl").id;
    render();
    var again = document.querySelector("#" + where + ' input[data-k="' + k + '"]');
    if (again) again.focus();
  });
  // ---- round 62 (result consistency): text the parser can't read gets the same note as on every tools.js calculator
  // (tools.js T.read): "Not understood: ...", under the field, tied to it with aria-describedby. Cleared once it reads.
  function badNote(el) {
    if (!el || !el.parentNode) return;
    var info = {}, h = el.parentNode.querySelector(".fhint");
    TB.tax.parse(el.value, { info: info });
    if (!info.bad && !h) return;
    if (!h) { h = document.createElement("small"); h.className = "fhint"; h.id = el.id + "-hint"; el.parentNode.appendChild(h); }
    var msg = info.bad ? "Not understood: type a number like 12,00,000 or 12 lakh. Minus signs are not accepted here." : "";
    h.textContent = msg; h.hidden = !msg;
    el.setAttribute("aria-invalid", msg ? "true" : "false");
    var db = (el.getAttribute("aria-describedby") || "").split(/\s+/).filter(Boolean);
    if (msg && db.indexOf(h.id) < 0) el.setAttribute("aria-describedby", db.concat(h.id).join(" "));
  }
  // ---- end round 62
  ids.forEach(function (id) {
    F[id].addEventListener("input", render);
    F[id].addEventListener("input", function () { badNote(F[id]); });
    F[id].addEventListener("blur", function () {
      if (!given(id)) return;
      var info = {}; TB.tax.parse(F[id].value, { info: info });
      if (info.bad) return;   // round 62: keep what can't be read, with its note, so it can be fixed
      var n = num(F[id].value);
      F[id].value = n.toLocaleString("en-IN");
    });
  });
  $("#sreset").addEventListener("click", function (e) {
    e.preventDefault();
    ids.forEach(function (id) { F[id].value = ""; badNote(F[id]); });
    off = {};
    seg("age", 0); seg("emp", "pvt"); seg("city", "big"); seg("par", "u60");
    render();
    try { localStorage.removeItem("tb-sim"); savedStr = lastRec = null; } catch (x) {}
    TB.recent("salary-simulator", null);
  });
  if ($("#slink")) $("#slink").addEventListener("click", function () { if (last && last.c.S) TB.copyText(link(true), this); });
  $("#scp").addEventListener("click", function () { if (last && last.c.S) TB.copyText(planText(), this); });
  $("#swa").addEventListener("click", function () {
    if (!last || !last.c.S) return;
    TB.whatsapp(last.base ? "I could cut my income tax by " + money(last.base - last.best) + " a year in " + yr() + ". See the plan: " + link()
      : "I pay no income tax on my salary in " + yr() + " in the new regime. See why: " + link());
  });

  function load(o) {
    ids.forEach(function (id) {
      if (o[id] != null && o[id] !== "") F[id].value = isNaN(+o[id]) ? o[id] : (+o[id]).toLocaleString("en-IN");
    });
    var s = o.s || o;
    if (s.age != null) seg("age", +s.age || 0);
    if (s.emp === "govt" || s.emp === "pvt") seg("emp", s.emp);
    if (s.city === "big" || s.city === "other") seg("city", s.city);
    if (s.par === "u60" || s.par === "60" || s.par === "none") seg("par", s.par);
  }
  try {
    var saved = JSON.parse(localStorage.getItem("tb-sim") || "null");
    if (saved) { load(saved); off = saved.off || {}; }
  } catch (e) {}
  // A shared link: its figures go over what was saved; anything that is not a plain amount or a known choice is ignored.
  var P = new URLSearchParams(location.search);
  if (location.search) {
    var o = {}, okSeg = function (k, x) { return /^[a-z0-9]{1,8}$/.test(x) && !!document.querySelector('[data-seg="' + k + '"] button[data-v="' + x + '"]'); };
    P.forEach(function (v, k) {
      v = String(v).trim();
      if (ids.indexOf(k) >= 0 && /^\d{1,12}(\.\d+)?$/.test(v) && +v > 0) o[k] = String(Math.round(+v));
      else if ((k === "age" || k === "emp" || k === "city" || k === "par") && okSeg(k, v)) o[k] = v;
    });
    if (o.salary) {
      ids.forEach(function (id) { F[id].value = ""; });
      off = {};
      (P.get("off") || "").split(",").forEach(function (k) { if (Object.prototype.hasOwnProperty.call(STEPS, k)) off[k] = true; });
    }
    load(o);
    try { history.replaceState(null, "", location.pathname + location.hash); } catch (e) {}
  }
  // Open the optional part when it holds anything, so nothing is hidden that changes the answer.
  if (["basic", "hra", "epf", "lta", "pt", "edu"].some(given) || state.par !== "u60") $("#sopt").open = true;
  document.addEventListener("tb-year", render);
  render();
  TB.printWire($("#sf"), $("#sv").parentNode, $("#sprint"));
})();
