/* Capital gains statement analyser, the engine. Reads a broker's or fund registrar's CSV, finds its columns, matches
   a tradebook's sales to its buys (first in, first out), sorts each sale into its tax bucket, sets off losses where
   they save the most tax and works out the tax with TB.tax. Pure functions on TB.cgi, shared by the page and the
   tests: nothing here touches the page, the network or storage.

   Rules (tax years 2025-26 and 2026-27; Income-tax Act, 2025 from 1 April 2026, numbers in brackets):
   - Listed shares, equity funds and other listed securities are long-term after 12 months, everything else after
     24 (2(42A); 2(101)). Long-term means sold after the same date 12 or 24 months later.
   - Short-term gains on listed shares and equity funds: 20% (111A; 196). Long-term: 12.5% on the year's total
     above Rs 1.25 lakh (112A; 198). Other long-term gains: 12.5% without indexation (112; 197). Other short-term
     gains: slab rates.
   - Debt funds (over 65% in debt) bought from 1 April 2023, market-linked debentures and unlisted bonds: short-term
     at slab rates however long they are held (50AA; 76).
   - Shares and equity funds bought before 1 February 2018: cost is the higher of what was paid and the lower of the
     31 January 2018 value and the sale value (55(2)(ac); 90(7)).
   - A short-term loss can be set off against any capital gain; a long-term loss only against long-term gains
     (70; 108), never against other income (71; 109). Left over, they carry forward 8 years (74; 111).
   - Same-day buy and sell of shares is speculative business income; its loss only offsets speculative income and
     carries forward 4 years (43(5) and 73; 113). */
