/* Is my gain short-term or long-term? A router: it finds the holding period and the rule, and points to the right calculator.
   It computes no tax. Convention, the same as the share, fund, gold and foreign-share calculators (eq-common.js Q.isLong,
   prop-lib.js P.longer): long-term when the sale date is after the date n months on from the purchase date, so a sale on the
   anniversary itself is still short-term and long-term starts the day after. A month that is too short gives the month's last day. */
(function () {
  var T = TB.T;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  // kind: [name, months for long-term (0 = no holding period test), calculator slug, rule, rate pointer]
  var K = {
    list: ["Listed shares", 12, "share-capital-gains-calculator", "Listed shares are long-term when held more than 12 months.",
      "Short-term: 20%. Long-term: 12.5% on the gain above ₹1.25 lakh a year (the first ₹1.25 lakh is tax-free)."],
    eqf: ["Equity mutual fund or listed ETF", 12, "mutual-fund-tax-calculator", "Listed shares, equity funds and other listed units, such as ETFs, REITs and InvITs, are long-term when held more than 12 months.",
      "Short-term: 20%. Long-term: 12.5% on the gain above ₹1.25 lakh a year. Check the fund's type in the calculator."],
    unl: ["Unlisted shares", 24, "share-capital-gains-calculator", "Unlisted shares are long-term when held more than 24 months.",
      "Short-term: your slab rate. Long-term: 12.5% with no indexation."],
    frn: ["Foreign shares", 24, "foreign-shares-tax-calculator", "Foreign shares are long-term when held more than 24 months.",
      "Short-term: your slab rate. Long-term: 12.5% with no indexation."],
    prop: ["Land, house or other property", 24, "property-capital-gains-calculator", "Land and buildings are long-term when held more than 24 months.",
      "Short-term: added to your income at your slab rate. Long-term: 12.5% with no indexation, or the other option the calculator compares."],
    gold: ["Physical gold or jewellery", 24, "gold-tax-calculator", "Physical gold and jewellery are long-term when held more than 24 months.",
      "Short-term: your slab rate. Long-term: 12.5% with no indexation."],
    getf: ["Gold ETF (traded on the exchange)", 12, "gold-tax-calculator", "A gold ETF is long-term when held more than 12 months, as the gold calculator treats it.",
      "Short-term: your slab rate. Long-term: 12.5% with no indexation. See the gold calculator for the rules on funds bought before 1 April 2025."],
    gmf: ["Gold mutual fund or fund of funds", 24, "gold-tax-calculator", "A gold mutual fund or fund of funds is long-term when held more than 24 months, as the gold calculator treats it.",
      "Short-term: your slab rate. Long-term: 12.5% with no indexation. See the gold calculator for the rules on funds bought before 1 April 2025."],
    debt: ["Debt mutual fund", 24, "mutual-fund-tax-calculator", "", ""],
    vda: ["Crypto or other virtual digital asset", 0, "crypto-tax-calculator",
      "Gains on virtual digital assets are taxed at a flat 30% whatever the holding period, so there is no short-term or long-term split.",
      "Flat 30% on the gain with only the cost of buying deducted; see the crypto calculator for losses and TDS."],
    oth: ["Another asset (bonds, REITs, InvITs, other)", 0, "capital-gains-statement-analyser", "",
      "This page does not know the period or rate for this asset. See the calculator, or check the Act with a chartered accountant."]
  };
  var DEBT_FROM = "2023-04-01";

  function ymd(s) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || ""); if (!m) return null; var a = [+m[1], +m[2], +m[3]], t = new Date(Date.UTC(a[0], a[1] - 1, a[2])); return t.getUTCMonth() === a[1] - 1 && t.getUTCDate() === a[2] ? a : null; }
  function day(s) { var a = ymd(s); return Date.UTC(a[0], a[1] - 1, a[2]) / 864e5; }
  function iso(d) { return new Date(d * 864e5).toISOString().slice(0, 10); }
  function addMonths(s, n) {
    var a = ymd(s), t = a[1] - 1 + n, y = a[0] + Math.floor(t / 12), m = ((t % 12) + 12) % 12;
    var last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return iso(Date.UTC(y, m, Math.min(a[2], last)) / 864e5);
  }
  function words(s) { var a = ymd(s); return a ? a[2] + " " + MON[a[1] - 1] + " " + a[0] : ""; }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }
  // Whole months from a to b, then the days left over.
  function held(a, b) {
    var x = ymd(a), y = ymd(b), months = (y[0] - x[0]) * 12 + (y[1] - x[1]);
    if (day(addMonths(a, months)) > day(b)) months -= 1;
    var days = Math.round(day(b) - day(addMonths(a, months)));
    return { months: months, days: days, total: Math.round(day(b) - day(a)), years: Math.floor(months / 12), rem: months % 12 };
  }
  function heldText(h) { return plural(h.years, "year") + ", " + plural(h.rem, "month") + " and " + plural(h.days, "day"); }

  // The pure function: v = { kind, bd, sd, inh, pd }. Returns { error } or { kind, slug, months, held, long, from, rule, rate, ... }.
  function classify(v) {
    var k = K[v.kind] ? v.kind : "list", E = K[k];
    if (!ymd(v.bd) || !ymd(v.sd)) return { empty: true, sub: "Enter the date you bought it and the date you sold it." };
    if (day(v.sd) < day(v.bd)) return { error: "The sale date is before the purchase date. Check both dates." };
    var start = v.bd, inh = !!v.inh && !!ymd(v.pd);
    if (v.inh && !ymd(v.pd)) return { empty: true, sub: "Enter the previous owner's purchase date, or untick the inherited or gifted box." };
    if (inh) {
      if (day(v.pd) > day(v.bd)) return { error: "The previous owner's purchase date is after the date you got it. Check both dates." };
      start = v.pd;
    }
    var h = held(start, v.sd), r = { kind: k, name: E[0], slug: E[2], held: h, start: start, inh: inh, months: E[1], rate: E[4], rule: E[3], line: "" };
    if (k === "debt") {
      if (day(start) >= day(DEBT_FROM) && !inh) {
        r.rule = "Debt fund units bought from 1 April 2023 are short-term whatever the holding period, and taxed at your slab rate."; r.rate = "Your slab rate."; r.months = 0; r.long = false; r.fixed = true;
      } else if (day(v.bd) >= day(DEBT_FROM)) {
        r.rule = "Debt fund units bought from 1 April 2023 are short-term whatever the holding period, and taxed at your slab rate. This page counts from the date you got the units; whether the previous owner's purchase date counts instead is not settled here, so check with a chartered accountant."; r.rate = "Your slab rate."; r.months = 0; r.long = false; r.fixed = true;
      } else {
        r.rule = "Debt fund units bought before 1 April 2023 are long-term when held more than 24 months."; r.rate = "Short-term: your slab rate. Long-term: 12.5% without indexation. A fund is a debt fund for this if more than 65% is in debt; check the calculator.";
      }
    }
    if (r.months) {
      r.long = day(v.sd) > day(addMonths(start, r.months)); r.from = iso(day(addMonths(start, r.months)) + 1);
    } else if (!r.fixed) { r.long = null; }
    if (inh && r.months) r.rule += " For an inherited or gifted asset the previous owner's period counts too, so it is counted from their purchase date.";
    return r;
  }
  TB.gainType = classify;

  // ---- BEGIN round-94 F11: what the button carries. Only fields the calculator it opens already has: what was sold, the
  // dates and whether it was inherited. start is the date the holding period counts from. No amounts: they are typed there.
  function carry(v, r) {
    var q = {}, inh = r.inh, k = r.kind;
    if (r.slug === "share-capital-gains-calculator" || r.slug === "mutual-fund-tax-calculator") {
      if (inh) q.how = "inherited";
      q.ty_1 = { list: "listed", unl: "unlisted", eqf: "eq", debt: "debt" }[k]; q.bd_1 = r.start; q.sd_1 = v.sd;
      if (inh && k === "debt") q.rd_1 = v.bd;
    } else if (r.slug === "foreign-shares-tax-calculator") { q.bd = r.start; q.sd = v.sd; }
    else if (r.slug === "property-capital-gains-calculator") { if (inh) { q.acq = "inh"; q.idate = v.bd; } q.pdate = r.start; q.sdate = v.sd; }
    else if (r.slug === "gold-tax-calculator") { q.kind = { gold: "phys", getf: "etf", gmf: "mf" }[k]; q.bdate = r.start; q.sdate = v.sd; if (inh) q.inh = "1"; }
    return Object.keys(q).map(function (x) { return x + "=" + encodeURIComponent(q[x]); }).join("&");
  }
  TB.gainCarry = carry;
  // ---- END round-94 F11

  TB.tool({
    // round-94 F11: the previous owner's date is asked only when the inherited box is ticked (it was only used then).
    render: function (r, v) { var e = document.getElementById("pd"); if (e) e.closest(".fld").hidden = !v.inh; },
    calc: function (v) {
      var r = classify(v), E = K[K[v.kind] ? v.kind : "list"], go = "../" + E[2] + "/";
      if (r.empty) return { empty: true, emptySub: r.sub };
      if (r.error) return { empty: true, emptySub: r.error, error: r.error, n: { error: 1 } };
      var h = r.held, ht = heldText(h), vd, lt = r.long;
      if (lt === null) vd = "Held <em>" + ht + "</em>. This page does not know the rule for this asset.";
      else if (!r.months && r.slug === "crypto-tax-calculator") vd = "Held <em>" + ht + "</em>. No short-term or long-term split";
      else vd = "<em>" + (lt ? "Long-term" : "Short-term") + "</em>: held " + ht;
      if (r.slug === "crypto-tax-calculator") lt = null;
      var sub = r.rule + (r.from && !r.fixed ? (lt ? " It turned long-term on " + words(r.from) + "." : " It turns long-term on " + words(r.from) + ": sold on or after that date it would be long-term.") : "");
      var q = carry(v, r), tell = q ? "It opens with " + (r.kind === "frn" ? "your dates" : "what you sold and your dates") + " filled in. Add the amounts there to see the tax."
        : r.kind === "vda" ? "It does not need your dates. Add the amounts there to see the tax." : "";
      var btn = "<span class=\"gt-go\"><a class=\"btn\" href=\"" + go + (q ? "?" + TB.esc(q) : "") + "\">Open the " + (r.slug === "capital-gains-statement-analyser" ? "capital gains statement analyser" : r.slug.replace(/-calculator$/, "").replace(/-/g, " ") + " calculator") + "</a>" + (tell ? "<span>" + tell + "</span>" : "") + "</span>";
      var text = r.name + ": held " + ht + (lt === null ? "" : lt ? ", long-term" : ", short-term") + ". " + r.rule;
      return {
        verdict: vd, sub: sub + btn,
        rows: [["Asset", r.name], ["Counted from", words(r.start) + (r.inh ? " (previous owner's purchase)" : "")], ["Sold on", words(v.sd)],
          ["Held", ht], ["Held, in days", h.total.toLocaleString("en-IN")]],
        html: "<p><b>Rate and exemption pointer.</b> " + r.rate + "</p>",
        work: [["Holding period", "From " + words(r.start) + " to " + words(v.sd), ht],
          ["The rule", r.rule, ""],
          ["The line used", r.months ? "Long-term when the sale date is after " + words(addMonths(r.start, r.months)) + " (" + r.months + " months on). A sale on that date is still short-term." : "No months test applies", ""]],
        hint: "Information, not advice. This page sorts the gain and does not work out tax. The calculator it points to does, with the rates for your sale date. Rules for special cases differ; check the calculator and your own papers.",
        notes: ["Rates and exemptions here are the ones the linked calculator uses for sales from 23 July 2024. This page shows no tax figure.",
          "Each lot counts from its own purchase date. For an inherited or gifted asset the previous owner's period is added to yours, as the site's inherited property guide explains."],
        n: { months: h.months, years: h.years, days: h.days, total: h.total, long: lt === null ? -1 : lt ? 1 : 0, test: r.months },
        slug: r.slug, text: text,
        csv: [["Asset", r.name], ["Counted from", r.start], ["Sold on", v.sd], ["Held", ht], ["Result", lt === null ? "No split" : lt ? "Long-term" : "Short-term"], ["Rule", r.rule], ["Calculator", r.slug]]
      };
    }
  });
})();
