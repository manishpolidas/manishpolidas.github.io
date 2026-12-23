/* Moving back to India: a year-by-year tax planner. Runs N.classify (nri-core.js) once for each tax year, the ten
   before you return, the year you return and the years after, and reads off what each status means for what you hold.
   Only the site's own rules and checked pages are used (N.TAXED, rnor-status-on-return, nre-and-fcnr-interest). */
(function () {
  var N = TB.nri;
  var SLUG = "returning-nri-planner";
  var ORD = { nr: 0, rnor: 1, ror: 2 };
  // N.TAXED rows: 1 NRO interest, 2 NRE and FCNR(B) interest, 5 foreign income and gains
  var ROWCOL = { ror: 1, rnor: 2, nr: 3 };

  function why(c, days, prev4) {
    if (c.status === "nr") return "Not resident: " + N.d(days) + " this year, and " + prev4 + " in the four years before";
    if (c.status === "ror") return "Resident in at least 2 of the last 10 years and " + c.ror.prev7 + " days in the last 7";
    if (c.why.indexOf("deemed") >= 0) return "Deemed resident (citizen, Indian income over ₹15 lakh, taxed nowhere else)";
    if (c.why.indexOf("band") >= 0) return "120 to 181 days with Indian income over ₹15 lakh";
    var a = c.why.indexOf("nine") >= 0, b = c.why.indexOf("729") >= 0;
    if (a && b) return "Non-resident in " + (10 - c.ror.resYears) + " of the last 10 years, and only " + c.ror.prev7 + " days in the last 7";
    if (a) return "Non-resident in " + (10 - c.ror.resYears) + " of the last 10 years";
    return "Only " + c.ror.prev7 + " days in the last 7 years (729 or fewer)";
  }

  /* o: ret (day number), kind, inc, taxElse, hist [days in the tax years RY-1 ... RY-10], days [return year, +1, +2]
     (later years use the last), hold {nre, fcnr, nro, fbank, fshares, fprop, fpen, fsal}.
     Years before the ten you give are taken as full years in India. */
  N.returnPlan = function (o) {
    var RY = N.ty(o.ret), y, k, h = {}, res = {}, i;
    var kind = o.kind === "pio" ? "pio" : "citizen", inc = o.inc || 0, taxElse = o.taxElse !== false;
    for (k = 1; k <= 10; k++) h[RY - k] = N.whole(o.hist[k - 1]);
    function dayOf(q) { return h[q] == null ? 365 : h[q]; }
    function sum(y0, n) { var s = 0; for (var q = 1; q <= n; q++) s += dayOf(y0 - q); return s; }
    function nr10(y0) { var c = 0; for (var q = 1; q <= 10; q++) if (res[y0 - q] === false) c++; return c; }
    for (y = RY - 10; y < RY; y++) {
      var c0 = N.classify({ kind: kind, sit: "visit", days: h[y], prev4: sum(y, 4), prev7: sum(y, 7), nr10: nr10(y), inc: inc, taxElse: taxElse });
      res[y] = c0.resident;
    }
    var years = [], firstRor = null, last = o.days[o.days.length - 1];
    for (i = 0; i < 12; i++) {
      y = RY + i;
      var d = i < o.days.length ? o.days[i] : Math.min(last, N.tyLen(y));
      var p4 = sum(y, 4), c = N.classify({ kind: kind, sit: "home", days: d, prev4: p4, prev7: sum(y, 7), nr10: nr10(y), inc: inc, taxElse: taxElse });
      h[y] = d; res[y] = c.resident;
      years.push({ y: y, days: d, status: c.status, c: c, prev4: p4, why: why(c, d, p4) });
      if (c.status === "ror" && firstRor == null) { firstRor = y; if (i >= 2) break; }
    }
    return { RY: RY, years: years, firstRor: firstRor };
  };

  function yes(row, st) { return N.TAXED[row][ROWCOL[st]] === "Yes"; } // taxed in India, per the table in nri-core.js
  var FA = { nr: "Schedule FA: not for a non-resident", rnor: "Schedule FA: the site’s guide says ordinarily resident only, so not as RNOR", ror: "Schedule FA: list it" };

  // What changes each year for what you hold. Returns [{name, taxable[3], cells[3], fa[3]}] for the first three years.
  N.returnItems = function (hold, years) {
    var out = [];
    function add(name, f, foreign) {
      var o = { name: name, tax: [], cells: [], fa: [] };
      years.forEach(function (yr) {
        var s = yr.status, r = f(s);
        var fa = foreign && s === "ror";
        o.tax.push(r[0]); o.fa.push(fa);
        o.cells.push(r[1] + (foreign ? '<span class="nri-fa">' + FA[s] + "</span>" : ""));
      });
      out.push(o);
    }
    if (hold.nre) add("NRE account", function (s) {
      if (s === "nr") return [false, "Interest not taxed in India while you are a person resident outside India under FEMA; from the day you return for good it is taxable"];
      return [true, "Interest taxable: once you are back for good you are no longer resident outside India under FEMA, and the bank turns it into a resident account"];
    });
    if (hold.fcnr) add("FCNR deposit", function (s) {
      if (yes(2, s)) return [true, "Interest taxable"];
      return [false, "Interest not taxed in India; the deposit can run to maturity" + (s === "rnor" ? " while you are RNOR" : "")];
    });
    if (hold.nro) add("NRO account", function (s) { return [yes(1, s), "Interest taxed in India, as for any status; ask your bank what happens to the account when you return"]; });
    if (hold.fbank) add("Foreign bank accounts", function (s) { return [yes(5, s), yes(5, s) ? "Interest taxable in India" : "Interest not taxed in India (the country abroad may tax it)"]; }, true);
    if (hold.fshares) add("Foreign shares or funds", function (s) { return [yes(5, s), yes(5, s) ? "Dividends and gains taxable in India" : "Dividends and gains not taxed in India (the country abroad may tax them)"]; }, true);
    if (hold.fprop) add("Foreign property", function (s) { return [yes(5, s), yes(5, s) ? "Rent and gains taxable in India" : "Rent and gains not taxed in India (the country abroad may tax them)"]; }, true);
    if (hold.fpen) add("Foreign pension or retirement account", function (s) {
      return [yes(5, s), (yes(5, s) ? "Foreign pension taxable in India" : "Foreign pension not taxed in India") + ". How a particular retirement account is treated is not covered here"];
    }, true);
    if (hold.fsal) add("Foreign salary continuing", function (s) {
      return [yes(5, s), (yes(5, s) ? "Salary for work abroad taxable in India" : "Salary for work done abroad not taxed in India") + "; salary for work done in India is taxed in every status"];
    });
    return out;
  };

  function calc(v) {
    var ret = N.dn(v.ret);
    if (ret == null) return { empty: true, emptySub: "Enter the date you return, or returned, to live in India." };
    var RY = N.ty(ret), k, hist = [];
    for (k = 1; k <= 10; k++) {
      var d = v.allabroad ? 0 : N.whole(v["d" + k]);
      if (d > N.tyLen(RY - k)) return { empty: true, emptySub: "Days in India for " + N.tyName(RY - k) + " can’t be more than " + N.tyLen(RY - k) + "." };
      hist.push(d);
    }
    var bl = function (id) { return v._given ? !v._given[id] : v[id] == null || v[id] === ""; };
    var dflt = [N.tyEnd(RY) - ret + 1, N.tyLen(RY + 1), N.tyLen(RY + 2)], days = [];
    for (k = 0; k < 3; k++) {
      var e = bl("e" + k) ? dflt[k] : N.whole(v["e" + k]);
      if (e > (k === 0 ? dflt[0] : N.tyLen(RY + k))) return { empty: true, emptySub: "Days in India for " + N.tyName(RY + k) + " can’t be more than " + (k === 0 ? dflt[0] + " (from your return date to 31 March)" : N.tyLen(RY + k)) + "." };
      days.push(e);
    }
    var kind = v.kind === "pio" ? "pio" : "citizen";
    var hold = { nre: !!v.nre, fcnr: !!v.fcnr, nro: !!v.nro, fbank: !!v.fbank, fshares: !!v.fshares, fprop: !!v.fprop, fpen: !!v.fpen, fsal: !!v.fsal };
    var P = N.returnPlan({ ret: ret, kind: kind, inc: N.num(v.inc), taxElse: !v.notax, hist: hist, days: days, hold: hold });
    var yrs = P.years.slice(0, 3), cnt = { nr: 0, rnor: 0, ror: 0 };
    yrs.forEach(function (x) { cnt[x.status]++; });
    var rows = yrs.map(function (x) {
      return { cls: x.status === "rnor" ? "hi" : "", cells: [N.tyName(x.y), x.days + "", N.SHORT[x.status], x.why] };
    });
    var csv = [["Tax year", "Days in India", "Status", "Why"]].concat(rows.map(function (r) { return r.cells; }));
    var items = N.returnItems(hold, yrs), anyItem = items.length > 0;
    var link = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
    var html = "";
    if (anyItem) {
      html += "<h3 class=\"nri-sub\">What changes each year for what you hold</h3>" + TB.T.table({
        head: ["What you hold"].concat(yrs.map(function (x) { return N.tyName(x.y) + " (" + N.SHORT[x.status] + ")"; })),
        rows: items.map(function (it) { return [it.name].concat(it.cells); })
      });
    }
    // dated checklist
    var cl = [];
    cl.push(["Before you move", "Gather passport stamps or travel records for each of the last ten years, so your day counts can be shown. " + link("india-days-tracker", "India days tracker")]);
    cl.push([N.words(ret), "Tell your banks you now live in India. " + (hold.nre ? "NRE accounts must become resident accounts and their interest is taxable from then. " : "") + (hold.fcnr ? "Existing FCNR deposits can run to maturity; ask the bank. " : "") + link("nre-nro-calculator", "NRE, NRO and FCNR comparison")]);
    if (hold.fshares || hold.fprop || hold.fbank) {
      var rn = yrs.filter(function (x) { return x.status !== "ror"; });
      cl.push([rn.length ? "Before " + N.words(N.tyEnd(rn[rn.length - 1].y)) : "Before you sell", "Foreign interest, dividends, rent and gains are outside Indian tax only in the years you are not ordinarily resident, so recheck your status before you sell anything abroad. " + link("residential-status-calculator", "Residential status calculator") + ", " + link("foreign-shares-tax-calculator", "foreign shares tax calculator")]);
    }
    cl.push(["By " + N.words(N.tyEnd(RY)), "Count your days in India for the year, and keep tickets and passport stamps. Status is worked out afresh on your actual days. " + link("rnor-calculator", "RNOR calculator")]);
    cl.push(["After each tax year ends", "File ITR-2 or ITR-3 and pick RNOR status in each year it applies. Your Indian income is taxed as usual."]);
    if (P.firstRor != null) {
      cl.push(["From " + N.words(N.tyStart(P.firstRor)), "On these days you become ordinarily resident, so foreign income is taxed in India from this year and foreign accounts and assets are listed in Schedule FA. " + link("schedule-fa-helper", "Schedule FA helper")]);
    }
    cl.push(["If you send money abroad later", "Check the limits and papers first. " + link("repatriation-calculator", "Repatriation calculator")]);
    html += "<h3 class=\"nri-sub\">Checklist</h3><ol class=\"nri-cl\">" + cl.map(function (c) { return "<li><b>" + c[0] + ":</b> " + c[1] + "</li>"; }).join("") + "</ol>";
    var verdict = P.firstRor == null ? "You stay <em>RNOR or non-resident</em> through the years projected" :
      "<em>" + N.SHORT[yrs[0].status] + " in " + N.tyName(RY) + "</em>, ordinarily resident from <em>" + N.tyName(P.firstRor) + "</em>";
    var rnorBefore = P.years.filter(function (x) { return x.status === "rnor" && (P.firstRor == null || x.y < P.firstRor); }).length;
    var work = [["Tax year of your return", N.words(ret), N.tyName(RY)],
      ["Days in " + N.tyName(RY), N.words(ret) + " to " + N.words(N.tyEnd(RY)) + (bl("e0") ? ", both days counted" : ", as you entered"), N.d(days[0])]];
    yrs.forEach(function (x) { work.push([N.tyName(x.y), N.d(x.days) + " in India; " + x.prev4 + " in the four years before", N.SHORT[x.status]]); });
    if (P.firstRor != null) work.push(["First ordinarily resident year", "Resident in 2 or more of the last 10 years and 730 days or more in the last 7", N.tyName(P.firstRor)]);
    return {
      verdict: verdict,
      sub: "RNOR for " + N.plural(rnorBefore, "year") + " before that. A plan from the days you entered, not a ruling on your status.",
      table: { head: ["Tax year", "Days in India", "Status", "Why"], rows: rows },
      html: html, work: work,
      notes: ["This is a planner. Your status depends on the days you actually spend in India each year, and it is worked out afresh every year.",
        "Years before the ten you entered are taken as full years in India. Years after " + N.tyName(RY + 2) + " are taken to have the days you gave for " + N.tyName(RY + 2) + ".",
        "India’s rules only. The country you lived in may tax the same income. Treat this as information, not advice, and see a chartered accountant before a big sale or transfer."],
      n: { retYear: RY, nr: cnt.nr, rnor: cnt.rnor, ror: cnt.ror, firstRor: P.firstRor || 0, s0: ORD[yrs[0].status], s1: ORD[yrs[1].status], s2: ORD[yrs[2].status],
        items: items.length, taxable: items.reduce(function (a, it) { return a + it.tax.filter(Boolean).length; }, 0),
        fa: items.reduce(function (a, it) { return a + it.fa.filter(Boolean).length; }, 0), check: cl.length },
      csv: csv
    };
  }
  N.add(SLUG, {
    calc: calc,
    render: function (r, v) {
      var ret = N.dn(v.ret), RY = ret == null ? null : N.ty(ret);
      for (var k = 1; k <= 10; k++) {
        var l = document.querySelector("label[for=d" + k + "]");
        if (l && l.firstChild && l.firstChild.nodeType === 3) l.firstChild.nodeValue = "Days in India, " + (RY == null ? k + " year" + (k > 1 ? "s" : "") + " before your return year" : N.tyName(RY - k));
      }
    }
  });
})();
