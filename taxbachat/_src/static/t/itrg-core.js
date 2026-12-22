/* What to type where: a checklist of the figures to enter in an ITR-1 or ITR-2 return, from the facts on this page.
   TB.itrg.build(v) is a pure function, so tests can check it. The page script (itrg-page.js) fills the form from
   what other tools saved in this browser and keeps the ticks. TB.tax does every sum of tax. */
(function () {
  var T = TB.T, M = T.money, LIM = TB.tax.L;
  var G = (TB.itrg = {});
  var YEARS = ["2026-27", "2025-26", "2024-25", "2023-24"];

  // Where each form's figures go. Names are the plain-word labels used on this page; the portal's own may differ.
  var A_ITR = {
    1: { sal: "Salary income", hp: "House property", os: "Other sources", cg: "Capital gains", via: "Deductions (Chapter VI-A)", ti: "Total income and tax", tax: "Tax paid" },
    2: { sal: "Schedule S (salary)", hp: "Schedule HP (house property)", os: "Schedule OS (other sources)", cg: "Schedule CG (capital gains)", via: "Schedule VI-A (deductions)", ti: "Part B-TI and Part B-TTI (total income and tax)", tax: "Schedules TDS and TCS, and tax paid" }
  };
  G.PAGE = A_ITR;

  G.form = function (v, R, letOutNet) {
    var g = function (k) { return Math.max(0, +v[k] || 0); };
    var lt = g("ltcg112a") > LIM.ltcgExempt ? "b" : g("ltcg112a") > 0 ? "s" : "";
    var r = TB.fguide.itr({ rs: v.res === "nr" ? "nr" : "res", who: "ind", sal: g("salary") > 0 ? "yes" : "", hp: String(v.hp || "0"),
      lt: lt, st: g("stcg111a") > 0 || g("stcgslab") > 0 ? "yes" : "", oth: g("ltcg112") > 0 || g("ltcg112idx") > 0 ? "yes" : "",
      vda: g("vda") > 0 ? "yes" : "", fa: v.fa ? "yes" : "", lot: g("lottery") > 0 ? "yes" : "", biz: v.biz ? (v.bizkind === "pres" ? "pres" : "books") : "none",
      big: R && R.ti > 5e6 ? "yes" : "", loss: letOutNet < 0 ? "yes" : "" });
    return r && r.n ? r.n.form : 0;
  };

  G.build = function (v) {
    var g = function (k) { return Math.max(0, +v[k] || 0); };
    var src = v._src || {};
    var year = YEARS.indexOf(v.year) >= 0 ? v.year : TB.tax.YEAR, y0 = +year.slice(0, 4);
    var age = Math.round(g("age")), res = v.res !== "nr", senior = res && age >= 60, old = v.regime === "old";
    var sal = g("salary"), exRaw = g("hraex") + g("lta") + g("oexempt"), exempt = Math.min(sal, exRaw);
    var pt = Math.min(g("pt"), 2500, Math.max(0, sal - exempt));
    var govt = v.emp === "govt", basic = g("basic"), enps = Math.min(g("enps"), sal);
    var rN = y0 >= 2024 || govt ? 0.14 : 0.1, rO = govt ? 0.14 : 0.1;
    if (!basic && enps > 0) basic = Math.round(sal * 0.5);
    var npsN = Math.min(enps, Math.round(basic * rN)), npsO = Math.min(enps, Math.round(basic * rO));
    var lrent = g("lrent"), mtax = g("mtax"), lint = g("lint"), home = g("home");
    var nav = Math.max(0, lrent - mtax), r30 = Math.round(nav * 0.3), letOut = nav - r30 - lint, soi = Math.min(home, LIM.home24b);
    var sav = g("sav"), fd = g("fd"), div = g("div"), fpen = g("fpen"), oth = g("oth"), lot = g("lottery");
    var third = Math.round(fpen / 3), fpN = Math.min(third, y0 >= 2024 ? 25000 : 15000), fpO = Math.min(third, 15000);
    var SP = { stcg111a: g("stcg111a"), ltcg112a: g("ltcg112a"), ltcg112: g("ltcg112"), ltcg112idx: g("ltcg112idx"), vda: g("vda"), lottery: lot };
    var stslab = g("stcgslab");
    var income = sal + lrent + sav + fd + div + fpen + oth + stslab + lot + SP.stcg111a + SP.ltcg112a + SP.ltcg112 + SP.ltcg112idx + SP.vda;
    if (!income) return { empty: true };

    var tta = senior ? 0 : Math.min(sav, LIM.tta), ttb = senior ? Math.min(sav + fd, LIM.ttb) : 0;
    var d80 = Math.min(g("d80"), age >= 60 ? LIM.d80Senior : LIM.d80) + Math.min(g("d80p"), v.parsen ? LIM.d80Senior : LIM.d80);
    // Your own NPS: TB.tax.npsOwn, the rule every page shares. Up to LIM.nps1b under 80CCD(1B); the rest under 80CCD(1), up to
    // 10% of basic pay (half the salary if basic is blank) or, with no salary, 20% of gross income, inside the 80C limit.
    var npsSp = TB.tax.npsOwn(g("nps1b"), sal ? 0.1 * (g("basic") || Math.round(sal * 0.5)) : 0.2 * income, g("c80"));
    var c80 = Math.min(g("c80"), LIM.c80), ccd1 = npsSp.ccd1In, n1b = npsSp.b1;
    var dOldSum = c80 + ccd1 + n1b + d80 + g("e80") + g("g80") + tta + ttb + g("odd") + npsO + g("dboth"), dNewSum = npsN + g("dboth");
    var slabN = sav + fd + fpen - fpN + oth + stslab, slabO = sav + fd + fpen - fpO + oth + stslab;
    var base = { year: year, age: age, resident: res, div: div };
    Object.keys(SP).forEach(function (k) { base[k] = SP[k]; });
    var run = function (o) { return TB.tax.compute(Object.assign({}, base, o)); };
    var N = run({ regime: "new", salary: sal, hp: letOut, other: slabN, dedNew: dNewSum });
    var O = run({ regime: "old", salary: sal - exempt - pt, hp: letOut - soi, other: slabO, dedOld: dOldSum });
    var R = old ? O : N, X = old ? N : O;
    var hpNet = old ? Math.max(-LIM.hpLoss, letOut - soi) : Math.max(0, letOut);
    var form = G.form(v, R, letOut);
    var out = { n: { form: form, tax: R.total, taxOther: X.total, ti: R.ti, lines: 0 } };
    if (form >= 3) { out.other = form; return out; }

    var P = A_ITR[form], rows = [];   // a row's id is its key, so a tick stays with its line when another line comes or goes
    // Each line: schedule, label in plain words, amount or text, source (the field it came from), check-against note.
    var L = function (sched, label, amt, from, check, o) {
      o = o || {};
      if (o.skip0 && !amt) return;
      var s = o.src || (from && src[from]) || (from ? "You typed it on this page" : "Worked out here");
      rows.push({ id: "t_" + (o.key || sched.slice(0, 3).toLowerCase()), sched: sched, label: label, amt: amt, src: s, check: check || "" });
    };
    var f16 = "Form 16 (Form 130 from 2026-27), Part B", ais = "AIS and Form 26AS";

    // Salary
    L(P.sal, "Gross salary", sal, "salary", f16 + ": gross salary. Also the salary in your " + ais + ".", { key: "sal" });
    if (old || exRaw) {
      L(P.sal, "House rent allowance that is tax-free (section 10(13A), now Schedule III item 11 of the 2025 Act)", old ? Math.min(g("hraex"), sal) : 0, "hraex",
        f16 + ", the exempt allowances table." + (old ? "" : " The new regime allows none: leave it blank."), { skip0: !g("hraex"), key: "hra" });
      L(P.sal, "Leave travel allowance that is tax-free (section 10(5), now Schedule III)", old ? g("lta") : 0, "lta", f16 + ", the exempt allowances table." + (old ? "" : " New regime: leave blank."), { skip0: !g("lta"), key: "lta" });
      L(P.sal, "Other tax-free allowances, such as children’s education (section 10(14), now Schedule III)", old ? g("oexempt") : 0, "oexempt",
        f16 + ", the exempt allowances table. The new number of each item is not confirmed on this site: use the portal’s list." + (old ? "" : " New regime: leave blank."), { skip0: !g("oexempt"), key: "oth" });
    }
    L(P.sal, "Standard deduction on salary (section 16(ia), now 19)", Math.min(sal, R.std || 0), null, f16 + ": standard deduction. The portal may fill it for you.", { src: "Set by the regime and the year", key: "std" });
    if (old) L(P.sal, "Professional tax (section 16(iii), now 19)", pt, "pt", f16 + ": tax on employment.", { skip0: !g("pt"), key: "pt" });
    var salNet = Math.max(0, sal - (old ? exempt + pt : 0) - (R.std || 0));
    L(P.sal, "Income from salary after these", salNet, null, f16 + ": income chargeable under the head Salaries.", { src: "Added up from the lines above", key: "salnet" });

    // House property
    if (home && old) L(P.hp, "Home you live in: interest on the home loan (section 24(b), now 22)", soi, "home", "The lender’s interest certificate. The cap is " + T.lakh(LIM.home24b) + ".", { key: "hpself" });
    if (home && !old) L(P.hp, "Home you live in: interest on the home loan", 0, "home", "The new regime allows nothing for it: leave it blank.", { key: "hpself0" });
    if (lrent || lint || mtax) {
      L(P.hp, "Let-out home: rent received in the year", lrent, "lrent", "Your rent receipts and bank credits. Also look for rent in the " + ais + ".", { key: "hprent" });
      L(P.hp, "Let-out home: municipal tax you paid", mtax, "mtax", "The property tax receipts.", { skip0: !mtax, key: "hpmt" });
      L(P.hp, "Let-out home: standard deduction of 30% of the rent after municipal tax", r30, null, "The form usually works this out for you.", { src: "Worked out here", key: "hp30" });
      L(P.hp, "Let-out home: interest on the loan (section 24(b), now 22)", lint, "lint", "The lender’s interest certificate.", { skip0: !lint, key: "hpint" });
    }
    L(P.hp, "Income or loss from house property that goes to the total", hpNet, null,
      (old ? "A loss sets off other income up to " + T.lakh(LIM.hpLoss) + ". " : "In the new regime a loss does not set off other income. ") + "The form carries the rest forward in an ITR-2." +
      (form === 1 && +v.hp === 2 ? " Two houses in an ITR-1 is a change in the newer forms: check the form you open, and use ITR-2 if it does not take them." : ""), { src: "Added up from the lines above", skip0: !(home || lrent || lint), key: "hptot" });

    // Other sources
    L(P.os, "Interest from savings accounts", sav, "sav", "Bank interest certificates and the " + ais + ".", { skip0: !sav, key: "ossav" });
    L(P.os, "Interest on deposits, bonds and the like", fd, "fd", "Form 16A from the bank, and the " + ais + ".", { skip0: !fd, key: "osfd" });
    L(P.os, "Dividends", div, "div", "The " + ais + " and the company or fund statements.", { skip0: !div, key: "osdiv" });
    if (fpen) {
      L(P.os, "Family pension received", fpen, "fpen", "The payer’s statement.", { key: "osfp" });
      L(P.os, "Family pension deduction (section 57(iia), now 93)", old ? fpO : fpN, null, "A third of it, up to ₹" + (old ? "15,000" : (y0 >= 2024 ? "25,000" : "15,000")) + ".", { src: "Worked out here", key: "osfpd" });
    }
    L(P.os, "Any other income (gifts, interest on a refund and the like)", oth, "oth", "The " + ais + ".", { skip0: !oth, key: "osoth" });
    if (lot) L(P.os, "Lottery, game-show and online-game winnings", lot, "lottery", "The payer’s TDS certificate and the " + ais + ". These are taxed at a flat rate.", { key: "oslot" });

    // Capital gains: ITR-1 takes only long-term gains on listed shares and funds, up to ₹1.25 lakh
    if (SP.ltcg112a) L(P.cg, form === 1 ? "Long-term gains on listed shares and equity funds (section 112A, now 198)" : "Long-term gains on listed shares and equity funds (section 112A, now 198), in the 112A table",
      SP.ltcg112a, "ltcg112a", "Your broker’s capital gains statement and the " + ais + ". Enter the gain before the " + T.lakh(LIM.ltcgExempt) + " exemption: the form applies it.", { key: "cg112a" });
    if (form === 2) {
      L(P.cg, "Short-term gains on listed shares and equity funds (section 111A; new number not confirmed here)", SP.stcg111a, "stcg111a", "The broker’s statement and the " + ais + ".", { skip0: !SP.stcg111a, key: "cg111a" });
      L(P.cg, "Other long-term gains without indexation (section 112, now 197)", SP.ltcg112, "ltcg112", "Sale deed, purchase deed, cost records, the " + ais + ".", { skip0: !SP.ltcg112, key: "cg112" });
      L(P.cg, "Long-term gains with indexation, for land or buildings bought before 23 July 2024", SP.ltcg112idx, "ltcg112idx", "Sale deed, purchase deed and the cost inflation index table.", { skip0: !SP.ltcg112idx, key: "cg112i" });
      L(P.cg, "Other short-term gains taxed at your slab rates", stslab, "stcgslab", "Statements from the fund house or the registrar, and the " + ais + ".", { skip0: !stslab, key: "cgslab" });
      L(P.cg, "Crypto and other virtual digital assets (Schedule VDA)", SP.vda, "vda", "Exchange statements and the " + ais + ". No loss is set off.", { skip0: !SP.vda, key: "cgvda" });
    }

    // Deductions (Chapter VI-A). In the new regime only employer NPS and a few others are allowed.
    if (old) {
      L(P.via, "80C (now 123): PPF, EPF, ELSS, life cover, tuition fees and the like", c80, "c80", "Your receipts and certificates. Form 16 lists what your employer has seen.", { skip0: !c80, key: "v80c" });
      L(P.via, "Your own NPS above " + M(LIM.nps1b) + ", 80CCD(1) (now 124), inside the " + T.lakh(LIM.c80) + " 80C limit", ccd1, "nps1b", "The NPS statement. What is above " + M(LIM.nps1b) + " counts here, up to 10% of basic pay, after your 80C items.", { skip0: !ccd1, key: "v1" });
      L(P.via, "Your own NPS, 80CCD(1B) (now 124)", n1b, "nps1b", "The NPS statement.", { skip0: !n1b, key: "v1b" });
      L(P.via, "Health insurance, 80D (now 126)", d80, "d80", "Premium receipts.", { skip0: !d80, key: "v80d" });
      L(P.via, "Education-loan interest, 80E (now 129)", g("e80"), "e80", "The lender’s interest certificate.", { skip0: !g("e80"), key: "v80e" });
      L(P.via, "Donations, 80G (now 133)", g("g80"), "g80", "The charity’s receipts, with its 80G registration number.", { skip0: !g("g80"), key: "v80g" });
      L(P.via, "Savings interest, " + (senior ? "80TTB" : "80TTA") + " (now 153)", tta + ttb, null, "Worked out from your interest.", { src: "Worked out here", skip0: !(tta + ttb), key: "vtt" });
      L(P.via, "Other old-regime deductions (80DD, 80DDB, 80U, 80GG and the rest)", g("odd"), "odd", "The certificates for each.", { skip0: !g("odd"), key: "voth" });
    }
    L(P.via, "Employer’s NPS contribution, 80CCD(2) (now 124)", old ? npsO : npsN, "enps", "Form 16 and the NPS statement. It should already be in your gross salary.", { skip0: !(old ? npsO : npsN), key: "venps" });
    L(P.via, "Other deductions both regimes allow (80CCH, 80JJAA)", g("dboth"), "dboth", "The certificates for each.", { skip0: !g("dboth"), key: "vboth" });
    L(P.via, "Total deductions under Chapter VI-A", old ? dOldSum : dNewSum, null, "Form 16 shows only what your employer allowed.", { src: "Added up from the lines above", key: "vtot" });

    // Total income and tax
    L(P.ti, "Total income after deductions", R.ti, null, "Compare with Part B of Form 16 and the portal’s own tax computation.", { src: "Worked out with the tax engine", key: "ti" });
    L(P.ti, "Tax on slab income", R.slabTax, null, "The return computes this itself.", { src: "Worked out with the tax engine", key: "tslab" });
    if (R.specialTax) L(P.ti, "Tax on capital gains and other special-rate income", R.specialTax, null, "The return computes this itself.", { src: "Worked out with the tax engine", key: "tspec" });
    if (R.rebate) L(P.ti, "Rebate (section 87A, now 156)", R.rebate, null, "The return computes this itself.", { src: "Worked out with the tax engine", key: "treb" });
    if (R.surcharge) L(P.ti, "Surcharge", R.surcharge, null, "The return computes this itself.", { src: "Worked out with the tax engine", key: "tsur" });
    L(P.ti, "Health and education cess, and the total tax", R.total, null, "The return computes this itself. If your figure differs, find which line differs first.", { src: "Worked out with the tax engine", key: "ttot" });

    // Tax paid
    var tds = g("tds"), tcs = g("tcs"), adv = g("adv");
    L(P.tax, "TDS: tax cut at source, entered deductor by deductor", tds, "tds", "Form 16 Part A for salary; Form 26AS and the AIS for the rest. Enter each deductor’s TAN and amount.", { key: "ptds" });
    L(P.tax, "TCS: tax collected at source", tcs, "tcs", "Form 26AS and the seller’s certificate.", { skip0: !tcs, key: "ptcs" });
    L(P.tax, "Advance tax and self-assessment tax paid", adv, "adv", "Your challans (BSR code, date, serial number) and Form 26AS.", { skip0: !adv, key: "padv" });
    var net = R.total - tds - tcs - adv;
    L(P.tax, net >= 0 ? "Tax still to pay" : "Refund you can expect", Math.abs(net), null,
      net >= 0 ? "Pay it, then enter the challan, before you submit." : "Check the bank account you will receive it in is validated on the portal.", { src: "Worked out here", key: "pnet" });

    // Regime choice
    rows.unshift({ id: "t_reg", sched: P.ti, label: "Regime to choose in the return", amt: old ? "Old regime" : "New regime",
      src: "Your choice on this page", check: "Tax in this regime " + M(R.total) + "; in the other regime " + M(X.total) + (X.total < R.total ? " (lower)" : X.total > R.total ? " (higher)" : "") + ". The portal asks you to choose." });

    var seq = [P.sal, P.hp, P.os, P.cg, P.via, P.ti, P.tax], ord = {};
    seq.forEach(function (s, i) { ord[s] = i; });
    rows.sort(function (a, b) { return (ord[a.sched] || 0) - (ord[b.sched] || 0); });
    out.form = form; out.rows = rows; out.R = R; out.X = X;
    out.n.lines = rows.length; out.n.net = net;
    return out;
  };

  G.html = function (r, ticks) {
    var by = [], idx = {};
    r.rows.forEach(function (x) { if (!(x.sched in idx)) { idx[x.sched] = by.length; by.push({ name: x.sched, rows: [] }); } by[idx[x.sched]].rows.push(x); });
    return by.map(function (b) {
      return "<section class=\"itrg-s\"><h3>" + TB.esc(b.name) + "</h3><ul class=\"itrg-l\">" + b.rows.map(function (x) {
        var amt = typeof x.amt === "number" ? M(x.amt) : TB.esc(x.amt);
        return "<li><label><input type=\"checkbox\" data-k=\"" + x.id + "\"" + (ticks && ticks[x.id] ? " checked" : "") + "><span class=\"itrg-b\"><span class=\"itrg-t\">" + TB.esc(x.label) + "</span>" +
          "<span class=\"itrg-a\">" + amt + "</span></span></label><p class=\"itrg-n\"><b>Came from:</b> " + TB.esc(x.src) + ". <b>Check against:</b> " + TB.esc(x.check) + "</p></li>";
      }).join("") + "</ul></section>";
    }).join("");
  };

  G.csv = function (r) {
    var head = ["Form", "Where in the return", "Field in plain words", "Amount", "Where the figure came from", "Check against", "Done"];
    return [head].concat(r.rows.map(function (x) { return ["ITR-" + r.form, x.sched, x.label, x.amt, x.src, x.check, ""]; }));
  };
})();
