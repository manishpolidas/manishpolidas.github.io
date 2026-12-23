/* Getting ready to file: the logic behind which-itr-form, income-heads-finder and pre-filing-checklist.
   Each of those pages loads this file and a small script that hands one of these to TB.tool:
     TB.fguide.itr(v)    the ITR form, the reasons, what would change it and the due date
     TB.fguide.heads(v)  the head, the tax treatment and the place in the return of each kind of income
                         (the list comes from the page's data, built in tools/filing_guide.py)
     TB.fguide.list(v)   a personal checklist of documents to gather and steps to take
   All three are pure functions of the form values. TB.fguide.expect(name, input, want) runs one of them for the
   tests and returns true or a message saying what differs.
   The rules are those of the return forms for income of 2025-26 (notified on 30 March 2026), checked on
   8 December 2026; the ITR-1 and ITR-4 bars (two houses, ESOP deferral, ten goods vehicles under 44AE) were re-read
   on the e-filing portal's ITR-1 and ITR-4 FAQs on 17 December 2026. Links: A("slug") is a calculator or page, B("slug") a break; filing_guide.py checks both. */
(function () {
  var TB = window.TB, T = TB.T, F = (TB.fguide = {});
  // Dated text: true once an India-time date is past (site.js TB.daysLeft); the wording switches the day after.
  var gone = function (iso) { return !!(TB.daysLeft && TB.daysLeft(iso) < 0); };
  var BASE = "/taxbachat/", PORTAL = "https://www.incometax.gov.in/iec/foportal/";
  var A = function (slug, text) { return '<a href="' + BASE + slug + '/">' + text + "</a>"; };
  var B = A;
  var yes = function (v, k) { return v[k] === true || v[k] === "yes" || v[k] === "1"; };
  var join = function (a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; };
  var cap = function (s) { return s ? s.charAt(0).toUpperCase() + s.slice(1) : s; };

  /* ------------------------------------------------------------------ which ITR form */

  var FORM = { 1: "ITR-1 (Sahaj)", 2: "ITR-2", 3: "ITR-3", 4: "ITR-4 (Sugam)" };
  var SHORT = { 1: "ITR-1", 2: "ITR-2", 3: "ITR-3", 4: "ITR-4" };
  var FOR = {
    1: "For residents with salary or pension, up to two houses, interest and other everyday income, up to ₹50 lakh in all.",
    2: "For individuals and HUFs with no business income: capital gains, income or assets abroad, more than two houses, or income above ₹50 lakh.",
    3: "For individuals and HUFs with business or professional income, including F&O and intraday trading.",
    4: "For residents with presumptive business or professional income under sections 44AD, 44ADA or 44AE, up to ₹50 lakh in all."
  };

  F.itr = function (v) {
    var rs = v.rs || "";
    if (!rs) return { empty: true, emptySub: "Start with your residential status. If you were in India for 182 days or more in the year you are resident; if you have lived abroad in recent years, " + A("residential-status-calculator", "check whether you’re ordinarily resident") + "." };
    var huf = v.who === "huf", biz = v.biz || "none", fo = yes(v, "fo"), hp = v.hp || "0";
    var no = { 1: [], 2: [], 3: [], 4: [] }, bizWhy = [], work = [], fixed = "";
    var rule = function (forms, why) { forms.forEach(function (f) { if (no[f].indexOf(why) < 0) no[f].push(why); }); };
    var step = function (a, b) { work.push([a, b, ""]); };
    var simple = [1, 4];

    if (huf) { rule([1], "being an HUF"); fixed = "As an HUF you can’t use ITR-1 whatever the income. "; step("Filing for an HUF", "ITR-1 is for individuals only. An HUF files ITR-2, ITR-3 or ITR-4."); }
    if (rs === "res") step("Resident", "Every form is open to you so far.");
    else {
      rule(simple, rs === "nr" ? "being a non-resident" : "being resident but not ordinarily resident");
      fixed = (rs === "nr" ? "As a non-resident" : "While you’re not ordinarily resident") + " you can’t use ITR-1 or ITR-4 whatever you earn. ";
      step(rs === "nr" ? "Non-resident" : "Resident but not ordinarily resident (RNOR)", "ITR-1 and ITR-4 are only for residents who are ordinarily resident.");
    }
    if (yes(v, "big")) { rule(simple, "income above ₹50 lakh"); step("Total income above ₹50 lakh", "ITR-1 and ITR-4 stop at ₹50 lakh."); }
    if (yes(v, "sal")) step("Salary or pension", "Every form takes it.");
    if (hp === "3") { rule(simple, "more than two house properties"); step("Three or more house properties", "ITR-1 and ITR-4 take up to two."); }
    else if (hp === "1" || hp === "2") step(hp === "1" ? "One house property" : "Two house properties", "Fine in every form: ITR-1 and ITR-4 take up to two" + (hp === "2" ? ", a change in the newer forms: check the form you open." : "."));
    if (v.lt === "s") step("Long-term gains on listed shares and equity funds, up to ₹1.25 lakh", "ITR-1 and ITR-4 take these.");
    if (v.lt === "b") { rule(simple, "long-term gains on shares above ₹1.25 lakh"); step("Long-term gains on listed shares and equity funds above ₹1.25 lakh", "ITR-1 and ITR-4 take them only up to ₹1.25 lakh."); }
    if (yes(v, "st")) { rule(simple, "short-term capital gains"); step("Short-term capital gains", "ITR-1 and ITR-4 can’t take any."); }
    if (yes(v, "oth")) { rule(simple, "gains on property, gold or other assets"); step("Long-term gains on property, gold, bonds, or unlisted or foreign shares", "ITR-1 and ITR-4 take only long-term gains on listed shares and equity funds."); }
    if (yes(v, "vda")) { rule(simple, "crypto"); step("Crypto or other virtual digital assets", "They go in Schedule VDA, which only ITR-2 and ITR-3 have."); }
    if (yes(v, "fa")) { rule(simple, "income or assets abroad"); step("Foreign assets or income", "ITR-1 and ITR-4 can’t take them." + (rs === "res" ? " As a resident you also list what you hold abroad in Schedule FA." : "")); }
    if (yes(v, "dir")) { rule(simple, "a directorship or unlisted shares"); step("Director of a company, or unlisted shares", "Rules out ITR-1 and ITR-4."); }
    if (yes(v, "agri")) { rule(simple, "agricultural income above ₹5,000"); step("Agricultural income above ₹5,000", "ITR-1 and ITR-4 take only up to ₹5,000."); }
    if (yes(v, "loss")) { rule(simple, "losses to carry forward"); step("Losses to carry forward, or brought forward from earlier years", "ITR-1 and ITR-4 can’t carry losses."); }
    if (yes(v, "esop")) { rule(simple, "deferred tax on startup ESOPs"); step("Tax on startup ESOPs deferred", "Rules out ITR-1 and ITR-4."); }
    if (yes(v, "lot")) { rule(simple, "lottery, betting or online game winnings"); step("Lottery, betting or online game winnings", "Taxed at a flat 30%, which ITR-1 and ITR-4 don’t handle."); }
    if (yes(v, "cash")) { rule([1], "TDS on cash withdrawals"); step("TDS on cash withdrawals (section 194N)", "Rules out ITR-1. ITR-4 allows it."); }
    if (yes(v, "club")) step("A spouse’s or child’s income added to yours", "Doesn’t change the form by itself: answer the other questions counting that income as yours.");

    var biz1 = function (why) { rule([1, 2], why); bizWhy.push(why); };
    if (biz === "pres") { biz1("business or professional income"); step("Presumptive business or professional income", "ITR-4 is made for it, unless something else rules ITR-4 out. ITR-3 takes it too."); }
    if (biz === "books") { biz1("business or professional income"); rule([4], "keeping regular accounts instead of the presumptive scheme"); step("Business or profession with regular accounts", "Needs ITR-3."); }
    if (biz === "firm") { biz1("pay from a firm you’re a partner in"); rule([4], "a partner’s pay from a firm, which isn’t presumptive income"); step("Salary, interest or commission from a firm or LLP you’re a partner in", "Business income, so it needs ITR-3. Your share of the firm’s profit is tax-free."); }
    if (yes(v, "gv")) { rule([4], "more than ten goods vehicles, which section 44AE doesn’t cover"); step("More than ten goods vehicles", "Section 44AE covers only someone who owns not more than ten goods carriages at any time in the year, so ITR-4 is out and the business goes in ITR-3."); }
    if (fo) { biz1("F&O or intraday trading"); rule([4], "trading, which is reported with its actual profit or loss"); step("F&O or intraday trading", "Business income, reported with its actual profit or loss in ITR-3, which also keeps a loss for later years."); }

    var bizAny = biz !== "none" || fo;
    var form = bizAny ? (biz === "pres" && !fo && !no[4].length ? 4 : 3) : (no[1].length ? 2 : 1);
    var last = {
      1: "Nothing you told us rules it out, and it is the simplest form.",
      2: "No business income, and ITR-1 is ruled out by " + join(no[1]) + ".",
      3: biz === "pres" && !fo ? "ITR-4 is ruled out by " + join(no[4]) + ", so your presumptive income goes in ITR-3." : "ITR-3 is the form for business income reported with its actual profit or loss.",
      4: "Presumptive income, and nothing that rules ITR-4 out."
    }[form];
    step("So: " + SHORT[form], last);

    var due = form <= 2 ? "31 July 2027" : "31 August 2027";
    var audit = form === 3 ? (biz === "firm" ? "31 October 2027 if your accounts, or the firm’s, are audited" : "31 October 2027 if your accounts need a tax audit") : "";

    var li = [1, 2, 3, 4].map(function (f) {
      var tag, why;
      if (f === form) { tag = "Your form"; why = FOR[f]; }
      else if (no[f].length) { tag = "Not for you"; why = "Ruled out by " + join(no[f]) + "."; }
      else if ((f === 3 || f === 4) && !bizAny) { tag = "Not needed"; why = f === 3 ? "Only for business or professional income." : "Only for presumptive business or professional income."; }
      else { tag = "Also possible"; why = "It would take your income, but " + SHORT[form] + " is simpler."; }
      return "<li" + (f === form ? ' class="fguide-pick"' : "") + "><b>" + FORM[f] + "</b> <span>" + tag + "</span><p>" + why + "</p></li>";
    });

    var change;
    if (form === 1) change = "Selling shares or funds within a year, over ₹1.25 lakh of long-term gains on shares, selling property, gold or crypto, a third house, assets abroad or income above ₹50 lakh would mean ITR-2. Freelance or business income would mean ITR-4 or ITR-3.";
    else if (form === 2) {
      var can = no[1].filter(function (x) { return x.indexOf("being ") !== 0; });
      change = (fixed || (can.length ? "Without " + join(can) + ", ITR-1 would do. " : "")) + "Business or professional income, or F&O or intraday trading, would mean ITR-3.";
    } else if (form === 3) {
      var rest = no[1].filter(function (x) { return bizWhy.indexOf(x) < 0; });
      change = (biz === "pres" && !fo && !fixed ? "Without " + join(no[4]) + ", your presumptive income could go in ITR-4. " : "") +
        "With no business income you’d file " + (rest.length ? "ITR-2" : "ITR-1") + ".";
    } else change = "Short-term gains, over ₹1.25 lakh of long-term gains on shares, other capital gains, crypto, a third house, assets abroad, income above ₹50 lakh or keeping regular accounts would mean ITR-3.";

    var notes = [
      "These rules come from the return forms notified on 30 March 2026 for income of 2025-26. Returns for tax year 2026-27 are filed in 2027 on new forms under the Income-tax Rules, 2026" +
        (gone("2027-03-31") ? ": check the e-filing portal for the forms for 2026-27." : ", which aren’t out yet: check them when they’re released."),
      "Under the Income-tax Act, 2025 the return is filed under section 263 (the old 139), and on the e-filing portal you pick a tax year instead of an assessment year."
    ];
    if (bizAny) notes.push("With business income the new regime applies unless you choose the old regime in a return filed by the due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can switch back only once.");
    var why1 = form === 1 ? "Nothing rules it out." : form === 2 ? "ITR-1 is ruled out by " + join(no[1]) + "." : last;
    return {
      verdict: "File <em>" + FORM[form] + "</em>",
      sub: "Due " + due + " for tax year 2026-27" + (audit ? ", or " + audit : "") + ". " + FOR[form],
      rows: [["Your form", FORM[form]],
        ["Due date" + (audit ? "<small>or " + audit + "</small>" : ""), due],
        ["Late return<small>with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh</small>", "31 December 2027"],
        ["E-verify<small>Aadhaar OTP, net banking or a bank EVC</small>", "Within 30 days"]],
      html: '<ol class="fguide-forms">' + li.join("") + "</ol>",
      hint: "<b>What would change it.</b> " + change,
      work: work,
      notes: notes,
      n: { form: form, out1: no[1].length, out4: no[4].length },
      text: "Which ITR form for tax year 2026-27: " + FORM[form] + ", due " + due + ".\n" + why1 + "\nWhat would change it: " + T.strip(change),
      share: "My income tax return for tax year 2026-27 goes on " + SHORT[form] + ", due " + due + "."
    };
  };

  /* ------------------------------------------------------------------ income heads */

  var DATA = null, BYK = null;
  var data = function () { if (!DATA) DATA = T.data() || {}; return DATA; };
  F.items = function () {
    if (!BYK) { BYK = {}; (data().items || []).forEach(function (it) { BYK[it.k] = it; }); }
    return BYK;
  };
  var norm = function (s) { return String(s == null ? "" : s).toLowerCase().replace(/&/g, "").replace(/[^a-z0-9₹]+/g, " ").trim(); };
  var STOP = " of from the on in my for and a an to is at by with "; // small words never narrow a search
  F.words = function (q) { return norm(q).split(" ").filter(function (w) { return (w.length > 1 || /\d/.test(w)) && STOP.indexOf(" " + w + " ") < 0; }); };
  F.match = function (it, words) {
    var hay = " " + norm(it.n + " " + (it.kw || "") + " " + it.hl) + " ";
    return words.every(function (w) { return hay.indexOf(" " + w) >= 0; });
  };
  var ORDER = ["sal", "hp", "bp", "cg", "os", "ex", "none"], FIVE = ["sal", "hp", "bp", "cg", "os"];
  var LIMIT = { "112a": "long-term gains on listed shares and equity funds up to ₹1.25 lakh", agri: "agricultural income up to ₹5,000", hp: "up to two houses" };
  var card = function (it) {
    return '<div class="fguide-card"><h4>' + it.n + '</h4><p class="fguide-tags"><span>' + it.hl + '</span><span class="fguide-' + it.c + '">' + it.tl + "</span></p>" +
      "<p>" + it.why + '</p><p class="fguide-where"><b>In your return:</b> ' + it.where + '</p><p class="fguide-where"><b>Form:</b> ' + it.form + "</p>" +
      (it.links.length ? '<p class="fguide-more">' + it.links.map(function (l) { return '<a href="' + l[0] + '">' + l[1] + "</a>"; }).join("") + "</p>" : "") + "</div>";
  };

  F.heads = function (v) {
    var D = data(), items = D.items || [], H = D.heads || {};
    var words = F.words(v.q), q = TB.esc(String(v.q == null ? "" : v.q).trim());
    var picked = items.filter(function (it) { return yes(v, "i_" + it.k); });
    var found = words.length ? items.filter(function (it) { return picked.indexOf(it) < 0 && F.match(it, words); }) : [];
    if (!picked.length && !words.length) return { empty: true, emptySub: "Choose the kinds of income you had, or search for one. Each shows its head, whether it’s taxed and where it goes in your return." };
    if (!picked.length && !found.length) return { empty: true, emptySub: "Nothing matches “" + q + "”. Try one word, like interest, rent, shares, gift or pension." };

    var count = {}, html = "";
    picked.forEach(function (it) { it.h.forEach(function (h) { count[h] = (count[h] || 0) + 1; }); });
    var real = FIVE.filter(function (h) { return count[h]; });
    var free = picked.filter(function (it) { return it.c === "f" || it.c === "n"; }).length;
    ORDER.forEach(function (h) {
      var here = picked.filter(function (it) { return it.h[0] === h; });
      if (here.length) html += '<section class="fguide-hd"><h3>' + H[h] + " <small>" + here.length + "</small></h3>" + here.map(card).join("") + "</section>";
    });
    if (found.length) {
      html += '<section class="fguide-hd"><h3>' + (picked.length ? "More matches for “" : "Matches for “") + q + "” <small>" + found.length + "</small></h3>" +
        found.slice(0, 12).map(card).join("") +
        (found.length > 12 ? '<p class="small">And ' + (found.length - 12) + " more: add a word to narrow the search.</p>" : "") + "</section>";
    }
    var r = { html: html, n: { count: picked.length, heads: real.length, matches: found.length, free: free, form: 0 } };
    if (!picked.length) {
      r.verdict = "<em>" + found.length + (found.length === 1 ? " match" : " matches") + "</em> for “" + q + "”";
      r.sub = "Tick the ones you had to build your own list with the form they need.";
      r.text = found.map(function (it) { return it.n + ": " + it.hl + "; " + it.tl; }).join("\n");
      return r;
    }

    var named = function (code) { return picked.filter(function (it) { return it.f === code; }); };
    var lst = function (a) { return join(a.map(function (it) { return it.s; })); };
    var f3 = named("3"), f34 = named("34"), f2 = named("2");
    var lim = picked.filter(function (it) { return LIMIT[it.f]; }).map(function (it) { return LIMIT[it.f]; })
      .filter(function (x, i, a) { return a.indexOf(x) === i; });
    var form, why;
    if (f3.length) { form = 3; why = cap(lst(f3)) + (f3.length === 1 ? " needs" : " need") + " ITR-3."; }
    else if (f34.length && f2.length) { form = 3; why = "Business income alongside " + lst(f2) + " needs ITR-3."; }
    else if (f34.length) { form = 4; why = "ITR-4 if you use the presumptive scheme for " + lst(f34) + ", otherwise ITR-3."; }
    else if (f2.length) { form = 2; why = cap(lst(f2)) + (f2.length === 1 ? " rules" : " rule") + " out ITR-1 and ITR-4."; }
    else { form = 1; why = "ITR-1 takes all of these" + (lim.length ? ", within its limits: " + join(lim) : "") + "."; }
    r.n.form = form;
    r.verdict = real.length ? "Your " + (picked.length === 1 ? "income falls under " : picked.length + " kinds of income fall under ") +
      "<em>" + real.length + (real.length === 1 ? " head" : " heads") + "</em>" : "<em>Nothing to tax</em> under the five heads";
    r.sub = (real.length ? cap(join(real.map(function (h) { return H[h].toLowerCase(); }))) + ". " : "") +
      (free ? (free === 1 ? "One is" : free + " are") + " tax-free or not income. " : "") + "Tax-free income still goes in your return.";
    r.hint = "<b>From these alone: " + (form === 4 ? "ITR-4 or ITR-3" : "ITR-" + form) + ".</b> " + why +
      " Where you live, income above ₹50 lakh, assets abroad and a few other things also decide it: " + A("which-itr-form", "find your ITR form") + ".";
    r.rows = real.map(function (h) { return [H[h], count[h] + (count[h] === 1 ? " kind" : " kinds")]; });
    r.notes = ["The places in the return are those of this year’s forms, for income of 2025-26. The forms for tax year 2026-27 aren’t out yet, so names may change; the five heads stay the same under the Income-tax Act, 2025."];
    r.text = "My income for tax year 2026-27, head by head:\n" + picked.map(function (it) { return "- " + it.n + ": " + it.hl + "; " + it.tl; }).join("\n") +
      "\n" + T.strip(r.hint.replace(/<a [^>]*>[^<]*<\/a>/g, "the ITR form finder"));
    r.share = "My " + picked.length + " kinds of income fall under " + real.length + (real.length === 1 ? " head" : " heads") + " for tax year 2026-27.";
    r.csv = [["Income", "Head", "Tax", "In your return", "Form"]].concat(picked.map(function (it) { return [it.n, it.hl, it.tl, T.strip(it.where), T.strip(it.form)]; }));
    return r;
  };

  /* ------------------------------------------------------------------ pre-filing checklist */

  var P = '<a href="' + PORTAL + '" rel="noopener">e-filing portal</a>';
  F.list = function (v) {
    var Y = function (k) { return yes(v, k); };
    var keys = ["sal", "jobs", "rent", "home", "inv", "don", "int", "cg", "let", "biz", "fa"];
    if (!keys.some(Y)) return { empty: true, emptySub: "Choose what applies to you this year. Everyone needs the AIS and Form 26AS; the rest of the list depends on your answers." };
    var rg = v.regime || "new", oldOK = rg !== "new", biz = Y("biz"), sal = Y("sal") || Y("jobs");
    var docs = [], steps = [], hint = "";
    var d = function (k, t, w) { docs.push({ k: k, t: t, w: w }); };
    var s = function (k, t, w) { steps.push({ k: k, t: t, w: w }); };

    if (sal) d("d-130", "Form 130, the old Form 16" + (Y("jobs") ? ", from each employer" : ""), "Your employer’s HR or payroll team gives it after the year ends, usually by mid-June 2027. It shows your salary, the exemptions and deductions they allowed, and the tax they deducted." +
      (Y("jobs") ? " Each employer’s covers only its own months: add them up, and check the standard deduction and 80C weren’t given by both." : ""));
    if (sal) d("d-slip", "Your March 2027 payslip", "It shows the year’s totals, so you can check Form 130 and the allowances in it.");
    d("d-ais", "Annual Information Statement (AIS) and Taxpayer Information Summary (TIS)", "On the " + P + ": log in and open AIS (also under e-File, Income Tax Return, View AIS). It lists the salary, interest, dividends, share and property sales and TDS reported against your PAN; the TIS adds them up by category.");
    d("d-26as", "Form 26AS, the annual tax statement", "On the " + P + ": e-File, then Income Tax Returns, then View Form 26AS (for years up to 2025-26) or View ATS from tax year 2026-27, where it is numbered Form 168. It shows the TDS and TCS against your PAN and the tax you paid yourself.");
    if (Y("int")) d("d-int", "Interest certificates for savings accounts, FDs and RDs", "From net banking or your branch, for April 2026 to March 2027, and the passbook for post office schemes. Banks that deducted TDS also give a TDS certificate (the old Form 16A). Compare them with the AIS, which can miss some interest.");
    if (Y("rent") && oldOK) d("d-rent", "Rent receipts and the rent agreement", "For HRA, or the 80GG deduction if you get no HRA, in the old regime. Your landlord’s PAN is needed if the rent is over ₹1 lakh a year.");
    if (Y("inv") && oldOK) d("d-inv", "Proofs for 80C, 80D and NPS", "Life and health insurance premium receipts, the PPF passbook, ELSS statements, children’s tuition fee receipts and your NPS statement. Only what isn’t already in Form 130 needs adding in the return.");
    if (Y("home")) d("d-home", "Home-loan interest certificate", "From your lender’s website or app: it splits the year’s interest and principal. For a home you live in the interest counts only in the old regime; for a let-out home it counts in both.");
    if (Y("don") && oldOK) d("d-don", "Donation certificates from each charity", "The charity issues one after the year ends (Form 114, once called Form 10BE). Check that your PAN is on it. Cash donations over ₹2,000 don’t count.");
    if (Y("cg")) d("d-cg", "Capital gains statements", "Your broker’s capital gains report for April 2026 to March 2027; one consolidated statement for all your mutual funds from CAMS or KFintech; for property, the sale and purchase deeds and bills for improvements; for crypto, each exchange’s tax report.");
    if (Y("let")) d("d-let", "Rent received and property tax paid", "The rent agreement and the bank entries for the rent, and the receipts for municipal tax you paid during the year.");
    if (biz) d("d-biz", "Business or freelance records", "Invoices, receipts for expenses, bank statements and, if you’re registered, your GST returns. Check the TDS on your fees appears in Form 26AS.");
    if (Y("fa")) d("d-fa", "Statements for everything you hold abroad", "For each foreign bank or broker account and RSU holding: the peak and closing value and the income, for the calendar year the form asks for (so far January to December). RSU vest and sale records come from your stock plan site. To claim credit for foreign tax, file the foreign tax credit form (Form 67 under the old rules) before your return.");
    d("d-last", "Last year’s return", "The acknowledgement and computation, for any losses you carry forward and to compare this year’s figures.");
    d("d-link", "PAN linked to Aadhaar, with your mobile number on Aadhaar", "Check the link status on the " + P + " without logging in, and that Aadhaar has your current mobile number: the easiest way to verify your return is an OTP sent to it.");

    s("s-ais", "Check your AIS and flag mistakes", "Go through every entry. If one is wrong, counted twice or not yours, give feedback on it with the “Optional” button in the AIS. Income in the AIS that’s missing from your return can bring a notice.");
    s("s-tds", "Match your TDS", "The TDS in " + (sal ? "Form 130 and " : "") + "your certificates should appear in Form 26AS. If some is missing, the deductor usually has your PAN wrong: ask them to correct their TDS return. The January to March TDS shows up only after 31 May.");
    s("s-reg", "Choose your regime", (biz ? "With business income the new regime applies unless you choose the old regime in a return filed by the due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once. " :
      "With no business income you choose in the return itself, filed by the due date; a late return is taxed in the new regime. ") + "Work out your tax both ways with the " + A("old-vs-new", "old vs new regime calculator") + ".");
    s("s-bank", "Pre-validate your bank account", "On the " + P + ": My Profile, then My Bank Account. Only a validated account can be named for a refund, so do it before you file. A validated account can also generate an EVC to verify your return.");
    s("s-pay", "Pay any tax due before you file", "If your tax is more than your TDS and advance tax, pay the rest through e-Pay Tax on the portal as self-assessment tax for tax year 2026-27, then enter the challan in your return. Filing with tax still unpaid can make the return defective and adds interest.");
    // From the day after the due date (1 August, or 1 September with business income) the step is about a late return.
    var late = gone(biz ? "2027-08-31" : "2027-07-31"), audOpen = biz && !gone("2027-10-31");
    s("s-file", !late ? "File by " + (biz ? "31 August 2027" : "31 July 2027") : audOpen ? "File by 31 October 2027 with a tax audit, or late by 31 December 2027" : "File a late return by 31 December 2027",
      "On the portal: e-File, then Income Tax Returns, then File Income Tax Return, choosing tax year 2026-27. " +
      (!late ? (biz ? "With business income it is due on 31 August 2027, or 31 October 2027 if your accounts need a tax audit." : "It is due on 31 July 2027.") +
        " A late return is possible until 31 December 2027, with a fee." :
        (audOpen ? "The 31 August 2027 due date has passed; it is 31 October 2027 if your accounts need a tax audit. Otherwise you" : "The due date has passed. You") +
        " can still file a late return until 31 December 2027, with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh.") +
      " Not sure which form? " + A("which-itr-form", "Find your ITR form") + ".");
    s("s-ver", "E-verify within 30 days", "Use an Aadhaar OTP, net banking, or an EVC from your pre-validated bank or demat account, or post the signed ITR-V to the CPC in Bengaluru so it arrives within 30 days. Verify late and the return counts as filed on the day you verify; never verify it and it doesn’t count at all.");
    s("s-after", "Watch for the intimation and your refund", "After processing, the department emails an intimation (under section 143(1), now 270). If it proposes a change, you have 30 days to reply. Track any refund on the portal.");
    s("s-keep", "Keep your proofs", "Returns go in without attachments, so keep the receipts, certificates and statements in case the department asks for them.");

    if (rg === "new" && (Y("rent") || Y("inv") || Y("don"))) hint = "<b>In the new regime</b> rent, 80C, 80D and donations don’t cut your tax, so you don’t need those proofs unless you choose the old regime. Compare first with the " + A("old-vs-new", "old vs new regime calculator") + ".";
    else if (Y("jobs")) hint = "<b>Two employers, two Form 130s.</b> Each may have allowed the standard deduction and the lower slabs on its own part of your pay, so too little tax is often deducted: expect to pay some before you file. " + A("two-employers-tax-calculator", "Check with the two-employers calculator") + ".";
    else if (Y("fa")) hint = "<b>Assets abroad:</b> as a resident you list every foreign account and holding in Schedule FA, even one that earned nothing. Leaving one out can bring a penalty under the black money law.";
    else if (rg === "unsure") hint = "<b>Not sure of your regime?</b> Gather the old-regime proofs anyway: you can decide when you file, as long as you have no business income and file on time.";

    var li = function (x, i, ol) {
      return '<li><label><input type="checkbox" data-k="' + x.k + '"><span><b>' + (ol ? (i + 1) + ". " : "") + x.t + "</b><small>" + x.w + "</small></span></label></li>";
    };
    var html = '<div class="fguide-cl"><h3>Documents to gather <small>' + docs.length + '</small></h3><ul>' + docs.map(function (x, i) { return li(x, i, false); }).join("") + "</ul>" +
      '<h3>Steps, in order <small>' + steps.length + '</small></h3><ul>' + steps.map(function (x, i) { return li(x, i, true); }).join("") + "</ul>" +
      '<p class="fguide-prog"><b>0 of ' + (docs.length + steps.length) + ' done</b> <button type="button" class="lnk fguide-clear">Clear the ticks</button></p></div>';
    var plain = function (x) { return T.strip(x.t) + ": " + T.strip(x.w); };
    return {
      verdict: "Your checklist: <em>" + docs.length + " documents</em> and " + steps.length + " steps",
      sub: "Tick them off as you go: the ticks stay in this browser. Print it or save it as a PDF from the link below.",
      html: html,
      hint: hint,
      notes: ["Form 16 became Form 130 and Form 26AS became Form 168 under the Income-tax Rules, 2026, though the portal still uses the old names in places.",
        "Portal menu names were checked on 8 December 2026 and change from time to time."],
      n: { docs: docs.length, steps: steps.length, total: docs.length + steps.length },
      text: "My pre-filing checklist for tax year 2026-27\n\nDocuments:\n" + docs.map(function (x) { return "[ ] " + plain(x); }).join("\n") +
        "\n\nSteps:\n" + steps.map(function (x, i) { return "[ ] " + (i + 1) + ". " + plain(x); }).join("\n"),
      share: "My checklist for filing my tax year 2026-27 return: " + docs.length + " documents and " + steps.length + " steps.",
      csv: [["Done", "Item", "Where to get it, or how"]].concat(docs.map(function (x) { return ["", T.strip(x.t), T.strip(x.w)]; }),
        steps.map(function (x, i) { return ["", (i + 1) + ". " + T.strip(x.t), T.strip(x.w)]; }))
    };
  };

  /* ------------------------------------------------------------------ for the tests */

  var strip = function (s) { return String(s).replace(/<[^>]+>/g, "").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim(); };
  F.expect = function (name, input, want) {
    var v = { _given: {} };
    Object.keys(input || {}).forEach(function (k) { v[k] = input[k]; v._given[k] = input[k] !== "" && input[k] != null; });
    var r = F[name](v) || {}, bad = [];
    Object.keys(want || {}).forEach(function (p) {
      var got = p.split(".").reduce(function (x, k) { return x == null ? undefined : x[k]; }, r), w = want[p], ok;
      if (typeof w === "number") ok = typeof got === "number" && Math.abs(got - w) < 0.5;
      else if (typeof w === "string" && w[0] === "~") ok = got != null && strip(typeof got === "string" ? got : JSON.stringify(got)).indexOf(w.slice(1)) >= 0;
      else ok = JSON.stringify(got) === JSON.stringify(w);
      if (!ok) bad.push(p + ": wanted " + JSON.stringify(w) + ", got " + JSON.stringify(typeof got === "string" ? strip(got) : got));
    });
    return bad.length ? name + ": " + bad.join("; ") : true;
  };
})();