(function () {
  var TB = window.TB || (window.TB = {});
  var C = (TB.cgi = {});
  var DAY = 864e5, EPS = 1e-7;

  // ------------------------------------------------------------------ dates, as whole days since 1 January 1970
  var MON = { jan: 1, feb: 2, mar: 3, apr: 4, may: 5, jun: 6, jul: 7, aug: 8, sep: 9, oct: 10, nov: 11, dec: 12 };
  var MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function day(y, m, d) {
    if (!(y >= 1900 && y <= 2100 && m >= 1 && m <= 12 && d >= 1 && d <= 31)) return null;
    var t = Date.UTC(y, m - 1, d);
    return new Date(t).getUTCMonth() === m - 1 ? t / DAY : null;
  }
  var yy = function (y) { y = +y; return y < 100 ? y + (y < 70 ? 2000 : 1900) : y; };
  var mon = function (s) { return MON[String(s).slice(0, 3).toLowerCase()]; };
  // dd-mm-yyyy, dd/mm/yy, dd.mm.yyyy, dd-MMM-yyyy, 5 April 2026, Apr 5, 2026, yyyy-mm-dd (with or without a time),
  // and Excel's day numbers. mdy reads 04/05/2026 as 5 April (only when the column shows it is month first).
  function date(s, mdy) {
    s = String(s == null ? "" : s).trim().replace(/\s+/g, " ");
    if (!s) return null;
    var m = /^(\d{4})[-\/.](\d{1,2})[-\/.](\d{1,2})(?:$|[T ])/.exec(s);
    if (m) return day(+m[1], +m[2], +m[3]);
    m = /^(\d{1,2})[-\/.](\d{1,2})[-\/.](\d{4}|\d{2})(?:$|[T ,])/.exec(s);
    if (m) return mdy ? day(yy(m[3]), +m[1], +m[2]) : day(yy(m[3]), +m[2], +m[1]);
    m = /^(\d{1,2})(?:st|nd|rd|th)?[-\/. ]?([A-Za-z]{3,9})\.?[-\/., ]*(\d{4}|\d{2})(?:$|[T ])/.exec(s);
    if (m && mon(m[2])) return day(yy(m[3]), mon(m[2]), +m[1]);
    m = /^([A-Za-z]{3,9})\.?[-\/ ](\d{1,2})(?:st|nd|rd|th)?,?[-\/ ](\d{4})(?:$|[T ])/.exec(s);
    if (m && mon(m[1])) return day(+m[3], mon(m[1]), +m[2]);
    m = /^(\d{5})(?:\.\d+)?$/.exec(s);
    if (m && +m[1] > 20000 && +m[1] < 80000) return +m[1] - 25569;
    return null;
  }
  function parts(d) { var x = new Date(d * DAY); return [x.getUTCFullYear(), x.getUTCMonth(), x.getUTCDate()]; }
  var iso = function (d) { return d == null ? "" : new Date(d * DAY).toISOString().slice(0, 10); };
  var nice = function (d) { if (d == null) return ""; var p = parts(d); return p[2] + " " + MN[p[1]] + " " + p[0]; };
  // The same date k months later; 31 January plus one month is 28 or 29 February.
  function plusMonths(d, k) {
    var p = parts(d), last = new Date(Date.UTC(p[0], p[1] + k + 1, 0)).getUTCDate();
    return Date.UTC(p[0], p[1] + k, Math.min(p[2], last)) / DAY;
  }

  // ------------------------------------------------------------------ numbers
  // "1,23,456.78", "(1,234.50)" for a loss, "₹ 2,500", "Rs. 300", "1.234,56", "-" for nothing.
  function num(s) {
    if (s == null) return null;
    if (typeof s === "number") return isFinite(s) ? s : null;
    s = String(s).trim();
    if (!s) return null;
    var neg = false;
    if (/^\(.*\)$/.test(s)) { neg = true; s = s.slice(1, -1); }
    s = s.replace(/[₹\s ]/g, "").replace(/^(rs\.?|inr)/i, "");
    // "2 crore" and "5 lakh" are amounts; a short number with a bare "cr" is ambiguous (credit mark or crore), so it is not read.
    var mag = /^([\d.]+)(crores?|lakhs?|lacs?)$/i.exec(s);
    if (mag && isFinite(+mag[1])) return +mag[1] * (/^c/i.test(mag[2]) ? 1e7 : 1e5) * (neg ? -1 : 1);
    if (/^\d{1,3}(\.\d{1,2})?cr$/i.test(s) && !/\.\d\d$/.test(s.replace(/cr$/i, ""))) return null;
    s = s.replace(/(rs\.?|inr|cr|dr)$/i, "");
    if (/^[-−–]/.test(s)) { neg = !neg; s = s.slice(1); }
    if (/[-−]$/.test(s)) { neg = !neg; s = s.slice(0, -1); }
    s = s.replace(/^(rs\.?|inr)/i, "");
    if (!s) return null;
    var dot = s.indexOf(".") >= 0, com = s.indexOf(",") >= 0;
    if (dot && com) s = s.lastIndexOf(",") > s.lastIndexOf(".") ? s.replace(/\./g, "").replace(",", ".") : s.replace(/,/g, "");
    else if (com) {
      if (/^\d{1,3}(,\d{2})*,\d{3}$/.test(s) || /^\d{1,3}(,\d{3})+$/.test(s)) s = s.replace(/,/g, "");
      else if (/^\d+,\d+$/.test(s)) s = s.replace(",", ".");
      else s = s.replace(/,/g, "");
    }
    if (!/^(\d+\.?\d*|\.\d+)(e[+-]?\d+)?$/i.test(s)) return null;
    var n = parseFloat(s);
    return isFinite(n) ? (neg ? -n : n) : null;
  }

  // ------------------------------------------------------------------ CSV
  // The separator: comma, semicolon, tab or pipe, whichever splits the first lines most consistently.
  function sniff(text) {
    var lines = text.slice(0, 20000).split(/\r\n|\n|\r/).filter(function (l) { return /\S/.test(l); }).slice(0, 40);
    var best = ",", bestScore = 0;
    [",", ";", "\t", "|"].forEach(function (c, pri) {
      var counts = {};
      lines.forEach(function (l) {
        var k = 0, q = false;
        for (var i = 0; i < l.length; i++) { var ch = l.charAt(i); if (ch === '"') q = !q; else if (ch === c && !q) k++; }
        if (k) counts[k] = (counts[k] || 0) + 1;
      });
      var mode = 0, freq = 0;
      Object.keys(counts).forEach(function (k) { if (counts[k] > freq || (counts[k] === freq && +k > mode)) { mode = +k; freq = counts[k]; } });
      // Lines that agree count most; a tab, semicolon or pipe that splits most lines beats commas inside numbers.
      var score = freq * 100 + Math.min(mode, 60) + (pri && freq >= lines.length * 0.6 ? 5000 : 0);
      if (mode && score > bestScore) { bestScore = score; best = c; }
    });
    return best;
  }
  // Cells of each line: quotes may hold separators, line breaks and "" for a quote mark.
  function csv(text, sep) {
    text = String(text == null ? "" : text).replace(/^﻿/, "");
    sep = sep || sniff(text);
    var rows = [], row = [], i = 0, n = text.length;
    if (!n) return { rows: [], sep: sep };
    for (;;) {
      var j = i;
      while (j < n && (text.charAt(j) === " " || text.charAt(j) === "\t") && text.charAt(j) !== sep) j++;
      var cell, m;
      if (text.charAt(j) === '"') {
        cell = ""; var k = j + 1;
        for (;;) {
          var e = text.indexOf('"', k);
          if (e < 0) { cell += text.slice(k); k = n; break; }
          cell += text.slice(k, e);
          if (text.charAt(e + 1) === '"') { cell += '"'; k = e + 2; continue; }
          k = e + 1; break;
        }
        m = k;
        while (m < n) { var c1 = text.charAt(m); if (c1 === sep || c1 === "\n" || c1 === "\r") break; m++; }
        if (/\S/.test(text.slice(k, m))) cell += text.slice(k, m);
      } else {
        m = i;
        while (m < n) { var c2 = text.charAt(m); if (c2 === sep || c2 === "\n" || c2 === "\r") break; m++; }
        cell = text.slice(i, m);
      }
      row.push(cell);
      i = m;
      if (i >= n) { rows.push(row); break; }
      if (text.charAt(i) === sep) { i++; if (i >= n) { row.push(""); rows.push(row); break; } continue; }
      rows.push(row); row = [];
      i += text.charAt(i) === "\r" && text.charAt(i + 1) === "\n" ? 2 : 1;
      if (i >= n) break;
    }
    return { rows: rows, sep: sep };
  }

  // ------------------------------------------------------------------ columns
  // Header names as words: "Sell Value (Rs.)" -> "sell value", "Date_1" -> "date 1", "Buy/Sell" -> "buy sell".
  function norm(h) {
    return String(h == null ? "" : h).toLowerCase().replace(/&/g, " and ").replace(/[^a-z0-9]+/g, " ")
      .replace(/\b(in )?(rs|inr|rupees)\b/g, " ").replace(/\s+/g, " ").trim();
  }
  var STT = /\bstt\b|securities transaction tax|transaction tax/;
  // For each kind of column: [pattern, score] on the header's words, and words that rule a header out.
  var SYN = {
    name: [[/^(symbol|scrip|scrip name|scrip symbol|stock|stock name|stock symbol|security|security name|security description|instrument|instrument name|company|company name|scheme|scheme name|share|share name|trading symbol|tradingsymbol|script|script name|name of the security|name of security|name of scrip|name of the scrip|name of the scheme|scheme description|asset name|contract|contract name|particulars|ticker|scrip description|stock description)$/, 10],
      [/\b(scheme|security|scrip|script|stock|share|instrument|company|symbol) (name|description)\b/, 6], [/^(name|fund|fund name|description|desc|asset)$/, 4]],
    isin: [[/^isin( code| no| number)?$/, 10], [/\bisin\b/, 8]],
    qty: [[/^(sell|sale|sold|redeemed|redemption|red|exit|closed|matched|realised|realized) ?(qty|quantity|units|unit|shares)$|^(qty|quantity|units|shares) (sold|redeemed)$|^redunits$|^units redeemed$/, 10],
      [/^(qty|quantity|units|unit|no of units|number of units|no of shares|number of shares|shares|total qty|total quantity|net qty|traded qty|trade qty|traded quantity|nos|no s)$/, 9],
      [/\b(qty|quantity|units)\b/, 5], [/^(buy|purchase|purchased|purh) ?(qty|quantity|units|unit)$|^purhunit$/, 3]],
    buyDate: [[/^(buy|purchase|entry|acquisition|acquired|allotment|investment|open|opening|buy trade|purchase trade|purchased) (date|dt|on)$|^date of (purchase|acquisition|allotment|investment|buy|entry)$|^date 1$|^(purchase|buy) trade date$/, 10],
      [/(buy|purchase|purh|entry|acqui|allot|invest)\w* (.* )?(date|dt)\b|\b(date|dt) of (purchase|acqui|allot|buy|entry|invest)/, 7]],
    sellDate: [[/^(sell|sale|exit|redemption|transfer|close|closing|disposal|sold|sell trade|sale trade|realisation|realization) (date|dt|on)$|^date of (sale|redemption|transfer|exit|sell|disposal)$|^(sell|sale) trade date$/, 10],
      [/(sell|sale|sold|exit|redemp|redeem|transfer|dispos|realis|realiz)\w* (.* )?(date|dt)\b|\b(date|dt) of (sale|sell|redemp|transfer|exit|dispos)/, 7],
      [/^(date|trxn date|transaction date|txn date|trade date)$/, 3]],
    buyValue: [[/^(buy|purchase|entry|acquisition|investment|invested|buy trade|purchase trade|net buy|total buy|total purchase|gross buy) (value|amount|amt|cost|val|consideration|total)$|^(cost|total cost|cost of acquisition|acquisition cost|purchase cost|buy cost|actual cost|cost value|invested amount|amount invested|investment amount|cost amount|book value|buy total)$/, 10],
      [/(buy|purchase|purh|entry|acqui|invest)\w* (.* )?(value|amount|amt|cost|val|consideration)\b|^cost of acquisition/, 7]],
    buyPrice: [[/^(buy price|purchase price|buy rate|purchase rate|buy avg|buy average|buy avg price|buy average price|avg buy price|average buy price|avg purchase price|average purchase price|avg cost|average cost|unit cost|cost price|cost per unit|cost per share|purchase nav|buy nav|nav at purchase|purchase unit price|entry price|entry rate|rate of purchase|purchase price per unit|buy price per unit)$/, 10],
      [/(buy|purchase|purh|entry|cost)\w* (.* )?(price|rate|nav|avg|average)\b|\bunit cost\b|\bcost per\b|\b(avg|average) cost\b/, 7]],
    sellValue: [[/^(sell|sale|exit|redemption|realisation|realization|net sell|net sale|total sell|total sale|gross sell|gross sale|sell trade|sale trade|sales) (value|amount|amt|proceeds|consideration|val|total)$|^(sale proceeds|sell proceeds|sale consideration|full value of consideration|consideration received|realised value|realized value|redemption proceeds|sale total|sell total)$/, 10],
      [/(sell|sale|sold|exit|redemp|redeem|realis|realiz)\w* (.* )?(value|amount|amt|proceeds|consideration|val)\b|full value of consideration/, 7]],
    sellPrice: [[/^(sell price|sale price|sell rate|sale rate|sell avg|sell average|sell avg price|sell average price|avg sell price|average sell price|avg sale price|average sale price|redemption nav|redemption price|sell nav|sale nav|exit price|exit rate|nav at redemption|rate of sale|sale price per unit|sell price per unit|redemption rate)$/, 10],
      [/(sell|sale|sold|exit|redemp)\w* (.* )?(price|rate|nav|avg|average)\b/, 7], [/^(price|nav|rate)$/, 3]],
    charges: [[/^(charges|total charges|other charges|brokerage|transaction charges|exchange transaction charges|exchange charges|exchange turnover charges|turnover charges|sebi charges|sebi fees|sebi turnover fees|sebi turnover charges|stamp duty|stamp charges|gst|cgst|sgst|igst|utgst|ipft|ipft charges|clearing charges|dp charges|depository charges|expenses|transfer expenses|expenditure|transaction cost|transaction costs|brokerage and charges|charges and taxes|taxes and charges|buy charges|sell charges|buy brokerage|sell brokerage|other expenses|expenses on transfer|expenditure on transfer|total expenses)$/, 9],
      [/charge|brokerage|expense|expenditure|stamp|\bgst\b|sebi|ipft|clearing/, 6]],
    term: [[/^(term|holding|holding type|holding period|period of holding|st lt|st or lt|lt st|lt or st|stcg ltcg|ltcg stcg|gain type|type of gain|capital gain type|cg type|nature of gain|long short|short long|type of capital gain|tax term|term type|long term short term|short term long term|ltcg or stcg|stcg or ltcg|category of gain)$/, 9]],
    fmvValue: [[/^(fair market value|fmv|fmv value|total fmv|fmv total|fmv amount|market value as on 31 01 2018|grandfathered value|value as on 31 01 2018|fmv as on 31 01 2018|fair market value as on 31 01 2018)$/, 10],
      [/fair market value|grandfathered value|\bfmv\b|market value (as )?on 31|value (as )?on 31( 01| 1| jan)/, 8]],
    fmvPrice: [[/^(fmv per unit|fmv per share|fmv price|fmv rate|fmv nav|grandfathered nav|nav as on 31 01 2018|price as on 31 01 2018|price on 31 01 2018|nav on 31 01 2018|31 01 2018 price|31 01 2018 nav|price on 31 jan 2018|nav on 31 jan 2018|highest price on 31 01 2018)$/, 10],
      [/(nav|price|rate|fmv)\w* (.* )?(31 01 2018|31 1 2018|31 jan 2018|31st jan 2018|jan 2018|31 jan)|grandfathered nav|fmv (per|price|rate|nav)|(31 01 2018|31 jan 2018) (.* )?(nav|price|rate)/, 8]],
    category: [[/^(asset class|asset type|asset category|category|scheme category|scheme type|fund type|fund category|instrument type|security type|product type|type of security|type of asset|sub category|scheme sub category|class|segment)$/, 7]],
    date: [[/^(trade date|date|transaction date|txn date|trxn date|order date|execution date|trade dt|deal date|contract date|date of transaction)$/, 10],
      [/^(settlement date|value date|order execution time|execution time|trade time)$/, 5]],
    side: [[/^(trade type|buy sell|buy or sell|buy and sell|b s|bs|side|transaction type|txn type|trxn type|trans type|tran type|action|buy sell indicator|b s indicator|trade side|order side|transaction nature|nature of transaction)$/, 10],
      [/^(type|order type|transaction|transaction description|description|desc|particulars|remarks)$/, 6]],
    price: [[/^(price|rate|trade price|traded price|trade rate|avg price|average price|nav|unit price|market rate|price per unit|price per share|execution price|net rate|net price|gross rate)$/, 10]],
    value: [[/^(value|trade value|amount|net amount|gross amount|total|total amount|consideration|net value|trade amount|transaction amount|gross value|total value|net total)$/, 9]]
  };
  var NOT = {
    name: /\b(amc|investor|holder|client|broker|folio|pan|exchange|code|date|qty|quantity|value|price)\b/,
    qty: /31|grandfather|bonus|balance|closing|opening|holding|value|price|amount/,
    buyValue: /unit|per|avg|average|rate|nav|price|indexed|index|31|grandfather|fmv|fair|date/,
    buyPrice: /31|grandfather|fmv|fair|indexed|total|value|amount|amt|date/,
    sellValue: /unit|per|avg|average|rate|nav|price|date/,
    sellPrice: /total|value|amount|amt|31|grandfather|date/,
    charges: /\bstt\b|securities transaction tax|transaction tax|profit|gain|\bp and l\b|pnl|date/,
    fmvValue: /per unit|per share|price|nav|rate|units/,
    fmvPrice: /value|total|amount|units/,
    buyDate: /time/, sellDate: /time/
  };
  // What each kind of file needs: [slot, label, required]. "m" is one row per sale, "t" one row per buy or sell.
  var SLOTS = {
    m: [["name", "Name or symbol"], ["isin", "ISIN"], ["qty", "Quantity or units"], ["buyDate", "Buy date", 1],
      ["buyValue", "Buy value (total)"], ["buyPrice", "Buy price (each)"], ["sellDate", "Sell date", 1],
      ["sellValue", "Sell value (total)"], ["sellPrice", "Sell price (each)"], ["charges", "Charges and brokerage"],
      ["term", "Short or long term"], ["fmvValue", "31 January 2018 value (total)"], ["fmvPrice", "31 January 2018 price (each)"],
      ["category", "Asset type or category"]],
    t: [["name", "Name or symbol"], ["isin", "ISIN"], ["date", "Trade date", 1], ["side", "Buy or sell", 1],
      ["qty", "Quantity or units", 1], ["price", "Price (each)"], ["value", "Trade value (total)"],
      ["charges", "Charges and brokerage"], ["category", "Asset type or category"]]
  };
  C.SLOTS = SLOTS;

  function scoreOf(slot, h) {
    if (!h || (NOT[slot] && NOT[slot].test(h))) return 0;
    var best = 0;
    SYN[slot].forEach(function (p) { if (p[1] > best && p[0].test(h)) best = p[1]; });
    return best;
  }
  // Buy or sell, from words brokers and registrars use.
  function side(s) {
    s = norm(s);
    if (!s) return "";
    if (/^(s|sell|sold|sale|r|red|redemption|redeem|redeemed|switch out|switchout|swp|stp out|systematic withdrawal|sell trade|repurchase|buyback|buy back|transfer out)\b/.test(s)) return "S";
    if (/^(b|buy|bought|p|purchase|purchased|buy trade|sip|systematic investment|switch in|switchin|stp in|new purchase|additional purchase|fresh purchase|ipo|allotment|bonus|rights|dividend reinvestment|reinvestment|subscription|transfer in)\b/.test(s)) return "B";
    return "";
  }
  // Short or long term from a column such as "Period of Holding": words, or a number of days.
  function termOf(s) {
    var t = norm(s);
    if (!t) return "";
    if (/intra|speculat/.test(t)) return "IN";
    if (/^(lt|ltcg|l|long|long term)\b|long/.test(t)) return "LT";
    if (/^(st|stcg|s|short|short term)\b|short/.test(t)) return "ST";
    var d = num(s);
    return d != null && d >= 0 && /^\s*[\d,.]+\s*(days?)?\s*$/i.test(String(s)) ? (d > 365 ? "LT" : "ST") : "";
  }
  function assign(head, slots, P) {
    var pairs = [], map = {}, usedC = {}, usedS = {};
    slots.forEach(function (s) { map[s[0]] = -1; });
    head.forEach(function (h, i) {
      slots.forEach(function (s) {
        if (s[0] === "charges") return;
        var sc = scoreOf(s[0], h);
        if (s[0] === "side" && sc && P && !sideCol(P, i)) sc = 0;
        if (sc) pairs.push([sc, i, s[0]]);
      });
    });
    pairs.sort(function (a, b) { return b[0] - a[0] || a[1] - b[1]; });
    pairs.forEach(function (p) { if (!usedC[p[1]] && !usedS[p[2]]) { usedC[p[1]] = usedS[p[2]] = 1; map[p[2]] = p[1]; } });
    // Charges: every column that looks like one, other than STT, which can't be deducted.
    var ch = [];
    head.forEach(function (h, i) { if (!usedC[i] && scoreOf("charges", h)) ch.push(i); });
    map.charges = ch.length > 1 ? "*" : ch.length ? ch[0] : -1;
    map._ch = ch;
    return map;
  }
  function sideCol(P, i) {
    var n = 0, ok = 0;
    for (var r = 0; r < P.data.length && n < 200; r++) {
      var v = P.data[r].c[i];
      if (v == null || !String(v).trim()) continue;
      n++; if (side(v)) ok++;
    }
    return n > 0 && ok / n >= 0.7;
  }

  // ------------------------------------------------------------------ reading a file
  var SUMMARY = /^(grand |sub ?)?total\b|^totals?$|^summary\b|^net (p and l|profit|total|gain)|^(overall|closing|opening) (balance|total)/;
  // Reads the text once: rows, the header row, which columns are dates written month first, and our best guess at
  // each column. The result is kept, so typing elsewhere on the page doesn't read the file again.
  var memo = { text: null, P: null };
  C.load = function (text) {
    if (text === memo.text && memo.P) return memo.P;
    var P = read(text);
    memo = { text: text, P: P };
    return P;
  };
  function read(text) {
    text = String(text == null ? "" : text);
    if (/^PK\u0003\u0004/.test(text)) return { err: "This looks like an Excel file. Open it in Excel or Google Sheets, save it as CSV, and choose that." };
    if (/^%PDF/.test(text)) return { err: "This is a PDF. Download the CSV or Excel version of the report from your broker or fund registrar instead." };
    if (/\u0000/.test(text.slice(0, 2000))) return { err: "This file isn’t text we can read. Save it as CSV (comma separated) and try again." };
    var T = csv(text), rows = T.rows;
    // The header: among the first 60 lines, the one with the most cells that look like column names we know.
    var hi = -1, best = 0;
    for (var i = 0; i < Math.min(rows.length, 60); i++) {
      var hits = 0, seen = {};
      rows[i].forEach(function (cell) {
        var h = norm(cell);
        if (!h || seen[h]) return;
        seen[h] = 1;
        if (Object.keys(SYN).some(function (s) { return scoreOf(s, h) >= 5; })) hits++;
      });
      if (hits > best) { best = hits; hi = i; }
    }
    var nonBlank = rows.filter(function (r) { return r.some(function (c) { return /\S/.test(c); }); }).length;
    if (!nonBlank) return { err: "The file is empty." };
    if (hi < 0 || best < 3) return { err: "We couldn’t find a row of column names, such as Symbol, Quantity, Buy date and Sell value. Check it’s a capital gains or profit and loss statement, or a tradebook, saved as CSV." };
    var head = rows[hi].map(function (c) { return String(c).trim(); }), nh = head.map(norm);
    var data = [], skipped = { blank: 0, summary: 0, header: 0, notes: 0 };
    for (var r = hi + 1; r < rows.length; r++) {
      var c = rows[r], filled = 0, same = 0, first = "";
      for (var k = 0; k < c.length; k++) {
        var x = String(c[k]).trim();
        if (!x) continue;
        filled++;
        if (!first) first = norm(x);
        if (k < nh.length && norm(x) === nh[k]) same++;
      }
      if (!filled) { skipped.blank++; continue; }
      if (same >= Math.max(2, filled / 2)) { skipped.header++; continue; }
      if (SUMMARY.test(first)) { skipped.summary++; continue; }
      if (filled < 3) { skipped.notes++; continue; }
      data.push({ c: c, line: r + 1 });
    }
    var P = { head: head, nh: nh, hi: hi, sep: T.sep, data: data, skipped: skipped, lines: rows.length,
      sig: nh.join("|") };
    // Dates written month first (04/25/2026) show themselves by a second number over 12 and no first one over 12.
    P.mdy = head.map(function (h, i) {
      var first = 0, second = 0;
      for (var j = 0; j < data.length && j < 500; j++) {
        var m = /^\s*(\d{1,2})[-\/.](\d{1,2})[-\/.]\d{2,4}/.exec(data[j].c[i] || "");
        if (m) { if (+m[1] > 12) first++; if (+m[2] > 12) second++; }
      }
      return second > 0 && first === 0;
    });
    var mm = assign(nh, SLOTS.m, P), tt = assign(nh, SLOTS.t, P);
    var matched = mm.sellDate >= 0 && (mm.sellValue >= 0 || mm.sellPrice >= 0) && (mm.buyValue >= 0 || mm.buyPrice >= 0);
    var trades = tt.side >= 0 && tt.date >= 0 && tt.qty >= 0 && (tt.price >= 0 || tt.value >= 0);
    P.det = { m: mm, t: tt, mode: !matched && trades ? "t" : "m" };
    P.stt = nh.some(function (h) { return STT.test(h); });
    return P;
  }

  // The columns a mapping still needs, as words for the person.
  C.missing = function (mode, map) {
    var need = [], has = function (k) { return map[k] != null && map[k] !== -1 && map[k] !== ""; };
    if (mode === "t") {
      if (!has("date")) need.push("the trade date");
      if (!has("side")) need.push("buy or sell");
      if (!has("qty")) need.push("the quantity");
      if (!has("price") && !has("value")) need.push("the price or trade value");
    } else {
      if (!has("sellDate")) need.push("the sell date");
      if (!has("sellValue") && !(has("sellPrice") && has("qty"))) need.push("the sell value");
      if (!has("buyValue") && !(has("buyPrice") && has("qty"))) need.push("the buy value");
      if (!has("buyDate") && !has("term")) need.push("the buy date");
    }
    return need;
  };

  var cell = function (c, i) { return i == null || i < 0 || i === "" || i === "*" ? "" : String(c[i] == null ? "" : c[i]).trim(); };
  function chargesOf(c, map) {
    var cols = map.charges === "*" ? map._ch || [] : map.charges >= 0 && map.charges !== "" ? [+map.charges] : [], t = 0;
    cols.forEach(function (i) { var x = num(c[i]); if (x) t += Math.abs(x); });
    return t;
  }
  var isinOf = function (s) { s = String(s || "").toUpperCase().replace(/\s/g, ""); return /^[A-Z]{2}[A-Z0-9]{9}\d$/.test(s) ? s : ""; };
  var keyOf = function (isin, nm) { return isin || String(nm || "").toUpperCase().replace(/\s+/g, " ").trim(); };

  // One row per sale, with its buy (a tax P&L or a capital gains statement).
  function buildMatched(P, map) {
    var rows = [], bad = [];
    var dmy = function (i) { return i >= 0 && P.mdy[i]; };
    P.data.forEach(function (r) {
      var c = r.c, nm = cell(c, map.name), isin = isinOf(cell(c, map.isin));
      var q = num(cell(c, map.qty));
      q = q == null ? null : Math.abs(q);
      var sdT = cell(c, map.sellDate), bdT = cell(c, map.buyDate);
      var sd = date(sdT, dmy(map.sellDate)), bd = date(bdT, dmy(map.buyDate));
      var sv = num(cell(c, map.sellValue));
      if (sv == null && q) { var sp = num(cell(c, map.sellPrice)); if (sp != null) sv = Math.abs(sp) * q; }
      var bv = num(cell(c, map.buyValue));
      if (bv == null && q) { var bp = num(cell(c, map.buyPrice)); if (bp != null) bv = Math.abs(bp) * q; }
      var fv = num(cell(c, map.fmvValue));
      if (!(fv > 0) && q) { var fp = num(cell(c, map.fmvPrice)); fv = fp > 0 ? fp * q : null; }
      var why = sd == null ? (sdT ? "the sell date “" + sdT.slice(0, 20) + "” isn’t a date we can read" : "no sell date")
        : sv == null ? "no sell value" : q === 0 ? "a quantity of zero"
        : bv != null && bv < 0 ? "a negative buy value" : bd != null && sd < bd ? "a sell date before the buy date" : "";
      if (why) {
        if (sv == null && sd == null && !nm) return;
        bad.push({ line: r.line, nm: nm, why: why });
        return;
      }
      rows.push({ id: "r" + r.line, line: r.line, nm: nm, isin: isin, k: keyOf(isin, nm), q: q, bd: bd, sd: sd,
        bdT: bd == null ? bdT : "", bv: bv == null ? null : Math.abs(bv), sv: Math.abs(sv), ch: chargesOf(c, map),
        fv: fv > 0 ? Math.abs(fv) : null, term: termOf(cell(c, map.term)), cat: cell(c, map.category) });
    });
    return { rows: rows, bad: bad };
  }

  // One row per buy or sell (a tradebook or a fund transaction statement): sales are matched to the earliest buys
  // still held, first in, first out. With intra, a day's buys and sells of the same share are first netted
  // against each other as intraday trades, as brokers do; only the rest is delivery.
  function buildTrades(P, map, intra) {
    var tr = [], bad = [], names = {};
    P.data.forEach(function (r, i) {
      var c = r.c, nm = cell(c, map.name), isin = isinOf(cell(c, map.isin)), sd = side(cell(c, map.side));
      var dT = cell(c, map.date), d = date(dT, map.date >= 0 && P.mdy[map.date]);
      var q = Math.abs(num(cell(c, map.qty)) || 0), pr = num(cell(c, map.price)), vl = num(cell(c, map.value));
      var v = vl != null ? Math.abs(vl) : pr != null ? Math.abs(pr) * q : null;
      var why = !sd ? "“" + cell(c, map.side).slice(0, 20) + "” isn’t buy or sell" : d == null ? "no trade date we can read"
        : !(q > 0) ? "no quantity" : v == null ? "no price or value" : "";
      if (why) { if (sd || d != null) bad.push({ line: r.line, nm: nm, why: why }); return; }
      var k = keyOf(isin, nm);
      if (!names[k] && nm) names[k] = nm;
      tr.push({ k: k, isin: isin, d: d, s: sd, q: q, v: v, ch: chargesOf(c, map), line: r.line, i: i });
    });
    tr.sort(function (a, b) { return a.k < b.k ? -1 : a.k > b.k ? 1 : a.d - b.d || a.i - b.i; });
    var rows = [], sum = function (a, f) { var t = 0; a.forEach(function (x) { t += x[f]; }); return t; };
    for (var i = 0; i < tr.length;) {
      var k = tr[i].k, isin = tr[i].isin, nm = names[k] || k, lots = [], j = i;
      while (j < tr.length && tr[j].k === k) j++;
      var sell = function (q, vu, cu, d, line) {
        var n = 0;
        while (q > EPS && lots.length) {
          var L = lots[0], take = Math.min(q, L.q);
          rows.push({ id: "t" + line + "." + n++, line: line, nm: nm, isin: isin, k: k, q: take, bd: L.d, sd: d, bv: take * L.vu,
            sv: take * vu, ch: take * (L.cu + cu), fv: null, term: "", cat: "", from: L.line });
          L.q -= take; q -= take;
          if (L.q <= EPS) lots.shift();
        }
        if (q > EPS) rows.push({ id: "t" + line + "." + n, line: line, nm: nm, isin: isin, k: k, q: q, bd: null, sd: d, bv: null,
          sv: q * vu, ch: q * cu, fv: null, term: "", cat: "" });
      };
      for (var a = i; a < j;) {
        var b = a, buys = [], sells = [];
        while (b < j && tr[b].d === tr[a].d) { (tr[b].s === "B" ? buys : sells).push(tr[b]); b++; }
        var bq = sum(buys, "q"), sq = sum(sells, "q"), d = tr[a].d;
        if (intra && bq > EPS && sq > EPS) {
          var iq = Math.min(bq, sq), bvu = sum(buys, "v") / bq, bcu = sum(buys, "ch") / bq, svu = sum(sells, "v") / sq, scu = sum(sells, "ch") / sq;
          rows.push({ id: "t" + sells[0].line + ".d", line: sells[0].line, nm: nm, isin: isin, k: k, q: iq, bd: d, sd: d, bv: iq * bvu,
            sv: iq * svu, ch: iq * (bcu + scu), fv: null, term: "", cat: "", day: true });
          if (bq - iq > EPS) lots.push({ d: d, q: bq - iq, vu: bvu, cu: bcu, line: buys[0].line });
          if (sq - iq > EPS) sell(sq - iq, svu, scu, d, sells[0].line);
        } else {
          buys.forEach(function (t) { lots.push({ d: t.d, q: t.q, vu: t.v / t.q, cu: t.ch / t.q, line: t.line }); });
          sells.forEach(function (t) { sell(t.q, t.v / t.q, t.ch / t.q, t.d, t.line); });
        }
        a = b;
      }
      i = j;
    }
    rows.sort(function (a, b) { return a.sd - b.sd || a.line - b.line; });
    return { rows: rows, bad: bad, trades: tr.length };
  }

  var bmemo = { key: null, P: null, B: null };
  C.build = function (P, mode, map, intra) {
    var key = mode + "|" + JSON.stringify(map) + "|" + !!intra;
    if (bmemo.P === P && bmemo.key === key) return bmemo.B;
    var B = mode === "t" ? buildTrades(P, map, intra) : buildMatched(P, map);
    bmemo = { key: key, P: P, B: B };
    return B;
  };

  // ------------------------------------------------------------------ what each row is
  var TYPES = {
    eq: "Shares and equity funds", debt: "Debt fund", othL: "Other, listed", othU: "Other, unlisted",
    slab: "Always slab rate", intra: "Intraday", fo: "F&O", skip: "Leave out"
  };
  C.TYPES = TYPES;
  var ETF = /\b(etf|bees|exchange traded)\b|(bees|etf|iete?f)$/i;
  var FUNDISH = /\b(fund|plan|scheme|growth|idcw|direct|regular|dividend option|fof)\b/i;
  var FO = function (n) {
    var u = String(n || "").toUpperCase().trim();
    return /\b(FUTIDX|FUTSTK|OPTIDX|OPTSTK|FUTCUR|OPTCUR|FUTCOM|OPTFUT)\b/.test(u) ||
      (/^[A-Z0-9&_.-]+$/.test(u) && /\d/.test(u) && /(FUT|CE|PE)$/.test(u) && /\d{2}[A-Z]{3}|\d{5}/.test(u)) ||
      (/\d/.test(u) && /\s(FUT|CE|PE)$/.test(u));
  };
  var K_EQ1 = /\b(equity savings|arbitrage|balanced advantage|dynamic asset allocation|aggressive hybrid|equity hybrid|equity (and|&) debt|hybrid equity)\b/i;
  var K_DEBT = /\b(liquid|overnight|money market|gilt|g[- ]?secs?|gsec|sdl|t ?bills?|treasury|debt|bonds?|corporate bond|psu debt|credit risk|dynamic bond|duration|ultra short|floater|floating rate|fixed maturity|fmp|target maturity|income|savings fund|conservative hybrid|regular savings|crisil ibx|ibx|interval fund|banking (and|&) psu|accrual)\b/i;
  var K_OTH = /\b(gold|silver|international|global|overseas|world|nasdaq|s ?(&|and) ?p 500|hang ?seng|china|japan|taiwan|europe|us equity|us bluechip|u\.?s\.? (equity|opportunit|bluechip|specific)|emerging markets?|fund of funds?|fof|commodit(y|ies)|precious|multi asset|sovereign gold|sgb)\b/i;
  var K_EQ = /\b(equity|elss|tax ?saver|flexi ?cap|large ?cap|mid ?cap|small ?cap|multi ?cap|large (and|&) mid|focused|blue ?chip|value|contra|dividend yield|index|nifty|sensex|bse|infrastructure|pharma|healthcare|technology|consumption|banking (and|&) financial|financial services|psu|mnc|esg|momentum|quality|top \d+|opportunities|bharat 22|cpse|ltd|limited|industries)\b/i;
  var SYM_OTH = /GOLD|SILV|MON100|MONQ50|MAFANG|MASPTOP|HNGSNG|MAHKTECH|NASDAQ|HANGSENG|MOSP500|SGB/;
  var SYM_DEBT = /LIQUID|GILT|BOND|SDL|GSEC|EBBETF|LTGILT|CASHIETF|MONEY/;

  // A listed company's debenture or bond by its name: an NCD, a debenture, or "8.25% ... Bond 2029" (a coupon, not a fund).
  var K_NCD = /\b(ncds?|nccds?|debentures?|secured bonds?|unsecured bonds?|tax[- ]free bonds?|perpetual bonds?|zero coupon bonds?)\b/i;
  var K_MLD = /\b(mlds?|market[- ]linked)\b/i;
  var K_BT = /\b(reit|invit|real estate investment trust|infrastructure investment trust)\b/i;
  // A first guess from the ISIN's structure, then the category column and the name; the person can change any row.
  // An Indian ISIN is IN + issuer kind (E a company, F a mutual fund, 0-9 the government) + 4 issuer characters +
  // 2 security-type digits (01 equity shares, 07/08 debentures and bonds) + a serial and a check digit.
  function auto(x) {
    var n = String(x.nm || ""), cat = norm(x.cat), etf = ETF.test(n), isin = x.isin || "", st = isin.slice(7, 9);
    if (FO(n) || /^(fo|nfo|f and o|fno|derivatives?|futures?|options?|bfo|cds|mcx)$/.test(cat)) return { t: "fo", why: "Looks like a futures or options contract" };
    if (/^INE/.test(isin)) {
      if (st === "01") return { t: "eq", why: "Its ISIN is a listed company’s share" };
      if (st === "07" || st === "08") return K_MLD.test(n) ? { t: "slab", why: "A market-linked debenture: slab rate however long it is held" }
        : { t: "othL", why: "Its ISIN is a company’s debenture or bond: taken as listed (if it isn’t, or it is market-linked, choose “Always slab rate”)" };
    }
    if (/^IN[0-9]/.test(isin)) return { t: "othL", why: "Its ISIN is a government security" };
    var fund = /^INF/.test(isin);
    if (cat) {
      if (/\b(equity|elss|index|arbitrage)\b/.test(cat) && !/\bdebt\b/.test(cat)) return { t: "eq", why: "Category says “" + x.cat.slice(0, 30) + "”" };
      if (/\b(debt|liquid|income|gilt|money market|fixed income|bond|cash|overnight)\b/.test(cat)) return { t: "debt", l: etf, why: "Category says “" + x.cat.slice(0, 30) + "”" };
      if (/\b(gold|silver|commodit|international|global|overseas|fof|fund of funds)\b/.test(cat)) return { t: etf ? "othL" : "othU", why: "Category says “" + x.cat.slice(0, 30) + "”" };
    }
    var sym = /^[A-Za-z0-9&_.\-]{1,25}$/.test(n.trim()) && !/\s/.test(n.trim());
    if (sym) {
      var u = n.toUpperCase();
      if (SYM_OTH.test(u)) return { t: "othL", why: "Looks like a gold, silver or overseas ETF" };
      if (SYM_DEBT.test(u)) return { t: "debt", l: true, why: "Looks like a debt or liquid ETF" };
      return { t: "eq", why: /BEES$|ETF$/.test(u) ? "Looks like an equity ETF" : "Looks like a share’s symbol" };
    }
    if (K_BT.test(n) && !fund) return { t: "eq", why: "Units of a listed REIT or InvIT, by its name (“" + K_BT.exec(n)[0] + "”)" };
    if (!fund && !etf && !FUNDISH.test(n) && !/\bsgb|sovereign gold\b/i.test(n)) {
      if (K_MLD.test(n)) return { t: "slab", why: "A market-linked debenture, by its name: slab rate however long it is held" };
      if (K_NCD.test(n) || (/\d\s?%/.test(n) && /\bbonds?\b/i.test(n) && /\b(19|20)\d\d\b/.test(n)))
        return { t: "othL", why: "A company’s debenture or bond, by its name: taken as listed (if it isn’t, choose “Always slab rate”)" };
    }
    if (K_EQ1.test(n)) return { t: "eq", why: "An equity-oriented hybrid or arbitrage fund, by its name" };
    if (/\b(gold|silver|sovereign gold|sgb)\b/i.test(n)) { var gw = /\b(gold|silver|sovereign gold|sgb)\b/i.exec(n)[0]; return { t: etf || /\bsgb|sovereign gold\b/i.test(n) ? "othL" : "othU", why: "By its name (“" + gw + "”)" }; }
    if (K_DEBT.test(n)) return { t: "debt", l: etf, why: "A debt fund, by its name (“" + K_DEBT.exec(n)[0] + "”)" };
    if (K_OTH.test(n)) {
      var w = K_OTH.exec(n)[0];
      return { t: etf || /\bsgb|sovereign gold\b/i.test(n) ? "othL" : "othU", why: (/multi asset/i.test(w) ? "A multi-asset fund: check its equity share" : "By its name (“" + w + "”)") };
    }
    if (K_EQ.test(n)) return { t: "eq", why: "By its name (“" + K_EQ.exec(n)[0] + "”)" };
    return { t: "eq", guess: true, why: "We couldn’t tell: treated as shares or an equity fund. Check it" };
  }
  C.auto = function (nm, isin, cat) { return auto({ nm: nm, isin: isinOf(isin), cat: cat || "" }); };
  // Traded on an exchange (so a same-day sale is intraday): shares and ETFs, not fund units from a fund house.
  var exch = function (x) { return /^INF/.test(x.isin) ? ETF.test(x.nm) : !(FUNDISH.test(x.nm) && !ETF.test(x.nm)); };

  // ------------------------------------------------------------------ the year's figures
  var YEARS = {
    "2026-27": { from: day(2026, 4, 1), to: day(2027, 3, 31), y: 2026 },
    "2025-26": { from: day(2025, 4, 1), to: day(2026, 3, 31), y: 2025 }
  };
  C.YEARS = YEARS;
  var GF = day(2018, 2, 1), D23 = day(2023, 4, 1);
  var BK = ["st20", "lt125", "lt112", "stslab", "st76", "intra", "fo"];
  C.BK = BK;
  // Quarters for the return's table of when gains arose (and advance-tax interest): to 15 June, 15 September,
  // 15 December, 15 March, and the rest of March.
  function quarter(d, Y) {
    var ends = [[6, 15], [9, 15], [12, 15], [3, 15]];
    for (var i = 0; i < 4; i++) {
      var e = day(i < 3 ? Y.y : Y.y + 1, ends[i][0], ends[i][1]);
      if (d <= e) return i;
    }
    return 4;
  }
  // A short, stable id for a holding, for its 31 January 2018 price field.
  C.fid = function (x) {
    if (x.isin) return x.isin;
    var h = 2166136261, s = String(x.k || x.nm || "");
    for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); }
    return "N" + (h >>> 0).toString(36).toUpperCase();
  };

  // o: { year, intra, def ("auto" or a type), ovr {row id: type}, fmv {fid: price on 31 January 2018} }
  C.analyse = function (rows, o) {
    o = o || {};
    var Y = YEARS[o.year] || YEARS["2026-27"], ovr = o.ovr || {}, fmv = o.fmv || {}, def = TYPES[o.def] ? o.def : "auto";
    var b = {}, q = {}, out = [], need = {}, cnt = { year: 0, nobuy: 0, skip: 0, fo: 0, fmv: 0, guess: 0, term: 0, nodate: 0, dates: 0, used: 0 };
    var nobuyV = 0;
    BK.forEach(function (k) { b[k] = { g: 0, l: 0, n: 0, c: 0, sv: 0, cost: 0 }; q[k] = [0, 0, 0, 0, 0]; });
    rows.forEach(function (x) {
      var a = x._a || (x._a = auto(x)), ov = TYPES[ovr[x.id]] ? ovr[x.id] : "";
      var t = ov || (def !== "auto" ? def : a.t), why = ov ? "You chose this" : def !== "auto" ? "Your choice for every row" : a.why;
      var r = { x: x, t: t, why: why, src: ov ? "row" : def !== "auto" ? "def" : "auto", guess: !ov && def === "auto" && !!a.guess,
        bk: "", lt: false, m: 0, held: x.bd != null ? x.sd - x.bd : null, cost: null, gain: null, gf: false, fmv: null, ex: "", flag: "" };
      out.push(r);
      if (!ov && o.intra && x.bd != null && x.bd === x.sd && (t === "eq" || t === "othL") && exch(x)) {
        t = r.t = "intra"; r.why = x.day ? "Bought and sold the same day, netted as intraday" : "Bought and sold the same day";
      }
      if (x.sd < Y.from || x.sd > Y.to) { r.ex = "year"; cnt.year++; return; }
      if (t === "skip") { r.ex = "skip"; cnt.skip++; return; }
      if (x.bv == null) { r.ex = "nobuy"; cnt.nobuy++; nobuyV += x.sv; return; }
      if (x.bd != null && x.sd < x.bd && t !== "intra" && t !== "fo") { r.ex = "dates"; cnt.dates++; return; }
      var listed = t === "eq" || t === "othL" || (t === "debt" && (a.l || ETF.test(x.nm)));
      var M = listed ? 12 : 24, lt;
      if (x.bd != null) lt = x.sd > plusMonths(x.bd, M);
      else { lt = x.term === "LT"; r.flag = "nodate"; cnt.nodate++; }
      r.lt = lt; r.m = M;
      var bk = t === "intra" ? "intra" : t === "fo" ? "fo" : t === "slab" ? "st76"
        : t === "eq" ? (lt ? "lt125" : "st20")
        : t === "debt" && x.bd != null && x.bd >= D23 ? "st76"
        : lt ? "lt112" : "stslab";
      r.bk = bk;
      var cost = x.bv;
      if (bk === "lt125" && x.bd != null && x.bd < GF) {
        r.gf = true;
        var f = x.fv, id = C.fid(x), per = +fmv[id] || 0;
        if (f == null && per > 0 && x.q) f = per * x.q;
        if (x.fv == null) need[id] = need[id] || { id: id, nm: x.nm || x.k, isin: x.isin, q: 0, n: 0, given: per > 0 };
        if (x.fv == null) { need[id].q += x.q || 0; need[id].n++; }
        if (f == null) { r.flag = r.flag || "fmv"; cnt.fmv++; }
        else { r.fmv = f; cost = Math.max(x.bv, Math.min(f, x.sv)); }
      }
      r.cost = cost;
      r.gain = x.sv - cost - x.ch;
      if (x.term && x.bd != null && t !== "intra" && t !== "fo" && (x.term === "LT") !== (bk === "lt125" || bk === "lt112") &&
        (x.term === "LT" || x.term === "ST")) { r.flag = r.flag || "term"; cnt.term++; }
      if (r.guess) cnt.guess++;
      if (bk === "fo") cnt.fo++;
      cnt.used++;
      var B = b[bk];
      B.c++; B.sv += x.sv; B.cost += cost + x.ch;
      if (r.gain >= 0) B.g += r.gain; else B.l -= r.gain;
      B.n += r.gain;
      q[bk][quarter(x.sd, Y)] += r.gain;
    });
    return { rows: out, b: b, q: q, cnt: cnt, need: Object.keys(need).map(function (k) { return need[k]; }), nobuyV: nobuyV, year: o.year in YEARS ? o.year : "2026-27" };
  };

  // ------------------------------------------------------------------ setting off losses, and the tax
  var ST = ["st20", "stslab", "st76"], LT = ["lt125", "lt112"];
  function perms(a) {
    if (a.length < 2) return [a.slice()];
    var out = [];
    a.forEach(function (x, i) { perms(a.slice(0, i).concat(a.slice(i + 1))).forEach(function (p) { out.push([x].concat(p)); }); });
    return out;
  }
  var ST_ORDERS = perms(["st20", "slab", "lt112", "lt125"]), LT_ORDERS = [["lt112", "lt125"], ["lt125", "lt112"]];
  // b: the buckets from analyse. inc: { regime, year, age, resident, salary, other, ded }. bf: losses brought forward
  // from earlier years { st, lt, sp }. Long-term losses go first, as they can only reduce long-term gains; then every
  // order for short-term losses is tried and the one with the least tax is kept.
  C.settle = function (b, inc, bf) {
    inc = inc || {}; bf = bf || {};
    var net = {}, pos = {}, stL = 0, ltL = 0;
    BK.forEach(function (k) { net[k] = Math.round(b[k].n); });
    ST.forEach(function (k) { if (net[k] < 0) stL -= net[k]; pos[k] = Math.max(0, net[k]); });
    LT.forEach(function (k) { if (net[k] < 0) ltL -= net[k]; pos[k] = Math.max(0, net[k]); });
    var bST = Math.max(0, Math.round(bf.st || 0)), bLT = Math.max(0, Math.round(bf.lt || 0)), bSP = Math.max(0, Math.round(bf.sp || 0));
    // Intraday: a profit absorbs speculation losses brought forward, and nothing else; a loss only carries forward.
    var sp = net.intra, spUsed = sp > 0 ? Math.min(sp, bSP) : 0, spTax = Math.max(0, sp - spUsed);
    var base = { regime: inc.regime === "old" ? "old" : "new", year: inc.year, age: inc.age, resident: inc.resident !== false,
      salary: inc.salary || 0, other: inc.other || 0, ded: inc.ded || 0 };
    var none = TB.tax.compute(base);
    var tryOne = function (lo, so) {
      var left = {}, log = [], pL = ltL + bLT, pS = stL + bST;
      Object.keys(pos).forEach(function (k) { left[k] = pos[k]; });
      lo.forEach(function (k) { var u = Math.min(pL, left[k]); if (u > 0) { left[k] -= u; pL -= u; log.push(["lt", k, u]); } });
      so.forEach(function (k) {
        (k === "slab" ? ["stslab", "st76"] : [k]).forEach(function (kk) {
          var u = Math.min(pS, left[kk]); if (u > 0) { left[kk] -= u; pS -= u; log.push(["st", kk, u]); }
        });
      });
      var t = TB.tax.compute(Object.assign({}, base, { other: base.other + left.stslab + left.st76 + spTax,
        stcg111a: left.st20, ltcg112a: left.lt125, ltcg112: left.lt112 }));
      return { t: t, left: left, log: log, pL: pL, pS: pS };
    };
    var best = null;
    if (!(stL + bST) && !(ltL + bLT)) best = tryOne([], []);
    else LT_ORDERS.forEach(function (lo) {
      ST_ORDERS.forEach(function (so) { var r = tryOne(lo, so); if (!best || r.t.total < best.t.total - 0.5) best = r; });
    });
    var usedL = ltL + bLT - best.pL, usedS = stL + bST - best.pS;
    var curL = Math.min(ltL, usedL), curS = Math.min(stL, usedS);
    return {
      net: net, pos: pos, stLoss: stL, ltLoss: ltL, left: best.left, log: best.log, tax: best.t, none: none,
      onGains: best.t.total - none.total,
      used: { lt: usedL, st: usedS, ltCur: curL, ltBf: usedL - curL, stCur: curS, stBf: usedS - curS, sp: spUsed },
      cf: { st: stL - curS, stBf: bST - (usedS - curS), lt: ltL - curL, ltBf: bLT - (usedL - curL), sp: (sp < 0 ? -sp : 0), spBf: bSP - spUsed },
      spTax: spTax, exempt: Math.min(best.left.lt125, TB.tax.L.ltcgExempt)
    };
  };

  // ------------------------------------------------------------------ a made-up sample
  C.sample = function () {
    return [
      "Capital gains report,,,,,,,,,,,",
      "Client,Sample Investor (made-up data),,,,,,,,,,",
      "Period,01-04-2026 to 31-03-2027,,,,,,,,,,",
      ",,,,,,,,,,,",
      "Scrip Name,ISIN,Qty,Buy Date,Buy Rate,Buy Value,Sell Date,Sell Rate,Sell Value,Charges,Term,FMV on 31-Jan-2018 (per share)",
      "Kaveri Cement Ltd,INEK12A01013,120,12-Jan-2017,410.50,\"49,260.00\",18-Jun-2026,\"1,185.00\",\"1,42,200.00\",160.00,Long Term,655.25",
      "Sahyadri Bank Ltd,INES47B01026,200,03-Mar-2025,\"1,520.00\",\"3,04,000.00\",22-Jul-2026,\"1,705.40\",\"3,41,080.00\",310.00,Long Term,",
      "Malabar Spices Ltd,INEM88C01017,500,14-Nov-2025,236.80,\"1,18,400.00\",02-Sep-2026,301.15,\"1,50,575.00\",145.00,Short Term,",
      "Deccan Motors Ltd,INED19D01011,75,10-Jun-2026,\"2,840.00\",\"2,13,000.00\",21-Oct-2026,\"2,012.60\",\"1,50,945.00\",210.00,Short Term,",
      "Konkan Logistics Ltd,INEK05E01019,300,05-Feb-2024,912.00,\"2,73,600.00\",11-Nov-2026,845.30,\"2,53,590.00\",260.00,Long Term,",
      "Tapti Pharma Ltd,INET33F01018,60,21-Sep-2016,540.00,\"32,400.00\",04-Dec-2026,\"1,610.00\",\"96,600.00\",95.00,Long Term,",
      "Narmada Chemicals Ltd,INEN21G01014,100,15-Jul-2026,655.00,\"65,500.00\",15-Jul-2026,662.40,\"66,240.00\",70.00,Intraday,",
      "Kaveri Cement Ltd,INEK12A01013,50,09-Sep-2026,\"1,201.00\",\"60,050.00\",09-Sep-2026,\"1,194.20\",\"59,710.00\",60.00,Intraday,",
      "Sample Flexi Cap Fund - Direct Plan - Growth,INF0XA101AB2,1000.000,08-Aug-2023,85.40,\"85,400.00\",14-May-2026,142.85,\"1,42,850.00\",0.00,Long Term,",
      "Sample Corporate Bond Fund - Direct Plan - Growth,INF0XA103CB8,2500.000,20-Jan-2022,31.20,\"78,000.00\",25-Aug-2026,39.86,\"99,650.00\",0.00,Long Term,",
      "Sample Liquid Fund - Direct Plan - Growth,INF0XA104LQ1,40.000,02-Jan-2026,\"2,610.00\",\"1,04,400.00\",30-Sep-2026,\"2,705.50\",\"1,08,220.00\",0.00,Short Term,",
      "Sample Gold ETF,INF0XA102GD5,1000,11-Apr-2025,72.10,\"72,100.00\",16-Jun-2026,101.35,\"1,01,350.00\",40.00,Long Term,",
      "Sample US Equity Fund of Funds - Direct Plan - Growth,INF0XA105US3,3000.000,05-Sep-2025,21.50,\"64,500.00\",12-Jan-2027,24.10,\"72,300.00\",0.00,Short Term,",
      ",,,,,,,,,,,",
      "Total,,,,,,,,,\"1,350.00\",,"
    ].join("\r\n") + "\r\n";
  };

  C.date = date; C.num = num; C.csv = csv; C.sniff = sniff; C.norm = norm; C.side = side; C.termOf = termOf;
  C.iso = iso; C.nice = nice; C.plusMonths = plusMonths; C.day = day;
  // Everything in one go, for tests: text -> rows, buckets, set-off and tax.
  C.run = function (text, o) {
    o = o || {};
    var P = C.load(text);
    if (P.err) return { err: P.err };
    var mode = o.mode || P.det.mode, map = o.map ? Object.assign({}, P.det[mode], o.map) : P.det[mode];
    var need = C.missing(mode, map);
    if (need.length) return { err: "missing " + need.join(", "), P: P, mode: mode, map: map };
    var B = C.build(P, mode, map, o.intra !== false);
    var A = C.analyse(B.rows, { year: o.year, intra: o.intra !== false, def: o.def, ovr: o.ovr, fmv: o.fmv });
    A.P = P; A.B = B; A.mode = mode; A.map = map;
    A.S = C.settle(A.b, Object.assign({ year: A.year }, o.inc || {}), o.bf);
    return A;
  };
})();
