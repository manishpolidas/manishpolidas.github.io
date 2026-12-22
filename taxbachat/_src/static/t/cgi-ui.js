/* Capital gains statement analyser, the page. calc turns the form (with the CSV in its text box) into the result;
   render draws what depends on the file: the column selects, the 31 January 2018 price fields and the table of
   rows. The file and everything read from it stay in this page's memory: the text box, the column selects, the
   price fields and the row choices are marked data-nosave and data-noshare, so they are never saved or put in links. */
(function () {
  var T = TB.T, C = TB.cgi, D = document, esc = TB.esc;
  var $ = function (id) { return D.getElementById(id); };
  var MAPS = "tb-cgi-maps", PAGE = 50;
  var ui = { sig: "", built: "", gf: null, file: "", filter: "all", page: 0, X: null, ctx: null };

  // Rates and the LTCG exemption from tax.js (the keys st20, lt125 are names only).
  var SP = {}; TB.tax.SPECIAL.forEach(function (s) { SP[s.key] = s.rate; });
  var EX = TB.tax.L.ltcgExempt, EXL = T.lakh(EX), pc = function (r) { return T.pct(r, 1); };
  var ST = pc(SP.stcg111a), LT = pc(SP.ltcg112a), LT2 = pc(SP.ltcg112);
  var BN = {
    st20: ["Short-term gains on listed shares and equity funds", ST],
    lt125: ["Long-term gains on listed shares and equity funds", LT + " above " + EXL],
    lt112: ["Other long-term gains", LT2],
    stslab: ["Other short-term gains", "Slab rate"],
    st76: ["Debt funds bought from 1 April 2023", "Slab rate"],
    intra: ["Intraday trading, as business income", "Slab rate"],
    fo: ["F&O, as business income", "Not counted here"]
  };
  var TAXED = {
    st20: "Short-term, " + ST, lt125: "Long-term, " + LT, lt112: "Long-term, " + LT2, stslab: "Short-term, slab rate",
    st76: "Slab rate, however long held", intra: "Intraday, business income", fo: "F&O, not counted"
  };
  // Sections: the Income-tax Act, 1961 for sales in 2025-26; the Income-tax Act, 2025 for 2026-27.
  var SEC = { st20: ["111A", "196"], lt125: ["112A", "198"], lt112: ["112", "197"], st76: ["50AA", "76"] };
  function sec(bk, yr) {
    var s = SEC[bk];
    if (!s) return "";
    return yr === "2025-26" ? "section " + s[0] : "section " + s[1] + " (" + s[0] + " before April 2026)";
  }
  var WHERE = {
    st20: "Schedule CG, short-term gains on shares and equity funds where STT was paid",
    lt125: "Schedule 112A, sale by sale (scrip by scrip for anything bought on or before 31 January 2018), which fills Schedule CG",
    lt112: "Schedule CG, long-term gains on other assets, without indexation",
    stslab: "Schedule CG, short-term gains on other assets",
    st76: "Schedule CG, the row for gains that are short-term under the debt fund rule",
    intra: "ITR-3, Schedule BP, as speculative business income",
    fo: "ITR-3, Schedule BP, as business income"
  };
  var LEFT = { year: "Left out: sold in another tax year", skip: "Left out by you", nobuy: "Left out: no buy found",
    dates: "Left out: sold before the buy date" };

  var money = function (n) { return T.val(Math.round(n)); };
  var qty = function (n) { return n == null ? "" : (+(+n).toFixed(4)).toLocaleString("en-IN", { maximumFractionDigits: 4 }); };
  var r2 = function (n) { return n == null ? "" : Math.round(n * 100) / 100; };
  var col = function (i) { var s = ""; i++; while (i > 0) { var m = (i - 1) % 26; s = String.fromCharCode(65 + m) + s; i = (i - m - 1) / 26; } return s; };
  var plural = function (n, one, many) { return n.toLocaleString("en-IN") + " " + (n === 1 ? one : many || one + "s"); };
  var join = function (a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; };
  function parseO(s) { try { var o = JSON.parse(s || "{}"); return o && typeof o === "object" ? o : {}; } catch (e) { return {}; } }

  // The person's column choices, when the selects belong to this file (cgi_sig says which header and kind).
  function fromV(v, mode, P) {
    var map = { _ch: P.det[mode]._ch };
    C.SLOTS[mode].forEach(function (s) {
      var x = v["cgi_m_" + s[0]];
      map[s[0]] = x === "*" ? "*" : x === "" || x == null || isNaN(+x) ? -1 : +x;
    });
    return map;
  }

  function calc(v) {
    var text = v.cgi_csv || "";
    if (!/\S/.test(text)) return { empty: true, emptySub: "Choose your CSV file, paste it in the box, or try the sample." };
    var P = C.load(text);
    if (P.err) return { empty: true, emptySub: P.err, _cgi: { err: P.err } };
    var sv = String(v.cgi_sig || ""), same = sv.indexOf(P.sig + "#") === 0;
    var mode = same && (v.cgi_mode === "m" || v.cgi_mode === "t") ? v.cgi_mode : P.det.mode;
    var mine = sv === P.sig + "#" + mode, map = mine ? fromV(v, mode, P) : P.det[mode];
    var X = { P: P, sig: P.sig, mode: mode, map: map, mine: mine };
    var need = C.missing(mode, map);
    X.need = need;
    if (need.length) return { empty: true, emptySub: "Choose the column with " + join(need) + " under “Columns in your file”.", _cgi: X };
    var intra = v.cgi_intra !== false, fmv = {};
    Object.keys(v).forEach(function (k) { if (k.indexOf("cgi_fmv_") === 0 && v[k] > 0) fmv[k.slice(8)] = v[k]; });
    var B = C.build(P, mode, map, intra);
    var A = C.analyse(B.rows, { year: v.cgi_year, intra: intra, def: v.cgi_def, ovr: parseO(v.cgi_ovr), fmv: fmv });
    X.B = B; X.A = A;
    if (!B.rows.length) {
      return { empty: true, _cgi: X, emptySub: "We found the columns but no sales we could read" +
        (B.bad.length ? ": row " + B.bad[0].line + " has " + B.bad[0].why + "." : ". Check the columns below.") };
    }
    var S = C.settle(A.b, { regime: v.regime, year: A.year, age: v.age, resident: v.res !== "nr", salary: v.salary,
      other: v.other, ded: v.ded }, { st: v.bf_st, lt: v.bf_lt, sp: v.bf_sp });
    X.S = S;
    return result(X, v);
  }

  function result(X, v) {
    var P = X.P, A = X.A, S = X.S, b = A.b, cnt = A.cnt, yr = A.year, t = S.tax, L = S.left;
    var rg = t.regime === "old" ? "old regime" : "new regime";
    var used = function (k) { return b[k].c > 0; };
    var cg = ["st20", "lt125", "lt112", "stslab", "st76"], net = 0;
    cg.forEach(function (k) { net += S.net[k]; });
    var after = L.st20 + L.lt125 + L.lt112 + L.stslab + L.st76;
    var lossesUsed = S.used.st + S.used.lt, cf = S.cf.st + S.cf.stBf + S.cf.lt + S.cf.ltBf;

    // Totals by kind, before losses are set off between kinds.
    var trows = [];
    ["st20", "lt125", "lt112", "stslab", "st76", "intra", "fo"].forEach(function (k) {
      if (!used(k)) return;
      trows.push({ cls: k === "fo" ? "mu" : "", cells: [BN[k][0] + " <small class=\"cgi-sm\">" + plural(b[k].c, "sale") + "</small>",
        Math.round(b[k].g), b[k].l ? -Math.round(b[k].l) : 0, Math.round(b[k].n), BN[k][1]] });
    });
    var foot = ["Net capital gains", "", "", Math.round(net), ""];

    // Issues to look at, most important first.
    var iss = [];
    if (cnt.nobuy) iss.push("<b>" + plural(cnt.nobuy, "sale") + " with no buy in the file</b> (" + money(A.nobuyV) + " of sale value) " +
      (X.mode === "t" ? "were sold from shares bought before the file starts. Add those buys, or use your broker’s tax P&L instead." : "have no buy value. Check the buy value column."));
    if (A.need.length) {
      var open = A.need.filter(function (n) { return !n.given; }).length;
      if (open) iss.push("<b>Enter the 31 January 2018 price for " + plural(open, "holding") + "</b> bought before 1 February 2018, under “Bought before 1 February 2018”. Until then the gain counts from what you paid, which is more than the law taxes.");
    }
    if (cnt.guess) iss.push("<b>We guessed the type of " + plural(cnt.guess, "row") + ".</b> Check the Type column in the table below.");
    if (cnt.dates) iss.push(plural(cnt.dates, "row") + " sold before the buy date were left out: check the dates.");
    if (cnt.term) iss.push("<b>" + plural(cnt.term, "row") + " where your file’s short or long term differs from the dates.</b> We follow the dates and the rules for each type; debt funds bought from April 2023 are short-term however long they are held.");
    if (cnt.nodate) iss.push(plural(cnt.nodate, "row") + " had no buy date we could read: we used the file’s short or long term column, or short-term if there wasn’t one.");
    if (cnt.year) iss.push(plural(cnt.year, "row") + " sold outside tax year " + yr + " " + (cnt.year === 1 ? "was" : "were") + " left out. Change the tax year under “How to read the file” to see them.");
    if (X.B.bad.length) iss.push(plural(X.B.bad.length, "row") + " we couldn’t read: " + X.B.bad.slice(0, 3).map(function (x) { return "row " + x.line + " (" + esc(x.why) + ")"; }).join(", ") + (X.B.bad.length > 3 ? " and more" : "") + ".");
    if (cnt.fo) iss.push("F&O trades are business income, not capital gains, and are left out of the tax here. Work them out with the " +
      '<a href="' + TB.base + 'fo-tax-calculator/">F&O tax calculator</a> and add the profit to other income.');
    if (P.stt) iss.push("Your file has an STT column. STT can’t be deducted from capital gains, so we left it out of the charges.");

    // Losses: what was set off against what, and what carries forward.
    var so = [];
    var nm = function (k) { return k === "st20" ? "short-term gains at " + ST : k === "stslab" ? "other short-term gains" : k === "st76" ? "debt fund gains at slab rate" : k === "lt112" ? "other long-term gains" : "long-term gains on shares and equity funds"; };
    S.log.forEach(function (x) { so.push([(x[0] === "lt" ? "Long-term" : "Short-term") + " loss against " + nm(x[1]), -Math.round(x[2])]); });
    var setoff = "";
    if (S.stLoss || S.ltLoss || v.bf_st || v.bf_lt || v.bf_sp || S.net.intra < 0) {
      var rows = [];
      if (S.stLoss) rows.push(["Short-term loss this year", Math.round(S.stLoss), Math.round(S.used.stCur), Math.round(S.cf.st)]);
      if (S.ltLoss) rows.push(["Long-term loss this year", Math.round(S.ltLoss), Math.round(S.used.ltCur), Math.round(S.cf.lt)]);
      if (v.bf_st) rows.push(["Short-term loss from earlier years", Math.round(v.bf_st), Math.round(S.used.stBf), Math.round(S.cf.stBf)]);
      if (v.bf_lt) rows.push(["Long-term loss from earlier years", Math.round(v.bf_lt), Math.round(S.used.ltBf), Math.round(S.cf.ltBf)]);
      if (S.net.intra < 0) rows.push(["Intraday loss this year", -S.net.intra, 0, Math.round(S.cf.sp)]);
      if (v.bf_sp) rows.push(["Intraday loss from earlier years", Math.round(v.bf_sp), Math.round(S.used.sp), Math.round(S.cf.spBf)]);
      setoff = '<h3 class="cgi-h">Your losses</h3><p class="cgi-p">A short-term loss can reduce any capital gain; a long-term loss only long-term gains. ' +
        "We set them off where they save the most tax" + (S.log.length ? ": " + S.log.map(function (x) { return money(x[2]) + " against " + nm(x[1]); }).join(", ") : "") + ". " +
        "Intraday losses only reduce intraday profits. What’s left carries forward" + (cf || S.cf.sp || S.cf.spBf ? ", 8 years for capital losses and 4 for intraday, if you file your return by the due date" : "") + ".</p>" +
        '<div class="cgi-wt">' + T.table({ head: ["Loss", "Amount", "Set off now", "Carries forward"], rows: rows }) + "</div>";
    }

    // When the gains arose, quarter by quarter: the return asks for this, and it decides interest on advance tax.
    var qh = ["Kind of gain", "To 15 Jun", "16 Jun to 15 Sep", "16 Sep to 15 Dec", "16 Dec to 15 Mar", "16 to 31 Mar"];
    var qrows = [];
    ["st20", "lt125", "lt112", "stslab", "st76"].forEach(function (k) {
      if (used(k)) qrows.push([BN[k][0]].concat(A.q[k].map(function (x) { return Math.round(x); })));
    });
    var quarters = qrows.length ? '<h3 class="cgi-h">Gains by when you sold</h3><p class="cgi-p">Net gain or loss of each kind, by date of sale, before losses are set off between kinds. ' +
      "Schedule CG asks for this split after set-off, and it decides interest on " + '<a href="' + TB.base + 'advance-tax-calculator/">advance tax</a>.</p>' + '<div class="cgi-wt">' + T.table({ head: qh, rows: qrows }) + "</div>" : "";

    // Which return, and where each figure goes.
    var biz = used("intra") || used("fo");
    var onlySmall = !biz && cg.every(function (k) { return k === "lt125" || !used(k); }) && S.net.lt125 <= EX && !S.ltLoss && !cf && !v.bf_st && !v.bf_lt;
    var form = biz ? "<b>ITR-3</b>, because intraday or F&O trading is business income."
      : onlySmall ? "<b>ITR-1</b> can work: your only gains are long-term gains on shares and equity funds of " + EXL + " or less. Check its other conditions."
      : "<b>ITR-2</b>, or ITR-3 if you also have business income.";
    var where = cg.concat(["intra", "fo"]).filter(used).map(function (k) {
      var s = sec(k, yr);
      return "<b>" + BN[k][0] + ":</b> " + WHERE[k] + (s ? " (" + s + ")" : "") + ".";
    });
    if (lossesUsed || cf) where.push("<b>Losses:</b> set off within Schedule CG; what’s left goes to Schedule CFL to carry forward" +
      (v.bf_st || v.bf_lt || v.bf_sp ? ", and losses from earlier years are used in Schedule BFLA" : "") + ".");
    if (L.st20 || L.lt125 || L.lt112) where.push("<b>Gains at " + ST + " and " + (LT === LT2 ? LT : LT + " or " + LT2) + "</b> also show in Schedule SI, income taxed at special rates.");
    var itr = '<h3 class="cgi-h">Which return, and where each figure goes</h3><p class="cgi-p">Form: ' + form + ' See ' +
      '<a href="' + TB.base + 'which-itr-form/">which ITR form</a>.</p>' + '<ul class="bullets cgi-ul">' + where.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>" +
      '<p class="small">Schedule names are from the current return forms, for tax year 2025-26. ' +
      (yr === "2025-26" ? "" : "The forms for tax year 2026-27, filed in 2027 under the Income-tax Act, 2025, may rename them. ") + "</p>";

    var html = (iss.length ? '<h3 class="cgi-h">Check these</h3><ul class="bullets cgi-ul">' + iss.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>" : "") +
      setoff + quarters + itr + '<h3 class="cgi-h" id="cgi-rows-h">Every row</h3><div id="cgi-rows" class="cgi-rows"></div>';

    // The headline.
    var verdict = net < 0 && !after ? "A net capital loss of <em>" + T.money(-net) + "</em>" : "Tax on these sales: <em>" + T.money(Math.max(0, S.onGains)) + "</em>";
    var sub = (net < 0 && !after ? "No tax on these sales. " :
      "Net gains of " + T.money(net) + " in tax year " + yr + (lossesUsed ? ", after " + T.money(lossesUsed) + " of losses set off" : "") + ". ") +
      "Your total tax for the year: " + T.money(t.total) + " in the " + rg + ", against " + T.money(S.none.total) + " without these sales.";

    var rws = [
      L.st20 ? ["Short-term gains taxed at " + ST, L.st20] : null,
      L.lt125 ? ["Long-term gains on shares and equity funds<small>" + T.money(S.exempt) + " of it tax-free, the rest at " + LT + "</small>", L.lt125] : null,
      L.lt112 ? ["Other long-term gains, taxed at " + LT2, L.lt112] : null,
      L.stslab + L.st76 ? ["Gains taxed at your slab rate", L.stslab + L.st76] : null,
      S.spTax ? ["Intraday profit, taxed as business income", S.spTax] : null,
      cf ? ["Capital loss to carry forward", cf] : null,
      S.cf.sp + S.cf.spBf ? ["Intraday loss to carry forward", S.cf.sp + S.cf.spBf] : null,
      ["Tax on these sales, with cess", Math.max(0, S.onGains)],
      ["Your total tax for the year", t.total]
    ];

    var hint = "";
    if (cnt.nobuy) hint = "<b>Some sales are left out.</b> " + plural(cnt.nobuy, "sale") + " had no buy in the file, so this tax is too low. See “Check these”.";
    else if (A.need.some(function (n) { return !n.given; })) hint = "<b>Bought before 1 February 2018?</b> Enter the 31 January 2018 price under the file to cut the taxable gain.";
    else if (L.lt125 && L.lt125 <= EX) hint = "<b>No tax on your long-term gains on shares and equity funds:</b> the first " + EXL + " a year is tax-free.";
    else if (S.cf.st + S.cf.lt) hint = "<b>File your return by the due date</b> to carry forward " + T.money(S.cf.st + S.cf.lt) + " of capital losses for 8 years.";

    var work = [["Read your file", plural(P.data.length, "row") + " with data; " + plural(cnt.used, "sale") + " in tax year " + yr +
      (cnt.year + cnt.skip + cnt.nobuy + cnt.dates ? ", " + (cnt.year + cnt.skip + cnt.nobuy + cnt.dates) + " left out" : ""), ""]];
    ["st20", "lt125", "lt112", "stslab", "st76", "intra"].forEach(function (k) {
      if (used(k)) work.push([BN[k][0], "Gains " + money(b[k].g) + " less losses " + money(b[k].l) +
        (k === "lt125" && A.rows.some(function (r) { return r.gf && r.fmv != null; }) ? "; cost of shares bought before 1 February 2018 raised to their 31 January 2018 value" : ""), Math.round(b[k].n)]);
    });
    S.log.forEach(function (x) { work.push([(x[0] === "lt" ? "Long-term" : "Short-term") + " loss set off against " + nm(x[1]), "", -Math.round(x[2])]); });
    if (S.used.sp) work.push(["Intraday loss from earlier years set off", "", -S.used.sp]);
    t.lines.forEach(function (l) {
      var lab = l[0] === "Other income taxed at slab rates" ? "Other income and gains taxed at slab rates" : l[0];
      work.push([lab, "", l[1]]);
    });
    work.push(["Less tax without these sales", "Your income and deductions alone", -S.none.total], ["Tax on these sales", "", Math.max(0, S.onGains)]);

    var notes = [
      "Charges and brokerage come off each gain. STT doesn’t: the law doesn’t allow it.",
      "Bonus shares, splits, mergers, buybacks before April 2026 and rights issues change cost and dates. Check those rows against your broker’s statement.",
      "From 1 April 2026 money from a company buying back your shares is a capital gain, not a dividend. Promoters pay more.",
      t.resident ? "" : "As a non-resident, tax may already have been deducted on these sales, and a tax treaty can change the rate. See a chartered accountant.",
      "Rates and rules: " + (yr === "2025-26" ? "the Income-tax Act, 1961." : "the Income-tax Act, 2025, as amended by the Finance Act, 2026.")
    ].filter(Boolean);

    // A CSV for your chartered accountant: every row, then the totals, set-off and tax.
    var csv = [["Row in file", "Name", "ISIN", "Quantity", "Buy date", "Sell date", "Days held", "Type", "Why this type",
      "Taxed as", "Section", "Buy value", "31 Jan 2018 value", "Cost used", "Sale value", "Charges", "Gain or loss", "Note"]];
    A.rows.forEach(function (r) {
      var x = r.x;
      csv.push([x.line, x.nm, x.isin, r2(x.q), C.iso(x.bd) || x.bdT || "", C.iso(x.sd), r.held == null ? "" : r.held, C.TYPES[r.t] || r.t, r.why,
        r.ex ? LEFT[r.ex] : TAXED[r.bk], r.ex ? "" : sec(r.bk, yr), r2(x.bv), r2(r.fmv), r2(r.cost), r2(x.sv), r2(x.ch), r2(r.gain), flagText(r, yr)]);
    });
    csv.push([], ["Kind of gain", "Sales", "Gains", "Losses", "Net", "Taxed after set-off", "Rate", "Section", "Where in the return"]);
    ["st20", "lt125", "lt112", "stslab", "st76", "intra", "fo"].forEach(function (k) {
      if (used(k)) csv.push([BN[k][0], b[k].c, r2(b[k].g), r2(-b[k].l), r2(b[k].n), k === "intra" ? S.spTax : k === "fo" ? "" : L[k], BN[k][1], sec(k, yr), WHERE[k]]);
    });
    csv.push([]);
    S.log.forEach(function (x) { csv.push([(x[0] === "lt" ? "Long-term" : "Short-term") + " loss set off against " + nm(x[1]), r2(x[2])]); });
    if (cf) csv.push(["Capital loss to carry forward", cf]);
    if (S.cf.sp + S.cf.spBf) csv.push(["Intraday loss to carry forward", S.cf.sp + S.cf.spBf]);
    csv.push([], ["Tax computation, " + rg + ", tax year " + yr]);
    t.lines.forEach(function (l) { csv.push([l[0], l[1]]); });
    csv.push(["Tax without these sales", S.none.total], ["Tax on these sales", Math.max(0, S.onGains)], [],
      ["From TaxBachat's capital gains statement analyser. A guide, not advice: check it with a chartered accountant."]);

    return {
      verdict: verdict, sub: sub,
      table: { head: ["Kind of gain", "Gains", "Losses", "Net", "Tax rate"], rows: trows, foot: foot },
      rows: rws, hint: hint, html: html, work: work, notes: notes, csv: csv,
      share: "My capital gains for tax year " + yr + ": " + T.money(net) + " net, and " + T.money(Math.max(0, S.onGains)) + " of tax on them.",
      n: { tax: t.total, onGains: Math.max(0, S.onGains), none: S.none.total, net: Math.round(net),
        st20: S.net.st20, lt125: S.net.lt125, lt112: S.net.lt112, stslab: S.net.stslab, st76: S.net.st76, intra: S.net.intra, fo: S.net.fo,
        st20T: L.st20, lt125T: L.lt125, lt112T: L.lt112, slabT: L.stslab + L.st76, intraT: S.spTax, exempt: S.exempt,
        cfST: S.cf.st + S.cf.stBf, cfLT: S.cf.lt + S.cf.ltBf, cfSP: S.cf.sp + S.cf.spBf, sales: cnt.used, out: cnt.year + cnt.skip + cnt.nobuy + cnt.dates,
        fmvNeed: A.need.filter(function (n) { return !n.given; }).length, guess: cnt.guess, nobuy: cnt.nobuy },
      _cgi: X
    };
  }

  function flagText(r, yr) {
    var x = r.x, f = [];
    if (r.ex === "year") f.push("Sold outside tax year " + yr);
    if (r.flag === "fmv") f.push("Enter its 31 January 2018 price above");
    if (r.gf && r.fmv != null) f.push("Cost is the 31 January 2018 value");
    if (r.flag === "term") f.push("Your file says " + (x.term === "LT" ? "long" : "short") + "-term");
    if (r.flag === "nodate") f.push("No buy date: " + (x.term === "LT" || x.term === "ST" ? "term from your file" : "taken as short-term"));
    if (r.guess) f.push("Type guessed: check it");
    if (x.from) f.push("Matched to the buy in row " + x.from);
    return f.join(". ");
  }

  // ------------------------------------------------------------------ drawing what depends on the file
  function recall(sig) { try { return (JSON.parse(localStorage.getItem(MAPS) || "{}") || {})[sig] || null; } catch (e) { return null; } }
  function remember(sig, mode, map, det) {
    try {
      var all = JSON.parse(localStorage.getItem(MAPS) || "{}") || {}, raw = {}, same = mode === det.mode;
      C.SLOTS[mode].forEach(function (s) { raw[s[0]] = map[s[0]] === "*" ? "*" : map[s[0]] >= 0 ? String(map[s[0]]) : ""; if (String(det[mode][s[0]]) !== String(map[s[0]])) same = false; });
      if (same) delete all[sig]; else all[sig] = { mode: mode, map: raw, at: Date.now() };
      var keys = Object.keys(all).sort(function (a, b) { return (all[b].at || 0) - (all[a].at || 0); });
      keys.slice(30).forEach(function (k) { delete all[k]; });
      localStorage.setItem(MAPS, JSON.stringify(all));
    } catch (e) {}
  }
  function selects(P, mode, raw) {
    var opts = function (slot) {
      var o = '<option value="">Not in the file</option>';
      if (slot === "charges" && P.det[mode]._ch.length) o += '<option value="*">All ' + P.det[mode]._ch.length + " charge columns</option>";
      P.head.forEach(function (h, i) { o += '<option value="' + i + '">' + col(i) + ": " + esc(String(h || "(no name)").slice(0, 40)) + "</option>"; });
      return o;
    };
    var html = '<div class="fld"><label for="cgi_mode">Kind of file<small>A tax P&L or capital gains statement has one row per sale; a tradebook one row per buy or sell</small></label>' +
      '<select id="cgi_mode" data-nosave data-noshare><option value="m">One row per sale</option><option value="t">One row per buy or sell</option></select></div>';
    C.SLOTS[mode].forEach(function (s) {
      html += '<div class="fld"><label for="cgi_m_' + s[0] + '">' + s[1] + (s[2] ? "<small>Needed</small>" : "") + "</label>" +
        '<select id="cgi_m_' + s[0] + '" data-nosave data-noshare>' + opts(s[0]) + "</select></div>";
    });
    var box = $("cgi-map");
    box.innerHTML = '<details class="opt2 cgi-cols"><summary>Columns in your file <small>Change any we got wrong</small></summary>' + html + "</details>";
    $("cgi_mode").value = mode;
    C.SLOTS[mode].forEach(function (s) {
      var el = $("cgi_m_" + s[0]), x = raw[s[0]];
      el.value = x == null || x === -1 ? "" : String(x);
      if (el.value !== String(x == null || x === -1 ? "" : x)) el.value = "";
    });
  }
  function mapUI(X, ctx) {
    var box = $("cgi-map");
    if (!X || !X.P) { box.hidden = true; box.innerHTML = ""; ui.sig = ui.built = ""; $("cgi_sig").value = ""; return false; }
    var want = X.sig + "#" + X.mode;
    if (ui.built !== want) {
      var fresh = ui.sig !== X.sig, mem = fresh ? recall(X.sig) : null, mode = X.mode, raw = X.map;
      if (mem && C.SLOTS[mem.mode]) { mode = mem.mode; raw = mem.map; }
      ui.sig = X.sig;
      selects(X.P, mode, raw);
      ui.built = X.sig + "#" + mode;
      $("cgi_sig").value = ui.built;
      box.hidden = false;
      box.querySelector("details").open = !!(X.need && X.need.length) || !!mem;
      if (mem) { ctx.update(); return true; }
      return false;
    }
    if (X.need && X.need.length) box.querySelector("details").open = true;
    if (X.mine) remember(X.sig, X.mode, X.map, X.P.det);
    return false;
  }
  function gfUI(X) {
    var box = $("cgi-gf"), need = X && X.A ? X.A.need : [], key = need.map(function (n) { return n.id; }).join(",");
    if (key === ui.gf) return;
    var keep = {};
    box.querySelectorAll("input").forEach(function (el) { keep[el.id] = el.value; });
    ui.gf = key;
    box.hidden = !need.length;
    box.innerHTML = need.length ? '<fieldset class="fs"><legend>Bought before 1 February 2018</legend><p>For listed shares and equity funds bought before then, ' +
      "the cost is the higher of what you paid and the 31 January 2018 price, but no more than the sale price. Enter the highest price on " +
      "the exchange that day, or the fund’s NAV; your broker or fund house can give it.</p>" + need.map(function (n) {
        var id = "cgi_fmv_" + n.id;
        return '<div class="fld"><label for="' + id + '">' + esc(n.nm) + "<small>" + (n.isin ? esc(n.isin) + ", " : "") + qty(n.q) + " sold: price on 31 January 2018, each</small></label>" +
          '<input type="text" id="' + id + '" inputmode="decimal" data-dec data-nosave data-noshare autocomplete="off" placeholder="0.00" value="' + esc(keep[id] || "") + '"></div>';
      }).join("") + "</fieldset>" : "";
  }
  function status(X, r) {
    var el = $("cgi-st");
    if (!X) {
      if (ui.msg) { el.hidden = false; el.classList.add("bad"); el.textContent = ui.msg; return; }
      el.hidden = true; el.textContent = ""; return;
    }
    el.hidden = false;
    el.classList.toggle("bad", !!(X.err || (X.need && X.need.length)) || !!(r.empty && X.P));
    if (X.err) { el.textContent = X.err; return; }
    var P = X.P, s = (ui.file ? "Read “" + ui.file + "”: " : "Read: ") + (X.mode === "t" ? "one row per buy or sell" : "one row per sale") + ", " + plural(P.data.length, "row") + " with data";
    var sk = P.skipped.summary + P.skipped.header + P.skipped.notes;
    if (sk) s += ", " + plural(sk, "total or title row") + " skipped";
    if (X.B && X.mode === "t") s += "; " + plural(X.B.rows.length, "sale") + " after matching buys";
    el.textContent = s + ".";
  }
  function typeSel(r) {
    var x = r.x, cur = ovrOf(x.id), base = r.src === "row" ? autoName(r) : C.TYPES[r.t];
    var o = '<option value="">' + (r.src === "def" ? "As set: " : "Auto: ") + esc(base) + "</option>";
    ["eq", "debt", "othL", "othU", "slab", "intra", "fo", "skip"].forEach(function (k) {
      o += '<option value="' + k + '"' + (cur === k ? " selected" : "") + ">" + C.TYPES[k] + "</option>";
    });
    return '<select class="cgi-ty" data-id="' + esc(x.id) + '" data-k="' + esc(x.k) + '" aria-label="Type of row ' + x.line + '">' + o + "</select>";
  }
  function autoName(r) { var a = r.x._a; return a ? C.TYPES[a.t] : C.TYPES.eq; }
  function ovrOf(id) { return parseO($("cgi_ovr").value)[id] || ""; }
  var FILTERS = [["all", "All rows"], ["look", "Need a look"], ["st20", "Short-term, " + ST], ["lt", "Long-term, " + (LT === LT2 ? LT : LT + " / " + LT2)],
    ["slab", "Slab rate"], ["intra", "Intraday"], ["out", "Left out"]];
  function pick(r, f) {
    if (f === "all") return true;
    if (f === "look") return !!(r.flag || r.guess || (r.ex && r.ex !== "skip"));
    if (f === "out") return !!r.ex || r.bk === "fo";
    if (r.ex) return false;
    if (f === "lt") return r.bk === "lt125" || r.bk === "lt112";
    if (f === "slab") return r.bk === "stslab" || r.bk === "st76";
    return r.bk === f;
  }
  function rowsUI(X) {
    var box = $("cgi-rows");
    if (!box || !X || !X.A) return;
    var all = X.A.rows, yr = X.A.year, list = all.filter(function (r) { return pick(r, ui.filter); });
    var pages = Math.max(1, Math.ceil(list.length / PAGE));
    if (ui.page >= pages) ui.page = pages - 1;
    var from = ui.page * PAGE, part = list.slice(from, from + PAGE);
    var head = '<div class="cgi-bar"><label for="cgi-filter">Show</label><select id="cgi-filter">' + FILTERS.map(function (f) {
      return '<option value="' + f[0] + '"' + (ui.filter === f[0] ? " selected" : "") + ">" + f[1] + "</option>";
    }).join("") + "</select><span>" + (list.length ? "Rows " + (from + 1).toLocaleString("en-IN") + " to " + (from + part.length).toLocaleString("en-IN") + " of " +
      list.length.toLocaleString("en-IN") : "No rows") + "</span></div>";
    var body = part.map(function (r) {
      var x = r.x, f = flagText(r, yr), taxed = r.ex ? LEFT[r.ex] : TAXED[r.bk];
      return "<tr" + (r.ex || r.bk === "fo" ? ' class="mu"' : "") + "><td>" + x.line + '</td><td class="l cgi-nm">' + esc(x.nm || x.k) + (x.isin ? "<small>" + esc(x.isin) + "</small>" : "") +
        "</td><td>" + (x.bd != null ? C.nice(x.bd) : esc(x.bdT || "–")) + (r.held != null ? "<small>" + plural(r.held, "day") + "</small>" : "") + "</td><td>" + C.nice(x.sd) + "</td><td>" + qty(x.q) +
        "</td><td>" + money(x.sv) + "</td><td>" + (r.cost != null ? money(r.cost + x.ch) : "–") + "</td><td>" + (r.gain != null ? money(r.gain) : "–") +
        "</td><td>" + typeSel(r) + '</td><td class="l">' + taxed + (f ? '<small class="' + (r.flag || r.guess ? "cgi-fl" : "") + '">' + esc(f) + "</small>" : "") + "</td></tr>";
    }).join("");
    var table = '<div class="tscroll cgi-scroll"><table class="tt cgi-tt"><thead><tr><th>Row</th><th class="l">Name</th><th>Bought</th><th>Sold</th><th>Qty</th>' +
      '<th>Sale value</th><th>Cost and charges</th><th>Gain</th><th class="l">Type</th><th class="l">Taxed as</th></tr></thead><tbody>' + body + "</tbody></table></div>";
    var pager = pages > 1 ? '<p class="cgi-pg"><button type="button" class="btn ghost small" data-pg="-1"' + (ui.page ? "" : " disabled") + '>Previous</button><span>Page ' +
      (ui.page + 1) + " of " + pages + '</span><button type="button" class="btn ghost small" data-pg="1"' + (ui.page < pages - 1 ? "" : " disabled") + ">Next</button></p>" : "";
    box.innerHTML = head + (part.length ? table : "") + pager;
  }

  function render(r, v, ctx) {
    var X = r._cgi || null;
    ui.X = X;
    status(X, r);
    if (mapUI(X, ctx)) return;
    gfUI(X);
    rowsUI(X);
  }

  function loadText(text, name, ctx) {
    var ta = $("cgi_csv");
    ui.file = name || ""; ui.msg = "";
    ui.filter = "all"; ui.page = 0;
    $("cgi_ovr").value = "";
    ta.value = text;
    ctx.update();
  }
  function readFile(f, ctx) {
    var st = $("cgi-st");
    if (!f) return;
    ui.msg = "";
    if (f.size > 25e6) { ui.msg = "That file is over 25 MB. Export a smaller date range, such as one tax year."; st.hidden = false; st.classList.add("bad"); st.textContent = ui.msg; ctx.update(); return; }
    if (f.size === 0) { ui.msg = "That file is empty. Check you picked the right one."; st.hidden = false; st.classList.add("bad"); st.textContent = ui.msg; ctx.update(); return; }
    var rd = new FileReader();
    rd.onload = function () {
      var text = String(rd.result || "");
      if (/�/.test(text.slice(0, 20000)) && !rd.again) {
        // Not UTF-8: read it again as Windows text, which older Excel versions save.
        rd.again = true;
        rd.readAsText(f, "windows-1252");
        return;
      }
      loadText(text, f.name, ctx);
    };
    rd.onerror = function () { ui.msg = "We couldn’t open that file. Try saving it again as CSV."; st.hidden = false; st.classList.add("bad"); st.textContent = ui.msg; };
    rd.readAsText(f);
  }

  TB.tool({
    calc: calc,
    render: render,
    init: function (ctx) {
      ui.ctx = ctx;
      var form = ctx.form, inp = form.querySelector("[data-cgi-file]");
      if (inp) inp.addEventListener("change", function () { readFile(inp.files && inp.files[0], ctx); inp.value = ""; });
      var smp = $("cgi-sample");
      if (smp) smp.addEventListener("click", function (e) { e.preventDefault(); loadText(C.sample(), "sample data", ctx); });
      var drop = $("cgi-drop");
      if (drop) {
        ["dragenter", "dragover"].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add("on"); }); });
        ["dragleave", "drop"].forEach(function (ev) { drop.addEventListener(ev, function () { drop.classList.remove("on"); }); });
        drop.addEventListener("drop", function (e) { e.preventDefault(); var f = e.dataTransfer && e.dataTransfer.files[0]; if (f) readFile(f, ctx); });
      }
      $("cgi_csv").addEventListener("input", function () { ui.file = ""; });
      var out = $("tout");
      out.addEventListener("change", function (e) {
        var el = e.target;
        if (el.id === "cgi-filter") { ui.filter = el.value; ui.page = 0; rowsUI(ui.X); var f = $("cgi-filter"); if (f) f.focus(); return; }
        if (!el.classList.contains("cgi-ty") || !ui.X) return;
        var id = el.getAttribute("data-id"), k = el.getAttribute("data-k"), val = el.value, o = parseO($("cgi_ovr").value);
        // A kind of asset applies to every sale of the holding; intraday and leaving out apply to this row only.
        if (val === "intra" || val === "skip") o[id] = val;
        else ui.X.A.rows.forEach(function (r) { if (r.x.k === k || r.x.id === id) { if (val) o[r.x.id] = val; else delete o[r.x.id]; } });
        $("cgi_ovr").value = JSON.stringify(o);
        ctx.update();
        var again = D.querySelector('.cgi-ty[data-id="' + id.replace(/"/g, "") + '"]');
        if (again) again.focus();
      });
      out.addEventListener("click", function (e) {
        var b = e.target.closest("[data-pg]");
        if (!b) return;
        e.preventDefault();
        ui.page += +b.getAttribute("data-pg");
        rowsUI(ui.X);
        var h = $("cgi-rows-h");
        if (h && h.scrollIntoView) h.scrollIntoView({ block: "start" });
      });
    },
    reset: function () {
      ui.sig = ui.built = ""; ui.gf = null; ui.file = ""; ui.filter = "all"; ui.page = 0; ui.X = null;
      $("cgi-map").innerHTML = ""; $("cgi-map").hidden = true;
      $("cgi-gf").innerHTML = ""; $("cgi-gf").hidden = true;
      $("cgi_sig").value = ""; $("cgi_ovr").value = "";
    }
  });
})();
