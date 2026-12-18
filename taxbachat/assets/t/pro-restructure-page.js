/* Salary restructuring planner, page: reads the form, calls TB.pro.restructure, draws the side-by-side tables, and
   keeps the shared "tb-pro" inputs and the "tb-pro-restructure" result in this browser. */
(function () {
  var LINK = location.search.length > 1;   // opened from a shared link: its values win this visit and nothing is saved until you edit
  var T = TB.T, M = T.money, K = Math.round, P = TB.pro;
  var SHARED = ["ctc", "basic", "hra", "special", "lta", "food", "phone", "car", "enps", "epfEr", "gratuity", "bonus", "epf", "rent", "city", "age",
    "regime", "d80self", "d80par", "parSenior", "homeInt", "homePrin", "homeJoint", "c80", "nps1b"];
  var BOOL = { parSenior: 1, homeJoint: 1 };
  var read = function (k) { try { var o = JSON.parse(localStorage.getItem(k) || "{}"); return o && typeof o === "object" && !Array.isArray(o) ? o : {}; } catch (e) { return {}; } };

  function input(v) {
    return { ctc: v.ctc, basic: v.basic, hra: v._given.hra ? v.hra : "", lta: v.lta, food: v.food, phone: v.phone, car: v.car, enps: v.enps,
      epfEr: v._given.epfEr ? v.epfEr : "", gratuity: v.gratuity, bonus: v.bonus, epf: v._given.epf ? v.epf : "", rent: v.rent, city: v.city,
      age: v.age, regime: v.regime, d80self: v.d80self, d80par: v.d80par, parSenior: v.parSenior, homeInt: v.homeInt, homePrin: v.homePrin,
      c80: v.c80, nps1b: v.nps1b, special: v.special, pt: v.pt,
      meals: v._given.meals ? v.meals : "", bills: v._given.bills ? v.bills : "", ltaFare: v._given.ltaFare ? v.ltaFare : "", kids: v.kids, hostelKids: v.hostelKids,
      carWant: v._given.carWant ? v.carWant : "", carsz: v.carsz, driver: v.driver, minBasicPct: v.minBasic, npsMax: v.npsMax, pfFull: v.pfFull,
      year: TB.year(), today: v.today };
  }

  var rg = function (k) { return k === "new" ? "New regime" : "Old regime"; };
  var cell = function (n, bold) { return (bold ? "<b>" : "") + (n ? M(n) : "–") + (bold ? "</b>" : ""); };

  function tables(r) {
    var c = r.cur, o = r.opt;
    var cs = r.currentStruct, sn = o["new"].s, so = o.old.s;
    var rows = [
      ["Basic pay", cs.basic, sn.basic, so.basic],
      ["HRA", cs.hra, sn.hra, so.hra],
      ["Employer PF", cs.erPF, sn.erPF, so.erPF],
      ["Employer NPS", cs.nps, sn.nps, so.nps],
      ["Meal card", cs.food, sn.food, so.food],
      ["Phone and internet", cs.phone, sn.phone, so.phone],
      ["Gift vouchers", cs.gifts, sn.gifts, so.gifts],
      ["Leave travel allowance", cs.lta, sn.lta, so.lta],
      ["Children’s education and hostel", cs.edu, sn.edu, so.edu],
      ["Car lease", cs.car, sn.car, so.car],
      ["Gratuity", cs.gratuity, sn.gratuity, so.gratuity],
      ["Bonus or variable pay", cs.bonus, sn.bonus, so.bonus],
      ["Special allowance (the rest, fully taxed)", cs.special, sn.special, so.special]
    ].filter(function (x) { return x[1] || x[2] || x[3]; });
    var t1 = { head: ["Pay structure a year", "Current", "Best for new regime", "Best for old regime"],
      rows: rows.map(function (x) { return [x[0], x[1] || "–", x[2] || "–", x[3] || "–"]; }),
      foot: ["Total (your CTC)", r.ctc, r.ctc, r.ctc] };
    var row = function (lbl, f) { return [lbl].concat(f); };
    var t2 = { head: ["Result", "Current, new", "Current, old", "Best, new", "Best, old"], rows: [
      row("Taxable salary after exemptions", [c["new"].G, c.old.G, o["new"].t.G, o.old.t.G]),
      row("Tax a year", [c["new"].tax, c.old.tax, o["new"].t.tax, o.old.t.tax]),
      row("In-hand pay a month", [c["new"].inHandM, c.old.inHandM, o["new"].t.inHandM, o.old.t.inHandM]),
      row("Goes to PF, NPS and savings a month", [K(c["new"].retire / 12), K(c.old.retire / 12), K(o["new"].t.retire / 12), K(o.old.t.retire / 12)])
    ] };
    return T.table(t1) + "<p></p>" + T.table(t2);
  }

  function leverTable(r) {
    var rows = r.levers.map(function (L) {
      var m = r.opt;
      var marg = function (g) { var v = L.k === "basic" ? "–" : (m[g].marg[L.k] || 0); return v === "–" ? v : v || "–"; };
      return [L.name, L.limit, L.reg === "both" ? "Both" : L.reg === "old" ? "Old" : "New", r.alone["new"][L.k] || "–", r.alone.old[L.k] || "–", marg("new"), marg("old")];
    });
    return T.table({ head: ["Lever", "Limit and conditions", "Regime", "Alone, new", "Alone, old", "In the stack, new", "In the stack, old"], rows: rows,
      foot: ["All together", "", "", "", "", r.curTax["new"] - r.optTax["new"], r.curTax.old - r.optTax.old] });
  }

  function sens(r) {
    var rows = r.sensitivity.map(function (x) {
      return [x.pc + "% (" + M(x.basic) + ")", x["new"].tax, x["new"].inHandM, x.old.tax, x.old.inHandM];
    });
    return T.table({ head: ["Basic as share of CTC", "Tax, new", "In-hand a month, new", "Tax, old", "In-hand a month, old"], rows: rows });
  }

  function actionsHtml(r) {
    if (!r.actions.length) return "";
    return "<ol class=\"pro-acts\">" + r.actions.map(function (a) {
      return "<li><b>" + a.title + "</b>" + (a.rupees > 0 ? " <em>saves about " + M(a.rupees) + " a year</em>" : a.rupees < 0 ? " <em>costs about " + M(-a.rupees) + " more on its own; counted in the total</em>" : "") +
        "<br>" + a.how + (a.docs.length ? "<br><small>Keep: " + a.docs.join("; ") + "</small>" : "") + "</li>";
    }).join("") + "</ol>";
  }

  TB.tool({
    reset: function () { P.store.clearStep(SHARED, "restructure"); },
    calc: function (v) {
      if (!v.ctc) return { empty: true, emptySub: "Enter your CTC, the yearly total on your offer letter, and the parts you know." };
      v.today = new Date().toISOString().slice(0, 10);
      var r = P.restructure(input(v));
      if (r.empty) return { empty: true, emptySub: "Enter your CTC." };
      if (r.currentStruct.special < 0) return { empty: true, emptySub: "The parts you entered add up to more than your CTC. Check them against your offer letter." };
      var best = r.regimeWin, mb = r.cur[r.curBasis].inHandM, ma = r.opt[best].t.inHandM;
      if (Math.min(r.cur[r.curBasis].inHand, r.opt[best].t.inHand) < 0) return { empty: true, emptySub: "With these figures your own PF and the tax on your pay come to more than your pay, so nothing would be left in hand. Check your own PF: it is usually 12% of basic pay, and even with voluntary PF it is at most all of your basic pay." };
      var verdict = r.saving > 0 ? "A restructured salary could cut your tax by <em>" + M(r.saving) + "</em> a year" : "Restructuring saves little or no tax for you";
      var sub = "Tax goes from " + M(r.curTax[r.curBasis]) + " now (" + rg(r.curBasis).toLowerCase() + ") to " + M(r.optTax[best]) + " after (" + rg(best).toLowerCase() + "). The actions below add up to the saving. In-hand pay is " + M(ma) + " a month, against " + M(mb) + " now. " +
        (r.opt[best].t.retire > r.cur[r.curBasis].retire ? M(K((r.opt[best].t.retire - r.cur[r.curBasis].retire) / 12)) + " a month more goes to PF and NPS, which is yours but locked until later. " : "") + (r.winNote || "");
      var cmp = ["new", "old"].map(function (k) {
        return { label: rg(k) + ", best structure: tax a year", value: r.optTax[k], win: r.optTax[k] <= r.optTax[k === "new" ? "old" : "new"],
          rows: [["Current structure", r.curTax[k]], ["Saved", r.curTax[k] - r.optTax[k]], ["In-hand a month now", r.cur[k].inHandM], ["In-hand a month after", r.opt[k].t.inHandM]] };
      });
      var html = "<h3>Current against best, side by side</h3>" + tables(r) +
        "<h3>What each lever saves</h3><p>“Alone” is the lever applied to your current structure with nothing else changed. “In the stack” is what it adds after the levers above it. Rupees of tax a year.</p>" + leverTable(r) +
        (r.actions.length ? "<h3>What to ask for, biggest saving first</h3>" + actionsHtml(r) : "") +
        "<h3>Does a lower basic help?</h3><p>Each row builds the best structure at that basic and shows tax and in-hand pay. A higher basic raises PF, gratuity, HRA and NPS limits; a lower basic leaves more flexible pay.</p>" + sens(r);
      var work = [["Your CTC", "From your offer letter", r.ctc]];
      ["new", "old"].forEach(function (k) {
        var e = r.opt[k].t;
        work.push([rg(k) + ": taxable salary", "CTC less gratuity, employer PF and tax-free parts (" + M(e.exTot) + ")" + (e.over ? ", plus " + M(e.over) + " over the ₹7.5 lakh employer PF and NPS limit" : ""), e.G]);
        work.push([rg(k) + ": deductions", k === "new" ? "Employer NPS only" : "Employer NPS, 80C (own PF and savings), 80D, own NPS, professional tax", e.ded]);
        (e.t.lines || []).forEach(function (l) { work.push([rg(k) + ": " + l[0], "", l[1]]); });
      });
      work.push(["Hedges", r.hedges.join(" "), ""]);
      var notes = r.hedges.slice();
      var csv = [["Pay structure a year", "Current", "Best for new regime", "Best for old regime"]];
      var cs = r.currentStruct, sn = r.opt["new"].s, so = r.opt.old.s;
      [["Basic pay", "basic"], ["HRA", "hra"], ["Employer PF", "erPF"], ["Employer NPS", "nps"], ["Meal card", "food"], ["Phone and internet", "phone"], ["Gift vouchers", "gifts"],
        ["Leave travel allowance", "lta"], ["Children’s education and hostel", "edu"], ["Car lease", "car"], ["Gratuity", "gratuity"], ["Bonus or variable pay", "bonus"], ["Special allowance", "special"]
      ].forEach(function (x) { if (cs[x[1]] || sn[x[1]] || so[x[1]]) csv.push([x[0], cs[x[1]] || 0, sn[x[1]] || 0, so[x[1]] || 0]); });
      csv.push(["Total (your CTC)", r.ctc, r.ctc, r.ctc], []);
      csv.push(["Result a year", "Current, new regime", "Current, old regime", "Best, new regime", "Best, old regime"],
        ["Taxable salary after exemptions", r.cur["new"].G, r.cur.old.G, r.opt["new"].t.G, r.opt.old.t.G],
        ["Tax", r.curTax["new"], r.curTax.old, r.optTax["new"], r.optTax.old],
        ["In-hand pay a month", r.cur["new"].inHandM, r.cur.old.inHandM, r.opt["new"].t.inHandM, r.opt.old.t.inHandM], []);
      csv.push(["Action (the saving is the sum of these)", "Saves a year (rupees)", "Do by", "How"]);
      r.actions.forEach(function (a) { csv.push([a.title, a.rupees, a.by, a.how]); });
      csv.push(["Total saving a year", r.saving]);
      // Save for the report page.
      try {
        localStorage.setItem("tb-pro-restructure", JSON.stringify({ v: 1, at: r.at, year: r.year, saving: r.saving, regime: r.regimeWin, headline: r.headline, actions: r.actions.map(function (a) { return { id: a.id, title: a.title, rupees: a.rupees, by: a.by, docs: a.docs, how: a.how }; }) }));
      } catch (e) {}
      return { verdict: verdict, sub: sub, cmp: cmp, html: html, work: work, notes: notes, csv: csv,
        n: { saving: r.saving, win: r.regimeWin, curNew: r.curTax["new"], curOld: r.curTax.old, optNew: r.optTax["new"], optOld: r.optTax.old,
          inHandNowM: mb, inHandAfterM: ma, actions: r.actions.length, firstAction: r.actions[0] ? r.actions[0].rupees : 0 } };
    }
  });

  // Shared planning inputs: prefill from "tb-pro", and write back what this page collects.
  var form = document.getElementById("tf");
  if (!form) return;
  var setField = function (id, val) {
    var el = form.querySelector("#" + id) || form.querySelector('[data-seg="' + id + '"]');
    if (!el || val == null || val === "") return;
    if (el.classList.contains("seg")) { el.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-v") === String(val)); }); }
    else if (el.type === "checkbox") el.checked = val === true || val === "1" || val === 1;
    else el.value = typeof val === "number" ? val.toLocaleString("en-IN") : val;
  };
  var shared = read("tb-pro");
  if (!LINK) { SHARED.forEach(function (k) { if (shared[k] != null) setField(k, shared[k]); }); form.dispatchEvent(new Event("input", { bubbles: true })); }
  form.addEventListener("input", save); form.addEventListener("change", save); form.addEventListener("click", function (e) { if (e.target.closest(".seg button")) var t = e.isTrusted; setTimeout(function () { if (t) LINK = false; save(); }, 0); });
  var DEF = { city: "metro", regime: "best" };   // a choice left on its default is not saved, so opening the page stores nothing
  function save(e) {
    if (LINK) { if (e && e.isTrusted) LINK = false; else return; }
    var ch = {}, o = read("tb-pro");
    SHARED.forEach(function (k) {
      var el = form.querySelector("#" + k) || form.querySelector('[data-seg="' + k + '"]');
      if (!el) return;
      var val;
      if (el.classList.contains("seg")) { var b = el.querySelector('button[aria-pressed="true"]'); val = b ? b.getAttribute("data-v") : ""; if (val === DEF[k] && !(k in o)) val = ""; }
      else if (el.type === "checkbox") val = el.checked;
      else { val = String(el.value || "").trim(); val = val === "" ? "" : TB.tax.parse(val); }
      ch[k] = BOOL[k] ? !!val : val;
    });
    if (+ch.ctc > 0) ch.gross = undefined;   // a pay figure typed on step 2 is dropped once a CTC is the source of pay
    P.store.patch(ch);
  }
})();
