/* CAGR and XIRR calculator. CAGR: (end ÷ start) to the power 1/years, less 1; with dates, years = days ÷ 365.
   XIRR: the yearly rate r at which the dated cash flows add up to nothing, Σ amount ÷ (1 + r)^(days from the first
   date ÷ 365) = 0 (Actual/365, as spreadsheets do), found by Newton's method, with a scan and bisection when Newton
   fails. The optional tax view treats the holding as listed shares or an equity-oriented fund: each purchase is a lot
   held to the sale date, short or long term by TB.eq.fund (eq-common.js), and the tax comes from TB.eq.delta / TB.tax,
   with the long-term exemption from TB.tax.L. An estimate: no grandfathering, loads, STT or other sales that year. */
(function () {
  var T = TB.T, Q = TB.eq, M = T.money;
  var MAX_ROWS = 500, CAP = 100;   // CAP: a yearly rate above 100 (10,000%) is shown as "more than 10,000%"
  var TYPE = { eqf: "equity-oriented fund", shr: "listed shares" };
  var GRID = [-0.999999, -0.9999, -0.999, -0.99, -0.95, -0.9, -0.8, -0.7, -0.6, -0.5, -0.4, -0.3, -0.2, -0.1, -0.05, 0,
    0.05, 0.1, 0.15, 0.2, 0.3, 0.5, 0.75, 1, 1.5, 2, 3, 5, 7.5, 10, 20, 50, 100];

  function stop(msg) { return { empty: true, emptySub: msg }; }
  function pct(r) {
    if (r > CAP) return "more than 10,000%";
    return fix2(r);
  }
  function fix2(x) { return (x * 100).toFixed(2).replace(/^-/, "−") + "%"; }
  function apct(x) { return fix2(x); }   // an absolute return: never capped
  function yrsWords(n) {
    if (n < 1) { var dd = Math.max(1, Math.round(n * 365)); return dd + (dd === 1 ? " day" : " days"); }
    var r = Math.round(n * 100) / 100;
    return (r === Math.round(r) ? String(r) : r.toFixed(2)) + (r === 1 ? " year" : " years");
  }

  // ---- reading the pasted list: "date, amount" per line
  var DATE = /^\s*(\d{4}[-\/.]\d{1,2}[-\/.]\d{1,2}|\d{1,2}[-\/.]\d{1,2}[-\/.]\d{4}|\d{1,2}[ -][A-Za-z]{3,9}[ ,-]+\d{4})\s*[,;\t ]\s*(.+?)\s*$/;
  var DATE_END = /^\s*(.+?)\s*[,;\t ]\s*(\d{4}[-\/.]\d{1,2}[-\/.]\d{1,2}|\d{1,2}[-\/.]\d{1,2}[-\/.]\d{4})\s*$/;
  function readFlows(text) {
    var lines = String(text || "").split(/\r?\n/), out = [], bad = [], seen = 0, header = false;
    for (var i = 0; i < lines.length; i++) {
      var s = lines[i].replace(/\u00a0/g, " ").trim();
      if (!s) continue;
      seen++;
      var m = DATE.exec(s), d = "", a = "";
      if (m) { d = Q.parseDate(m[1]); a = m[2]; }
      if (!d && (m = DATE_END.exec(s))) { d = Q.parseDate(m[2]); a = m[1]; }
      if (!d && seen === 1 && /^[A-Za-z"']/.test(s)) { header = true; continue; }   // a heading row such as "Date, Amount"
      var info = {}, x = d ? TB.tax.parse(a.replace(/^["']|["']$/g, ""), { dec: true, neg: true, info: info }) : 0;
      if (!d || info.bad) { bad.push(i + 1); continue; }
      out.push({ d: d, day: Q.day(d), a: x, line: i + 1, capped: !!info.capped });
    }
    return { flows: out, bad: bad, header: header };
  }

  // ---- the sums
  function npv(r, fl) {
    var lg = Math.log1p(r), s = 0;
    for (var i = 0; i < fl.length; i++) s += fl[i].a * Math.exp(-fl[i].t * lg);
    return s;
  }
  function dnpv(r, fl) {
    var lg = Math.log1p(r), s = 0;
    for (var i = 0; i < fl.length; i++) s -= fl[i].t * fl[i].a * Math.exp(-(fl[i].t + 1) * lg);
    return s;
  }
  function newton(fl, scale) {
    var r = 0.1;
    for (var k = 0; k < 100; k++) {
      var f = npv(r, fl), d = dnpv(r, fl);
      if (!isFinite(f) || !isFinite(d) || d === 0) return null;
      var nr = r - f / d;
      if (!isFinite(nr) || nr <= -1) return null;
      if (Math.abs(nr - r) <= 1e-12 * (1 + Math.abs(r))) {
        var fn = npv(nr, fl);
        return isFinite(fn) && Math.abs(fn) <= 1e-7 * scale ? nr : null;
      }
      r = nr;
    }
    return null;
  }
  function bisect(fl, lo, hi, flo) {
    for (var k = 0; k < 200; k++) {
      var m = (lo + hi) / 2, fm = npv(m, fl);
      if (fm === 0) return m;
      if ((fm > 0) === (flo > 0)) { lo = m; flo = fm; } else hi = m;
      if (hi - lo <= 1e-15 * (1 + Math.abs(lo))) break;
    }
    return (lo + hi) / 2;
  }
  // Every rate on the grid's brackets that makes the flows add up to nothing.
  function scan(fl) {
    var roots = [], prev = null;
    GRID.forEach(function (r) {
      var f = npv(r, fl);
      if (!isFinite(f)) { prev = null; return; }
      if (f === 0) roots.push(r);
      else if (prev && prev.f !== 0 && (prev.f > 0) !== (f > 0)) roots.push(bisect(fl, prev.r, r, prev.f));
      prev = { r: r, f: f };
    });
    return roots;
  }
  // flows: [{day, a}] sorted by day, same days merged. Returns {r, how, roots} or {r: null, high: bool}
  function solve(flows) {
    var d0 = flows[0].day, fl = flows.map(function (f) { return { t: (f.day - d0) / 365, a: f.a }; });
    var scale = fl.reduce(function (s, f) { return s + Math.abs(f.a); }, 0);
    var roots = scan(fl), rn = newton(fl, scale), r = rn, how = "Newton";
    if (r == null && roots.length) {
      how = "bisection";
      r = roots.slice().sort(function (x, y) { return Math.abs(x - 0.1) - Math.abs(y - 0.1); })[0];
    }
    var distinct = [];
    roots.concat(rn == null ? [] : [rn]).forEach(function (x) {
      if (!distinct.some(function (y) { return Math.abs(x - y) <= 1e-6 * (1 + Math.abs(y)); })) distinct.push(x);
    });
    if (r != null) return { r: r, how: how, roots: distinct };
    // No rate up to 10,000% a year: with money put in first and more back later, the rate is higher still.
    var fCap = npv(CAP, fl), net = fl.reduce(function (s, f) { return s + f.a; }, 0);
    return { r: null, high: isFinite(fCap) && net > 0 && fCap > 0 && fl[0].a < 0, roots: [] };
  }
  function merge(list) {
    var by = {};
    list.forEach(function (f) { by[f.day] = (by[f.day] || 0) + f.a; });
    return Object.keys(by).map(Number).sort(function (x, y) { return x - y; })
      .map(function (k) { return { day: k, d: Q.iso(k), a: by[k] }; });
  }
  function signChanges(m) {
    var n = 0, last = 0;
    m.forEach(function (f) { var s = f.a > 0 ? 1 : f.a < 0 ? -1 : 0; if (s && last && s !== last) n++; if (s) last = s; });
    return n;
  }

  // ---- the tax view: lots held to the sale date, taxed as listed shares or an equity-oriented fund
  function taxView(v, lots, sale) {
    var g = { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 }, st = 0, lt = 0, old = false;
    lots.forEach(function (l) {
      var fd = Q.fund("eq", l.d, sale);
      g[fd.bucket] += l.gain;
      if (fd.long) lt += l.gain; else st += l.gain;
      if (Q.before(l.d, Q.GF)) old = true;
    });
    var year = Q.yearOf(sale), none = { g: { st111a: 0, stSlab: 0, lt112a: 0, lt112: 0 }, bf: { stl: 0, ltl: 0 } };
    var d = Q.delta(v, none, { g: g, bf: { stl: 0, ltl: 0 } }, year);
    return { tax: Math.max(0, d.extra), st: st, lt: lt, d: d, year: year, old: old, free: Math.min(Math.max(0, d.n1.b.lt112a), Q.EXEMPT) };
  }
  function taxNotes(v, tv, sale, hint, notes) {
    var what = TYPE[v.ty];
    hint.push("<b>Tax, if you sold on " + Q.words(sale) + ":</b> about " + M(tv.tax) + " as " + what + ". Held more than 12 months: long-term, " +
      Q.pc(Q.SP.ltcg112a) + " above " + Q.exL() + " a year (section 198 of the Income-tax Act, 2025; 112A before). Held 12 months or less: " +
      Q.pc(Q.SP.stcg111a) + " (section 196; 111A before).");
    if (tv.old) notes.push("A purchase before 1 February 2018 would get the 31 January 2018 value as its cost if that is higher; this estimate doesn’t use it, so the tax may be lower than shown.");
    if (Q.taxYear(sale) !== tv.year) notes.push("The sale falls in tax year " + Q.taxYear(sale) + "; the tax uses the " + tv.year + " slabs and rates" + (Q.before(sale, "2026-04-01") ? "." : ", as later years’ are not known yet."));
    notes.push("The tax view is an estimate: it takes your other income as entered and no other gains or losses that year" +
      (v.ty === "shr" ? ", and that STT was paid when the shares were bought and sold" : "") + ". Brokerage, exit loads and stamp duty are left out.");
  }

  function wantTax(v) { return v.ty === "eqf" || v.ty === "shr"; }

  // ---- CAGR
  function cagr(v) {
    var sv = v.sv || 0, ev = v.ev || 0, notes = [], hint = [];
    if (!(sv > 0)) return stop("Enter the value at the start, more than 0.");
    if (!v._given.ev || ev < 0) return stop("Enter the value at the end (0 if it is all gone).");
    var d1 = Q.valid(v.d1) ? v.d1 : "", d2 = Q.valid(v.d2) ? v.d2 : "", n, days = null, how;
    if (d1 && d2) {
      days = Q.day(d2) - Q.day(d1);
      if (days <= 0) return stop("The end date has to be after the start date.");
      n = days / 365;
      how = days + " days from " + Q.words(d1) + " to " + Q.words(d2) + ", ÷ 365";
    } else if (v.yrs > 0) {
      n = v.yrs;
      how = "As entered";
      if (d1 || d2) notes.push("Only one date was given, so the " + yrsWords(n) + " you entered are used.");
    } else return stop(d1 || d2 ? "Enter both dates, or the number of years." : "Enter the start and end dates, or the number of years.");

    var gain = ev - sv, ab = gain / sv, lr = Math.log(ev / sv) / n;   // log of (1 + CAGR)
    var big = ev > 0 && lr > Math.log1p(CAP), c = ev === 0 ? -1 : big ? Infinity : Math.expm1(lr);
    var rate = big ? "more than 10,000%" : pct(c);

    var rows = [["Value at the start", sv], ["Value at the end", ev], [gain < 0 ? "Loss" : "Gain", Math.abs(gain)],
      ["Absolute return", apct(ab)], ["Period", days != null && n >= 1 ? yrsWords(n) + " (" + days + " days)" : yrsWords(n)], ["CAGR, a year", rate]];
    var work = [["Years", how, yrsWords(n)], ["Growth", M(ev) + " ÷ " + M(sv), (ev / sv).toFixed(4) + " times"],
      ["CAGR", "(" + (ev / sv).toFixed(4) + ")^(1 ÷ " + (Math.round(n * 10000) / 10000) + ") − 1", rate],
      ["Absolute return", "(" + M(ev) + " − " + M(sv) + ") ÷ " + M(sv), apct(ab)]];
    if (n < 1) hint.push("<b>Under a year.</b> The CAGR scales the return up to a full year as if it went on at the same pace; over a short time that can look much larger than the " + apct(ab) + " you made.");
    if (days != null && days % 365 && Math.abs(days / 365.25 - Math.round(days / 365.25)) < 0.01) notes.push("Dates are counted as days ÷ 365, as XIRR does, so a 29 February in the period adds a day: " + days + " days is " + (Math.round(n * 10000) / 10000) + " years.");

    var r = { verdict: "Your CAGR: <em>" + rate + "</em> a year", rows: rows, work: work,
      sub: (gain < 0 ? "You lost " + M(-gain) : "You gained " + M(gain)) + " on " + M(sv) + " over " + yrsWords(n) + ": an absolute return of " + apct(ab) + ".",
      n: { cagr: isFinite(c) ? c * 100 : null, abs: ab * 100, gain: gain, years: n, days: days, big: big } };

    if (wantTax(v)) {
      var sale = d2 || Q.today(), buy = d1 || Q.iso(Q.day(sale) - Math.round(n * 365));
      if (!d1 || !d2) notes.push("For the tax view, without both dates the sale is taken as today, " + Q.words(sale) + ", and the purchase " + yrsWords(n) + " before it.");
      if (!d1 && n > 100) hint.push("The tax view needs the dates, or 100 years or less.");
      else if (Q.before(sale, Q.NEWRATES)) hint.push("The tax view covers sales from 23 July 2024, when today’s capital gains rates began.");
      else {
        var tv = taxView(v, [{ d: buy, gain: gain }], sale), after = ev - tv.tax;
        var pc = big ? null : Math.expm1(Math.log(after / sv) / n);
        r.rows.push(["Tax if you sell (estimate)", tv.tax], ["Value after that tax", after], ["CAGR after tax", pc == null ? "more than 10,000%" : pct(pc)]);
        r.work.push(["Tax as " + TYPE[v.ty], (tv.lt ? "Long-term" : "Short-term") + " gain of " + M(gain) + ", on top of your other income", tv.tax]);
        if (pc != null) r.work.push(["CAGR after tax", "(" + M(after) + " ÷ " + M(sv) + ")^(1 ÷ " + (Math.round(n * 10000) / 10000) + ") − 1", pct(pc)]);
        r.n.tax = tv.tax; r.n.after = after; r.n.cagrAfter = pc == null ? null : pc * 100; r.n.st = tv.st; r.n.lt = tv.lt;
        taxNotes(v, tv, sale, hint, notes);
      }
    }
    r.hint = hint.join("<br>");
    r.notes = ["CAGR is the steady yearly rate that turns the start value into the end value. It ignores what happened in between and any money added or taken out on the way: for those, use XIRR."].concat(notes);
    r.share = "CAGR " + rate + " a year: " + M(sv) + " to " + M(ev) + " over " + yrsWords(n) + ".";
    r.csv = [["Item", "Value"]].concat(r.rows.map(function (x) { return [x[0], typeof x[1] === "number" ? Math.round(x[1] * 100) / 100 : x[1]]; }));
    return r;
  }

  // ---- XIRR
  function xirr(v) {
    var p = readFlows(v.flows), notes = [], hint = [];
    if (!p.flows.length && !p.bad.length) return stop("Paste or type your cash flows, one per line: date, amount. Money put in is negative.");
    if (p.bad.length) return stop("Line " + p.bad.slice(0, 3).join(", ") + (p.bad.length > 3 ? " and " + (p.bad.length - 3) + " more" : "") +
      " couldn’t be read. Write each line as a date and an amount, such as 15-01-2025, -50000.");
    if (p.flows.length > MAX_ROWS) return stop("That is " + p.flows.length + " lines; this calculator takes up to " + MAX_ROWS + ". Add up the flows of each month, or of each day, and paste those.");
    if (p.flows.length < 2) return stop("One cash flow isn’t enough: add at least one more, such as what it is worth today, as a positive amount.");
    var m = merge(p.flows), out = 0, back = 0;
    p.flows.forEach(function (f) { if (f.a < 0) out -= f.a; else back += f.a; });
    if (!(out > 0) || !(back > 0)) return stop("Can’t compute an XIRR: it needs money put in (a negative amount) and money back or the value today (a positive amount).");
    var nz = m.filter(function (f) { return f.a !== 0; });
    if (m.length === 1 || nz.length < 2) return stop("Can’t compute an XIRR: " + (m.length === 1 ? "all the cash flows are on the same day, so no time passes." : "on each day the amounts cancel out."));
    if (signChanges(nz) === 0) return stop("Can’t compute an XIRR: once flows on the same day are added up, they are all on one side.");
    var first = nz[0].day, last = nz[nz.length - 1].day, span = last - first, n = span / 365;
    var s = solve(nz), gain = back - out, ab = gain / out;
    if (s.r != null && s.r > CAP) s = { r: null, high: true };
    if (s.r == null) return stop(s.high ? "The flows span only " + span + (span === 1 ? " day" : " days") + ", so the yearly rate is more than 10,000% and too large to show." :
      "No yearly rate between −100% and 10,000% makes these flows add up to nothing, so there is no XIRR to show.");
    var rate = pct(s.r);
    if (p.header) notes.push("The first line looked like a heading, so it was skipped.");
    if (p.flows.some(function (f) { return f.capped; })) notes.push("An amount above ₹1,000 crore was read as ₹1,000 crore.");
    if (m.length < p.flows.length) notes.push("Flows on the same day are added together: " + p.flows.length + " lines, " + m.length + " dates.");
    if (s.roots.length > 1) hint.push("<b>More than one rate fits.</b> Money goes in and out more than once, so " + s.roots.length + " rates make these flows add up to nothing (" +
      s.roots.slice().sort(function (x, y) { return x - y; }).map(pct).join(", ") + "). The one shown is " + (s.how === "Newton" ? "the one found from a 10% first guess" : "the one nearest 10%") + "; read it with care.");
    if (span < 365) hint.push("<b>Under a year.</b> XIRR scales the return up to a full year, so over " + span + " days it can look much larger, or smaller, than the " + apct(ab) + " you made.");

    var rows = [["Money put in", out], ["Money back, or value at the end", back], [gain < 0 ? "Loss" : "Gain", Math.abs(gain)], ["Absolute return", apct(ab)],
      ["Period", Q.words(nz[0].d) + " to " + Q.words(nz[nz.length - 1].d) + " (" + span + " days)"], ["Cash flows", String(p.flows.length)], ["XIRR, a year", rate]];
    var work = [["Times", "For each flow, the days since " + Q.words(nz[0].d) + " ÷ 365 (Actual/365)", ""],
      ["XIRR", "The rate r with Σ amount ÷ (1 + r)^(days ÷ 365) = 0, found by " + (s.how === "Newton" ? "Newton’s method" : "scanning for a change of sign and halving the gap (bisection)"), rate],
      ["Absolute return", "(" + M(back) + " − " + M(out) + ") ÷ " + M(out), apct(ab)]];
    var r = { verdict: "Your XIRR: <em>" + rate + "</em> a year", rows: rows, work: work,
      sub: "You put in " + M(out) + " and got back, or have, " + M(back) + ": " + (gain < 0 ? "a loss of " + M(-gain) : "a gain of " + M(gain)) + ", an absolute return of " + apct(ab) + ", over " + yrsWords(n) + ".",
      n: { xirr: s.r * 100, abs: ab * 100, gain: gain, out: out, back: back, days: span, flows: p.flows.length, dates: m.length, roots: s.roots.length } };

    if (wantTax(v)) {
      var sale = Q.iso(last), early = p.flows.some(function (f) { return f.a > 0 && f.day < last; });
      if (early) hint.push("The tax view needs all the money taken out on the last date. With withdrawals before it, which units went out first decides the tax: try the " +
        '<a href="../mutual-fund-tax-calculator/">mutual fund tax calculator</a> or the <a href="../share-capital-gains-calculator/">share capital gains calculator</a> with your units.');
      else if (Q.before(sale, Q.NEWRATES)) hint.push("The tax view covers sales from 23 July 2024, when today’s capital gains rates began.");
      else if (s.r > CAP) hint.push("The tax view needs a rate under 10,000% a year.");
      else {
        // Each purchase grown at the XIRR to the sale date; the lots' values add up to what came back.
        var lots = p.flows.filter(function (f) { return f.a < 0; }).map(function (f) {
          var t = (last - f.day) / 365, a = -f.a;
          return { d: f.d, gain: a * Math.expm1(t * Math.log1p(s.r)) };
        });
        var tv = taxView(v, lots, sale), mt = nz.map(function (f) { return { day: f.day, a: f.day === last ? f.a - tv.tax : f.a }; });
        var s2 = tv.tax > 0 ? solve(mt) : s, after = back - tv.tax;
        r.rows.push(["Tax if you sold on " + Q.words(sale) + " (estimate)", tv.tax], ["What you keep after that tax", after],
          ["XIRR after tax", s2.r == null ? "can’t be worked out" : pct(s2.r)]);
        r.work.push(["Gain in each purchase", "Each purchase grown at the XIRR to " + Q.words(sale) + "; together they make the gain of " + M(gain), ""]);
        if (tv.st) r.work.push(["Short-term part", "Bought 12 months or less before the sale", tv.st]);
        if (tv.lt) r.work.push(["Long-term part", "Bought more than 12 months before the sale (section 2(101) of the Income-tax Act, 2025)", tv.lt]);
        r.work = r.work.concat(Q.workTail(tv.d));
        if (s2.r != null) r.work.push(["XIRR after tax", "The same flows, with the tax taken off the last one", pct(s2.r)]);
        r.n.tax = tv.tax; r.n.after = after; r.n.xirrAfter = s2.r == null ? null : s2.r * 100; r.n.st = tv.st; r.n.lt = tv.lt;
        taxNotes(v, tv, sale, hint, notes);
      }
    }
    var shown = p.flows.slice(0, 50);
    r.table = { head: ["Date", "Amount", "Days from the first"], rows: shown.map(function (f) { return [Q.words(f.d), f.a, String(f.day - first)]; }) };
    if (p.flows.length > 50) notes.push("The table shows the first 50 of " + p.flows.length + " flows; the CSV has them all.");
    r.hint = hint.join("<br>");
    r.notes = ["XIRR is the yearly rate that makes every amount you put in, grown to each date, match every amount you got back: it allows for when each rupee went in or came out. Days are counted as days ÷ 365, as spreadsheets’ XIRR does."].concat(notes);
    r.share = "XIRR " + rate + " a year on " + M(out) + " put in over " + yrsWords(n) + ".";
    r.csv = [["Date", "Amount"]].concat(p.flows.map(function (f) { return [f.d, f.a]; }));
    return r;
  }

  TB.tool({
    render: function (r, v) {
      var x = v.mode === "xirr", a = document.getElementById("cx-c"), b = document.getElementById("cx-x");
      if (a) a.hidden = x;
      if (b) b.hidden = !x;
    },
    calc: function (v) { return v.mode === "xirr" ? xirr(v) : cagr(v); }
  });
  TB.cagrXirr = { readFlows: readFlows, solve: solve, merge: merge };
})();
