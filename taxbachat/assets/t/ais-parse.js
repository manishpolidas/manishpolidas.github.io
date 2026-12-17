/* AIS and Form 26AS matcher: the text reader and the comparison. Pure functions on text and numbers (no DOM, no network),
   on TB.ais, so tests can call them. Builds on TB.doc (doc-parse.js).

   TB.ais.parse(text)           AIS / 26AS text -> { rows: [deductors], cat: {salary, interest, ...}, tds, tcs, pan, year, lines, used }
   TB.ais.flatten(json)         a parsed JSON file -> text lines the reader can take
   TB.ais.fromCsv(text)         a CSV file -> text lines
   TB.ais.compare(plan, ais)    what you plan to report against what the department holds -> { findings, ... }
   TB.ais.SAMPLE                made-up AIS text (fake names, TANs and PAN) for trying the page

   The reader goes by the words and section codes on each line, not by where a column sits, because layouts differ and change.
   Where a summary and its detail both appear, the larger of the two is kept for each kind of income, so nothing is counted twice. */
(function () {
  var TB = (window.TB = window.TB || {});
  var D = TB.doc, A = (TB.ais = TB.ais || {});

  var DATERE = /\b\d{1,2}[-\/](?:[A-Za-z]{3}|\d{1,2})[-\/]\d{2,4}\b/g;
  var PANRE = /\b[A-Z]{5}\d{4}[A-Z]\b/;
  var SEP = "¦";   // marks the end of a descriptive prefix on a line made from JSON or CSV
  var MASKRE = /\b[X*]{5}\d{4}[A-Z*X]\b/i;

  // Section codes: the TDS sections are the ones named on Form 26AS; the words are the AIS's own information descriptions.
  var KINDS = ["salary", "interest", "dividend", "rent", "sale", "invest", "business", "cashdep", "cashwd", "property", "card", "forex", "vda", "refund", "other"];
  A.LABELS = { salary: "Salary", interest: "Interest (savings, deposits)", dividend: "Dividends", rent: "Rent received", sale: "Sale of shares or units (sale value)",
    invest: "Shares and units bought", business: "Fees, commission, contract receipts", cashdep: "Cash deposits", cashwd: "Cash withdrawals (TDS only)",
    property: "Property bought or sold", card: "Credit-card payments", forex: "Money sent abroad", vda: "Crypto transfers", refund: "Refund of tax", other: "Other entries" };

  function classify(row, text) {
    var t = text.toLowerCase(), sec = String(row.sec || "").toUpperCase();
    if (/refund/.test(t) && !row.tan) return "refund";
    if (/^206C|^206AA/.test(sec) || /\btcs\b|tax collected at source/.test(t)) return "tcs";
    if (/cash deposit/.test(t)) return "cashdep";
    if (/credit card|card payment|card bill/.test(t)) return "card";
    if (/foreign|remittance|\blrs\b|outward/.test(t)) return "forex";
    if (/immovable|property/.test(t) || /^194IA/.test(sec)) return "property";
    if (/^194N/.test(sec) || /cash withdrawal/.test(t)) return "cashwd";
    if (/(purchase|invest|subscription|bought)/.test(t) && /mutual|shares|securit|bond|debenture|units/.test(t) && !/sale|redemption|sold|repurchase/.test(t)) return "invest";
    var c = D.category({ sec: sec, name: row.name, raw: text }).key;
    if (c === "gains") return "sale";
    if (c === "cash") return "cashwd";
    if (c === "insurance" || c === "winnings") return "other";
    return KINDS.indexOf(c) >= 0 ? c : "other";
  }

  // The amounts at the end of a line with no TAN: a leading small whole number is a count of entries, not money.
  function lineAmount(line) {
    var s = line.replace(DATERE, " ");
    var amts = D.splitLine(s).amts;
    if (amts.length >= 2 && amts[0] > 0 && amts[0] < 1000 && amts[0] === Math.floor(amts[0])) amts = amts.slice(1);
    return amts.length ? amts[amts.length - 1] : null;
  }

  A.parse = function (text) {
    var out = { rows: [], cat: {}, tds: 0, tcs: 0, pan: "", year: "", lines: 0, used: 0, sub: { savings: 0, deposit: 0, recurring: 0 } };
    KINDS.forEach(function (k) { out.cat[k] = 0; });
    var tanSum = {}, kwSum = {}, subT = { savings: 0, deposit: 0, recurring: 0 }, subK = { savings: 0, deposit: 0, recurring: 0 };
    KINDS.forEach(function (k) { tanSum[k] = 0; kwSum[k] = 0; });
    var s0 = String(text == null ? "" : text).replace(/ /g, " ");
    // "18.5 lakh" and "1.2 crore" are amounts in words: write them out in digits before reading.
    s0 = s0.replace(/(\d[\d,]*(?:\.\d+)?)\s*(lakhs?|lacs?|crores?)\b/gi, function (m, n, u) {
      return String(Math.round(parseFloat(n.replace(/,/g, "")) * (/^cr/i.test(u) ? 1e7 : 1e5)));
    });
    // The same text pasted twice would count every line twice: keep one copy.
    var ls = s0.split(/\r?\n/).map(function (x) { return x.trim(); }).filter(Boolean);
    if (ls.length >= 2 && ls.length % 2 === 0 && ls.slice(0, ls.length / 2).join("\n") === ls.slice(ls.length / 2).join("\n")) {
      s0 = ls.slice(0, ls.length / 2).join("\n"); out.repeated = true;
    }
    var pm = s0.match(MASKRE) || s0.match(PANRE);
    if (pm) { var p = pm[0].toUpperCase(); out.pan = "XXXXX" + p.slice(5); }   // only ever shown masked, and never kept
    var ym = /(?:financial\s+year|\bF\.?Y\.?|previous\s+year)\s*[:\-]?\s*(20\d\d)\s*[-–]\s*(\d{2,4})/i.exec(s0);
    if (ym) out.year = ym[1] + "-" + ym[2].slice(-2);

    s0.split(/\r?\n/).forEach(function (line) {
      var raw = line.trim();
      if (!raw || !/\d/.test(raw)) return;
      if (/^(?:page\s+\d|\d+\s*(?:of|\/)\s*\d+$)/i.test(raw)) return;
      out.lines++;
      var cut = raw.indexOf(SEP), body = cut >= 0 ? raw.slice(cut + 1) : raw;
      raw = raw.replace(SEP, " ");
      var rows = D.parseRows(body), r = rows[0];
      if (r && r.tan) {
        var kind = classify(r, raw);
        if (kind === "tcs") { out.tcs += r.tds || 0; out.rows.push({ tan: r.tan, name: r.name, sec: r.sec, paid: r.paid, tds: r.tds || 0, kind: "tcs" }); out.used++; return; }
        out.rows.push({ tan: r.tan, name: r.name, sec: r.sec, paid: r.paid, tds: r.tds || 0, kind: kind });
        tanSum[kind] += r.paid; out.tds += r.tds || 0; out.used++;
        if (kind === "interest") {
          var lt = raw.toLowerCase();
          if (/saving/.test(lt)) subT.savings += r.paid; else if (/recurring/.test(lt)) subT.recurring += r.paid; else subT.deposit += r.paid;
        }
        return;
      }
      // No TAN: an information line such as "Interest from savings bank account  Some Bank  1  18,500".
      var amt = lineAmount(raw);
      if (amt == null) return;
      var kw = classify({ sec: "", name: raw }, raw);
      if (kw === "other") return;
      if (kw === "tcs") { out.tcs += amt; out.used++; return; }
      kwSum[kw] += amt; out.used++;
      if (kw === "interest") {
        var l2 = raw.toLowerCase();
        if (/saving/.test(l2)) subK.savings += amt; else if (/recurring/.test(l2)) subK.recurring += amt; else subK.deposit += amt;
      }
    });
    KINDS.forEach(function (k) { out.cat[k] = Math.max(tanSum[k], kwSum[k]); });
    var tot = function (o) { return o.savings + o.deposit + o.recurring; };
    out.sub = tot(subK) >= tot(subT) ? subK : subT;
    return out;
  };

  /* ---------- other file kinds ---------- */
  A.flatten = function (j) {
    var lines = [];
    // A parent key that names both TDS and TCS (such as "tdsTcsInfo") says nothing about one entry: the entry's own keys and section decide. (Real portal key names are not verified here.)
    var both = function (k) { return /tds/i.test(k) && /tcs/i.test(k); };
    function words(k) { return String(k).replace(/([a-z])([A-Z])/g, "$1 $2").replace(/[_\-]+/g, " "); }
    function walk(x, path) {
      if (x == null) return;
      if (Array.isArray(x)) { x.forEach(function (y) { walk(y, path); }); return; }
      if (typeof x === "object") {
        var scal = [], kids = [];
        Object.keys(x).forEach(function (k) {
          var y = x[k];
          if (y != null && typeof y === "object") kids.push(k);
          else if (y != null && y !== "") scal.push(y);
        });
        if (scal.length) {
          var pw = path.filter(function (k) { return !both(k); }).slice(-3).map(words).join(" "), hasTan = scal.some(function (s) { return /^[A-Z]{4}\d{5}[A-Z]$/.test(String(s).trim().toUpperCase()); });
          lines.push(((hasTan && pw ? pw + " " + SEP + " " : pw + "  ") + scal.join("  ")).trim());   // for a deductor the path words describe the line, they are not part of its name
        }
        kids.forEach(function (k) { walk(x[k], path.concat(k)); });
        return;
      }
      lines.push((path.filter(function (k) { return !both(k); }).slice(-3).map(words).join(" ") + "  " + x).trim());
    }
    walk(j, []);
    return lines.join("\n");
  };

  A.fromCsv = function (text) {
    var rows = [], row = [], cell = "", q = false, s = String(text || "").replace(/^﻿/, "");
    for (var i = 0; i < s.length; i++) {
      var c = s[i];
      if (q) { if (c === '"') { if (s[i + 1] === '"') { cell += '"'; i++; } else q = false; } else cell += c; }
      else if (c === '"') q = true;
      else if (c === ",") { row.push(cell); cell = ""; }
      else if (c === "\n" || c === "\r") { if (c === "\r" && s[i + 1] === "\n") i++; row.push(cell); rows.push(row); row = []; cell = ""; }
      else cell += c;
    }
    if (cell !== "" || row.length) { row.push(cell); rows.push(row); }
    return rows.map(function (r) {
      var c = r.map(function (x) { return x.trim(); }), t = -1;
      c.forEach(function (x, i) { if (t < 0 && /^[A-Z]{4}\d{5}[A-Z]$/.test(x.toUpperCase())) t = i; });
      var f = c.filter(Boolean);
      // A description cell before the deductor's name is not part of the name.
      if (t >= 2 && c[0]) return c[0] + " " + SEP + " " + c.slice(1).filter(Boolean).join("  ");
      return f.join("  ");
    }).join("\n");
  };

  /* ---------- the comparison ---------- */
  var HEADS = [["sal", "Salary", "salary", "sal"], ["int", "Interest", "interest", "int"], ["div", "Dividends", "dividends", "div"],
    ["rent", "Rent received", "rent", "rent"], ["biz", "Fees, commission or contract receipts", "fees and commission", "oth"]];
  var n0 = function (x) { return +x || 0; };

  // plan: {sal,int,div,rent,cg,oth,tds, given:{...}}; a: {sal,int,div,rent,biz,sale,invest,cash,prop,card,forex,tds,tcs,refund}
  A.compare = function (p, a, money, pct) {
    money = money || function (n) { return "₹" + Math.round(n).toLocaleString("en-IN"); };
    pct = pct || function (x) { return Math.round(x * 100) + "%"; };
    var F = [], add = function (id, lvl, title, why, next) { F.push({ id: id, lvl: lvl, title: title, why: why, next: next || "" }); };
    var planSum = n0(p.sal) + n0(p.int) + n0(p.div) + n0(p.rent) + n0(p.cg) + n0(p.oth);
    var haveAny = HEADS.some(function (h) { return n0(p[h[3]]) > 0; }) || n0(p.cg) > 0 || n0(p.tds) > 0;

    HEADS.forEach(function (h) {
      var plan = n0(p[h[3]]), s = n0(a[h[0]]);
      if (!s) return;
      var gap = s - plan;
      if (gap <= Math.max(1000, 0.01 * s)) return;
      var lvl = (plan === 0 || (gap >= 10000 && gap / s >= 0.1)) ? 3 : 2;
      var why = "The AIS shows " + money(s) + " of " + h[2] + " and you plan to report " + (plan ? money(plan) : "none") + ": " + money(gap) + " less" + (plan ? " (" + pct(gap / s) + ")" : "") +
        ". The department compares the return with this record and can adjust the income.";
      var next = (h[0] === "biz" ? "Add it as business, professional or other income after your expenses." : "Add " + (plan ? "the difference" : "it") + " to your return.") +
        " If the entry is wrong or not yours, give feedback on it in the AIS (choose the feedback option that fits, as listed on the portal (Optional button in the Feedback column)) and keep your proof.";
      if (h[0] === "sal") next = "Check it against your Form 16 or Form 130 (AIS salary is before exemptions and the standard deduction, so it can be higher than taxable salary). Report salary as gross; if the entry is wrong, ask the employer to correct their TDS return, or give feedback in the AIS.";
      add("h_" + h[0], lvl, h[1] + ": AIS is higher than your plan", why, next);
    });

    if (n0(a.sale) > 0) {
      if (!n0(p.cg)) add("sale", 2, "Sales of shares or units in the AIS, no capital gains planned",
        "The AIS shows " + money(a.sale) + " of sale value. That is the price, not your gain. You still report the gain or loss, and a loss can only be carried forward if you report it.",
        "Download the capital gains statement from your broker or fund house and report the gain or loss in the capital gains schedule.");
      else add("sale", 1, "Sale value in the AIS: check your gain against it",
        "The AIS shows " + money(a.sale) + " of sale value and you plan to report " + money(p.cg) + " of gain. The two are not meant to match; the gain is the sale value less cost and expenses.",
        "Keep the broker’s statement to show how you got from one to the other.");
    }

    var aisTds = n0(a.tds), claim = n0(p.tds);
    if (aisTds > 0 && p.given && p.given.tds) {
      if (claim - aisTds > 100) add("tds", claim - aisTds >= 1000 ? 3 : 2, "TDS claimed is more than the AIS or Form 26AS shows",
        "You claim " + money(claim) + " but the statement shows " + money(aisTds) + ": " + money(claim - aisTds) + " more. Credit is given for tax that shows against your PAN.",
        "Claim only what shows, or ask the deductor to correct their TDS return. The TDS reconciliation tool can match it deductor by deductor.");
      else if (aisTds - claim > 100) add("tds", 2, "TDS in the statement that you have not claimed",
        "The statement shows " + money(aisTds) + " of TDS against your PAN and you claim " + money(claim) + ": " + money(aisTds - claim) + " not claimed. That is tax already paid on your behalf.",
        "Check which deductor it is, and include it in the TDS credit in your return so you do not pay it twice.");
    } else if (aisTds > 0) add("tds", 1, "TDS credit available", "The statement shows " + money(aisTds) + " of TDS against your PAN. You can claim it in your return.", "Enter what you will claim above to compare.");

    if (n0(a.tcs) > 0) add("tcs", 1, "Tax collected at source", "The statement shows " + money(a.tcs) + " of TCS, for example on foreign remittances or an overseas tour package. It is credit against your tax.", "Claim it in your return; it shows against your PAN only if the collector filed it.");

    var tx = [["cash", "cash deposits", 1e6, "cashdep"], ["prop", "property", 45e5, "property"], ["card", "credit-card payments", 1e6, "card"], ["invest", "shares and units bought", 1e6, "invest"]];
    var hv = [], sum = 0, below = [];
    tx.forEach(function (t) {
      var v = n0(a[t[0]]);
      if (v >= t[2]) { hv.push(t[1] + " " + money(v)); sum += v; } else if (v > 0) below.push(t[1] + " " + money(v));
    });
    if (hv.length) add("hv", sum > planSum ? 3 : 2, "Large transactions reported about you",
      "Banks, registrars, card companies and funds report these to the department: " + hv.join(", ") + "." +
      (sum > planSum ? " Together they are more than the " + money(planSum) + " of income you plan to report." : " Your planned income of " + money(planSum) + " covers them."),
      "Be ready to say where the money came from (savings, sale, loan, gift) and keep the papers. If a figure is wrong, give feedback on it in the AIS.");
    if (n0(a.forex) > 0) add("forex", 2, "Money sent abroad",
      "The AIS shows " + money(a.forex) + " sent abroad. Foreign assets or income, and shares in a foreign company, go in the foreign assets schedule of the return even when no tax is due.",
      "If any of it bought an asset abroad, fill in the foreign assets schedule. Money sent to family or for study is not income, but keep the record.");
    if (below.length) add("below", 1, "Other transactions listed", "The AIS also lists " + below.join(", ") + ". These are under the usual reporting levels used here but still appear in your record.", "Check that each is yours.");
    if (n0(a.refund) > 0) add("refund", 1, "Refund of an earlier year", "The AIS shows " + money(a.refund) + " of refund. Interest paid with a refund is usually taxable in the year you receive it.", "Check the interest part and include it under other income.");
    if (n0(a.vda) > 0) add("vda", 2, "Crypto transfers in the AIS", "The AIS shows " + money(a.vda) + " of virtual digital asset transfers. These are taxed separately and have their own schedule.", "Report each sale in the virtual digital assets schedule.");

    var K = ["", "low", "med", "high"], n = { high: 0, med: 0, low: 0 };
    F.forEach(function (f) { n[K[f.lvl]]++; });
    F.sort(function (x, y) { return y.lvl - x.lvl; });
    return { findings: F, n: n, planSum: planSum, haveAny: haveAny };
  };

  /* ---------- made-up sample ---------- */
  A.SAMPLE = [
    "SAMPLE ONLY. Made-up data: invented names, invented TANs, masked PAN. Not a real statement.",
    "Annual Information Statement (sample layout)",
    "PAN XXXXX1234X   Name  SAMPLE PERSON",
    "Financial year 2025-26",
    "Part B: TDS and TCS information",
    "ABCD12345E  SAMPLE TECHNOLOGIES PRIVATE LIMITED  192  Salary  1850000  211430",
    "EFGH12345K  SAMPLE BANK LIMITED  194A  Interest other than on securities  61000  6100",
    "IJKL12345M  SAMPLE FUND HOUSE LIMITED  194  Dividend  8000  800",
    "MNOP12345Q  SAMPLE TENANT SERVICES LIMITED  194I  Rent  96000  9600",
    "QRST12345U  SAMPLE BANK LIMITED  206C  Tax collected on remittance  800000  2000",
    "Part B: Specified financial transactions",
    "Interest from savings bank account  SAMPLE BANK LIMITED  1  18500",
    "Interest from term deposit  SAMPLE BANK LIMITED  1  61000",
    "Sale of securities and units of mutual fund  SAMPLE BROKING LIMITED  6  540000",
    "Purchase of mutual fund units  SAMPLE FUND HOUSE LIMITED  4  300000",
    "Cash deposits in bank account  SAMPLE BANK LIMITED  3  1250000",
    "Credit card payment  SAMPLE CARD SERVICES LIMITED  12  1150000",
    "Foreign remittance  SAMPLE BANK LIMITED  1  800000",
    "Part B: Demand and refund",
    "Refund of income tax for an earlier year  1  12000"
  ].join("\n");
})();
