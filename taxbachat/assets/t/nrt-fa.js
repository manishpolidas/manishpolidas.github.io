/* Schedule FA helper: whether you must report foreign assets, which table each goes in (the tables of the 2025-26
   return, AY 2026-27, for the calendar year ending 31 December), the Black Money Act's ₹20 lakh line for assets other
   than property, and a worksheet with each table's own columns as CSV. */
(function () {
  var TB = window.TB, T = TB.T, N = TB.nrt;
  // kind: [table, what it is, counts towards the ₹20 lakh line]
  var K = {
    bank: ["A1", "Bank account", true], cust: ["A2", "Custodial account", true], eq: ["A3", "Shares or debt", true],
    ins: ["A4", "Cash-value insurance", true], fin: ["B", "Financial interest", true], prop: ["C", "Property", false],
    oth: ["D", "Other asset", true], sign: ["E", "Signing authority", false], trust: ["F", "Trust", true],
    inc: ["G", "Other income", false]
  };
  var ORDER = ["A1", "A2", "A3", "A4", "B", "C", "D", "E", "F", "G"];
  var NAMES = { A1: "Foreign depository (bank) accounts", A2: "Foreign custodial accounts",
    A3: "Foreign equity and debt interest", A4: "Cash-value insurance or annuity contracts",
    B: "Financial interest in any entity", C: "Immovable property", D: "Any other capital asset",
    E: "Accounts with signing authority", F: "Trusts outside India", G: "Other income from outside India" };
  // The columns of each table in the 2025-26 return, after the serial number.
  var COLS = {
    A1: ["Country name", "Country code", "Name of financial institution", "Address of financial institution", "ZIP code",
      "Account number", "Status", "Account opening date", "Peak balance during the period", "Closing balance",
      "Gross interest paid/credited to the account during the period"],
    A2: ["Country name", "Country code", "Name of financial institution", "Address of financial institution", "ZIP code",
      "Account number", "Status", "Account opening date", "Peak balance during the period", "Closing balance",
      "Gross amount paid/credited to the account during the period", "Nature of the amount"],
    A3: ["Country name", "Country code", "Name of entity", "Address of entity", "ZIP code", "Nature of entity",
      "Date of acquiring the interest", "Initial value of the investment", "Peak value of investment during the period",
      "Closing value", "Total gross amount paid/credited with respect to the holding during the period",
      "Total gross proceeds from sale or redemption of investment during the period"],
    A4: ["Country name", "Country code", "Name of financial institution in which insurance contract held",
      "Address of financial institution", "ZIP code", "Date of contract", "The cash value or surrender value of the contract",
      "Total gross amount paid/credited with respect to the contract during the period"],
    B: ["Country name and code", "ZIP code", "Nature of entity", "Name and address of the entity",
      "Nature of interest (direct, beneficial owner, beneficiary)", "Date since held", "Total investment (at cost)",
      "Income accrued from such interest", "Nature of income", "Income taxable and offered in this return: amount",
      "Schedule where offered", "Item number of schedule"],
    C: ["Country name and code", "ZIP code", "Address of the property", "Ownership (direct, beneficial owner, beneficiary)",
      "Date of acquisition", "Total investment (at cost)", "Income derived from the property", "Nature of income",
      "Income taxable and offered in this return: amount", "Schedule where offered", "Item number of schedule"],
    D: ["Country name and code", "ZIP code", "Nature of asset", "Ownership (direct, beneficial owner, beneficiary)",
      "Date of acquisition", "Total investment (at cost)", "Income derived from the asset", "Nature of income",
      "Income taxable and offered in this return: amount", "Schedule where offered", "Item number of schedule"],
    E: ["Name of the institution in which the account is held", "Address of the institution", "Country name and code",
      "ZIP code", "Name of the account holder", "Account number", "Peak balance/investment during the year",
      "Whether income accrued is taxable in your hands", "If yes, income accrued in the account",
      "Income offered in this return: amount", "Schedule where offered", "Item number of schedule"],
    F: ["Country name and code", "ZIP code", "Name and address of the trust", "Name and address of trustees",
      "Name and address of settlor", "Name and address of beneficiaries", "Date since position held",
      "Whether income derived is taxable in your hands", "If yes, income derived from the trust",
      "Income offered in this return: amount", "Schedule where offered", "Item number of schedule"],
    G: ["Country name and code", "ZIP code", "Name and address of the person from whom derived", "Income derived",
      "Nature of income", "Whether taxable in your hands", "Income offered in this return: amount",
      "Schedule where offered", "Item number of schedule"]
  };
  var LINE = 2e6;

  // One worksheet row in the table's own column order; blanks are for you to fill in.
  function sheetRow(tb, a) {
    var c = a.ctry, n = a.nm, inc = a.inc || "", b = "";
    switch (tb) {
      case "A1": return [c, b, n, b, b, b, "Owner", b, a.pk, a.cl, inc];
      case "A2": return [c, b, n, b, b, b, "Owner", b, a.pk, a.cl, inc + (a.sp ? (inc ? " + " : "") + a.sp : "") || "", b];
      case "A3": return [c, b, n, b, b, b, b, a.cost || "", a.pk, a.cl, inc, a.sp || ""];
      case "A4": return [c, b, n, b, b, b, a.cl || a.pk, inc];
      case "B": return [c, b, b, n, "Direct", b, a.cost || "", inc, b, b, b, b];
      case "C": return [c, b, n, "Direct", b, a.cost || "", inc, inc ? "Rent" : b, b, b, b];
      case "D": return [c, b, n, "Direct", b, a.cost || "", inc, b, b, b, b];
      case "E": return [n, b, c, b, b, b, a.pk, b, b, b, b, b];
      case "F": return [c, b, n, b, b, b, b, b, inc || "", b, b, b];
      default: return [c, b, n, inc, b, b, b, b, b];
    }
  }

  function calc(v) {
    var st = v.st === "rnor" || v.st === "nr" ? v.st : "ror";
    var cy = v.cy === "2025" ? 2025 : 2026, ret = cy === 2025 ? "2025-26" : "2026-27";
    var items = N.rows(v, ["k", "ctry", "nm", "cost", "pk", "cl", "inc", "sp"]).map(function (r) {
      var k = K[r.k] ? r.k : "bank";
      var a = { i: r._i, k: k, tb: K[k][0], ctry: N.txt(r.ctry), nm: N.txt(r.nm), cost: N.amt(r.cost), pk: N.amt(r.pk),
        cl: N.amt(r.cl), inc: N.amt(r.inc), sp: N.amt(r.sp) };
      if (a.cl > a.pk) a.pk = a.cl;   // the peak can't be below the year-end value
      a.any = !!(a.ctry || a.nm || a.cost || a.pk || a.cl || a.inc || a.sp);
      return a;
    }).filter(function (a) { return a.any; });
    if (!items.length) return { empty: true, emptySub: "Add each foreign account, holding, property or income, with its country and values in rupees." };

    var period = "1 January to 31 December " + cy;
    if (st !== "ror") {
      return {
        verdict: "No Schedule FA for you this year",
        sub: "Schedule FA is for residents who are ordinarily resident. As " + (st === "nr" ? "a non-resident" : "an RNOR") +
          " you don’t fill it in your " + ret + " return.",
        hint: "<b>Check your status every year.</b> Once you become ordinarily resident, every foreign asset you hold at " +
          "any time in that calendar year has to be reported, even ones you bought long before.",
        notes: [st === "rnor" ? "Foreign income from a business controlled in India, or a profession set up here, is still taxed " +
          "while you’re RNOR and goes in your return as income." : "Income earned or received in India still goes in your return."],
        n: { must: 0, rows: items.length, tables: 0 },
        share: "No Schedule FA needed for my " + ret + " return."
      };
    }

    var by = {}, value = 0, prop = 0, income = 0, proceeds = 0, idle = 0;
    items.forEach(function (a) {
      (by[a.tb] = by[a.tb] || []).push(a);
      var worth = Math.max(a.pk, a.cl, a.cost);
      if (K[a.k][2]) value += worth;
      if (a.k === "prop") prop += worth;
      income += a.inc; proceeds += a.sp;
      if (!a.inc && a.k !== "inc") idle++;
    });
    var used = ORDER.filter(function (tb) { return by[tb]; });
    var n = items.length;
    var under = value <= LINE;

    var label = function (a) {
      return TB.esc(a.nm || K[a.k][1]) + (a.ctry ? ", " + TB.esc(a.ctry) : "");
    };
    var rows = [];
    used.forEach(function (tb) {
      by[tb].forEach(function (a) {
        rows.push([tb, label(a), a.k === "inc" ? "" : a.pk, a.k === "inc" || a.k === "sign" ? "" : a.cl, a.inc]);
      });
    });

    var hint = under && !value && prop ?
      "<b>Nothing here counts towards the ₹20 lakh line</b>, because property is left out of it. The Black Money Act’s ₹10 lakh penalty has no such relief for property, so report it and every other foreign asset." :
      under ?
      "<b>Total value " + T.money(value) + ", within ₹20 lakh.</b> The Black Money Act’s ₹10 lakh penalty for leaving foreign " +
      "assets out wouldn’t apply" + (prop ? ", except to the property, which has no such relief" : "") + ", but you must still report every one." :
      "<b>Total value " + T.money(value) + ", above ₹20 lakh.</b> Leaving any of these out of your return can bring a ₹10 lakh " +
      "penalty under the Black Money Act. Report them all.";

    var notes = ["You must file a return with Schedule FA even if your income is below the taxable limit."];
    if (income) notes.push("The " + T.money(income) + " of income from these goes in your return as income too, and tax " +
      "withheld abroad on it can be credited with Form 67 (Form 44 is reported to replace it from tax year 2026-27 (unconfirmed)).");
    if (proceeds) notes.push("You sold some of it for " + T.money(proceeds) + ": work out the capital gain for your return. " +
      "Foreign shares and property are long-term after 24 months.");
    if (v.fv && idle) notes.push("As a foreign citizen on a business, employment or student visa, you needn’t report an " +
      "asset you bought while non-resident if it earned nothing this year. " + idle + (idle === 1 ? " of your rows earned" : " of your rows earned") +
      " nothing: leave it out only if you bought it while non-resident.");
    if (by.A3) notes.push("RSU and ESPP shares go in A3, one row for each company. Many people also list the broker account " +
      "holding them in A2: ask your CA how they want it shown.");
    notes.push("Convert at SBI’s telegraphic transfer buying rate: the return instructions have asked for the rate on the date " +
      "of the peak or the investment, and on 31 December for closing values. Check your year’s instructions.");
    if (cy === 2026) notes.push("The 2026-27 return form isn’t out yet. These are the 2025-26 tables, for calendar 2026.");

    var csv = [["Schedule FA worksheet, " + ret + " return, calendar year " + period], []];
    used.forEach(function (tb) {
      csv.push(["Table " + tb + ": " + NAMES[tb]]);
      csv.push(["Sl No"].concat(COLS[tb]));
      by[tb].forEach(function (a, j) { csv.push([j + 1].concat(sheetRow(tb, a))); });
      csv.push([]);
    });

    return {
      verdict: "Schedule FA: <em>" + n + (n === 1 ? " row" : " rows") + "</em> in " + used.length + (used.length === 1 ? " table" : " tables"),
      sub: "For anything you held at any time from " + period + ", in your " + ret + " return.",
      table: { head: ["Table", "Asset", "Peak value", "On 31 December", "Income"], rows: rows,
        foot: ["", "Total", "", "", income] },
      rows: [["Foreign assets other than property", value], prop ? ["Property abroad", prop] : null,
        income ? ["Income from them", income] : null, proceeds ? ["Sale proceeds", proceeds] : null],
      hint: hint,
      notes: notes,
      work: [["Tables", used.map(function (tb) { return tb + " " + NAMES[tb] + " (" + by[tb].length + ")"; }).join("; "), ""],
        ["Value counted for the ₹20 lakh line", "The highest of each asset’s peak, closing value and cost, adding up all but " +
          "property, signing-only accounts and plain income", value],
        ["Compared with ₹20 lakh", under ? "Within the line" : "Above the line", LINE]],
      n: { must: 1, rows: n, tables: used.length, value: value, prop: prop, income: income, proceeds: proceeds,
        under: under ? 1 : 0, a3: by.A3 ? by.A3.length : 0 },
      share: "My Schedule FA for the " + ret + " return: " + n + (n === 1 ? " row" : " rows") + " in " + used.length +
        (used.length === 1 ? " table." : " tables."),
      csv: csv
    };
  }

  N.add("schedule-fa-helper", { calc: calc });
})();
