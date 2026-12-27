/* Indian tax residency certificate prep (tools/residency_cert.py): Income-tax Rules, 2026, rule 75(3) and (4). Turns the period a
   foreign payer asks for into Indian tax years, lists what is missing, and writes the visitor's own notes (never a form).
   n.st: 1 ready to apply, 2 things to sort out first, 0 this certificate does not fit. */
(function () {
  var T = TB.T, SLUG = "resident-tax-residency-certificate-prep", MAX = 8;
  var TYP = { ind: "Individual", huf: "Hindu undivided family", co: "Company", firm: "Firm or LLP", oth: "Other" };
  var INC = { int: "Interest", div: "Dividends", fee: "Fees or freelance work", roy: "Royalty", sal: "Salary", pen: "Pension",
    cg: "Gain on selling an asset", biz: "Business profit", oth: "Other" };
  var MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
  var ok = function (s) { return /^\d{4}-\d\d-\d\d$/.test(s || "") && !isNaN(Date.parse(s)); };
  var say = function (s) { return +s.slice(8) + " " + MON[+s.slice(5, 7) - 1] + " " + s.slice(0, 4); };
  var ty = function (s) { return +s.slice(0, 4) - (+s.slice(5, 7) < 4 ? 1 : 0); };
  var tyL = function (y) { return y + "-" + String(y + 1).slice(2); };
  var today = function () { var d = new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); };
  var join = function (a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; };

  function calc(v) {
    var none = { st: -1, years: 0, miss: 0 }, a = v.rq_from, b = v.rq_to;
    if (!ok(a) || !ok(b)) return { empty: true, emptySub: ok(a) ? "Enter the date the period ends." : ok(b) ? "Enter the date the period starts." : "Enter the period the foreign payer asked for.", n: none };
    if (b < a) return { empty: true, emptySub: "Enter an end date on or after the start date.", n: none };
    var y1 = ty(a), y2 = ty(b);
    if (y2 - y1 >= MAX) return { empty: true, emptySub: "Enter a shorter period. This one covers more than " + MAX + " tax years, so check the dates.", n: none };
    var now = today(), ys = [], old = [], open = [], y;
    for (y = y1; y <= y2; y++) { ys.push(tyL(y)); if (y < 2026) old.push(tyL(y)); if (y + 1 + "-03-31" >= now) open.push(tyL(y)); }
    var ctry = String(v.ctry_rq || "").trim().replace(/\s+/g, " ").slice(0, 60), c = ctry ? TB.esc(ctry) : "that country", typ = TYP[v.rq_typ] ? v.rq_typ : "ind", inc = INC[v.rq_inc] || INC.int;
    var notes = [], todo = [], fix = [], many = ys.length > 1;

    var no = v.rq_res === "no" ? "res" : v.rq_dta === "no" ? "dta" : "";
    if (v.rq_pan === "no") fix.push("Get a PAN. Your Assessing Officer is found from it.");
    if (v.rq_pan === "inop") fix.push("Get your PAN working again before you apply.");
    if (v.rq_res === "ns") fix.push("Check your residential status for " + join(ys) + ".");
    if (v.rq_dta === "ns") fix.push("Check whether India has a tax treaty with " + c + ". The certificate is for claiming under one.");
    var papers = [["rq_ask", "The payer’s request, or its own form"], typ === "ind" ? ["rq_days", "Days in India, with passport pages"] : null,
      ["rq_itr", "Latest tax return receipt"], ["rq_adr", "Proof of address in India"]].filter(Boolean);
    var miss = papers.filter(function (p) { return v[p[0]] !== "yes"; });

    var st = no ? 0 : fix.length || miss.length ? 2 : 1, verdict, sub;
    if (no === "res") {
      verdict = "An Indian certificate <em>does not fit</em> your case";
      sub = "Rule 75(3) lets a person resident in India apply. You said you were not resident for the period.";
      todo.push("Ask the tax office of the country you live in for its certificate.", "Tell the payer that you are not tax resident in India.");
    } else if (no === "dta") {
      verdict = "This certificate <em>may not help</em> with " + c;
      sub = "It is issued for claiming under a tax treaty, and you said India has none with " + c + ".";
      todo.push("Ask the payer what it needs the proof for, and whether something else will do.", "If tax is taken there, look at relief in India under section 160 of the Income-tax Act, 2025.");
    } else {
      verdict = "Ask for tax year" + (many ? "s" : "") + " <em>" + join(ys) + "</em>";
      sub = "The period " + say(a) + " to " + say(b) + (many ? " touches " + ys.length + " Indian tax years." : " falls in one Indian tax year.") +
        (fix.length + miss.length ? " You have " + (fix.length + miss.length) + (fix.length + miss.length > 1 ? " things" : " thing") + " to sort out first." : " You look ready to apply.");
      todo = fix.slice();
      if (miss.length) todo.push("Gather: " + miss.map(function (p) { return p[1].charAt(0).toLowerCase() + p[1].slice(1); }).join("; ") + ".");
      todo.push("Fill in Form 42, the application, and send it to your Assessing Officer.", "When the certificate comes in Form 43, check the name, PAN and period before you send it on.");
      if (many) notes.push("Ask the payer whether it needs " + (ys.length === 2 ? "both" : "all " + ys.length) + " tax years, or only the one its payment falls in.");
      if (open.length) notes.push("Tax year " + join(open) + (open.length > 1 ? " are" : " is") + " not over yet. Residence depends on the whole year, so the officer may ask for more or want to wait.");
      if (old.length) notes.push("Form 42 comes from the 2026 rules. For " + join(old) + ", before those rules began, ask the officer which form to use.");
    }
    notes.push("The papers listed are a sensible set, not the official list. Read Form 42 itself for what it asks.");

    var html = "";
    if (!no) {
      var L = ["MY OWN NOTES - NOT A FORM, NOT A CERTIFICATE", "For me to copy from when I fill in Form 42.", "",
        "Who: " + TYP[typ], "Name as on PAN: (write by hand)", "PAN: (write by hand)", "Address in India: (write by hand)", "",
        "Country asking: " + (ctry || "(fill in)"), "Income from there: " + inc, "Payer’s name: (write by hand)", "Period asked for: " + say(a) + " to " + say(b),
        "Indian tax years: " + join(ys), ""];
      if (typ === "ind") L.push("Days in India:");
      if (typ === "ind") ys.forEach(function (k) { L.push("  " + k + ": (count from passport)"); });
      L.push("", "Papers:");
      papers.forEach(function (p) { L.push("  [" + (v[p[0]] === "yes" ? "x" : " ") + "] " + p[1]); });
      L.push("", "Sent to Assessing Officer on: ", "Certificate received on: ");
      html = '<p><b>Your own notes</b></p><p class="small">For you to copy from. Don’t send this to a bank or tax office as proof.</p>' +
        '<textarea id="rq-note" class="rq-m" readonly aria-label="Your own notes">' + TB.esc(L.join("\n")) + '</textarea>' +
        '<p class="rq-k"><button type="button" class="btn ghost small" data-copy-from="rq-note">Copy notes</button></p>';
    }
    var chk = [["PAN", { ok: "Ready", inop: "Fix first", no: "Get one" }[v.rq_pan] || "Ready"],
      ["Resident for the period", { yes: "Yes", ns: "Check", no: "No" }[v.rq_res] || "Yes"],
      ["Tax treaty", { yes: "Yes", ns: "Check", no: "No" }[v.rq_dta] || "Yes"]].concat(papers.map(function (p) { return [p[1], v[p[0]] === "yes" ? "Ready" : "To gather"]; }));
    return {
      verdict: verdict, sub: sub,
      rows: [["Indian tax years in the period", join(ys)], no ? null : ["Application", "Form 42"], no ? null : ["Certificate", "Form 43"], ["Still to sort out", String(fix.length + miss.length)]].filter(function (r) { return r && !(no && r[0] === "Still to sort out"); }),
      table: { head: ["Checklist", "Status"], rows: chk.map(function (r) { return { cls: /^(Ready|Yes)$/.test(r[1]) ? "" : "hi", cells: r }; }) },
      html: html, notes: notes,
      next: '<p><b>What to do</b></p><ul class="rq-l"><li>' + todo.join("</li><li>") + "</li></ul>",
      n: { st: st, years: ys.length, miss: fix.length + miss.length, open: open.length, old: old.length },
      text: T.strip(verdict) + ". " + T.strip(sub)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
