/* Gig worker social security (tools/gig_security.py quotes the Code, PIB and the Karnataka Act).
   out: on a payroll. young: under 16. done: has a number. ask: pays tax or is in PF/ESI (PIB's e-Shram note keeps them out, section 113 does not). maybe: not sure of the work. yes: can register. */
(function () {
  var TB = window.TB, T = TB.T, D = T.data() || {}, SLUG = "gig-social-security-checker";

  function calc(v) {
    var stop = function (s) { return { empty: true, emptySub: s }; };
    var N = function (k) { return Math.max(0, Math.floor(+v[k] || 0)); };
    var age = N("myage"), days = N("days"), need = N("need"), tax = v.tax === "yes", mem = v.mem === "yes", ka = v.st === "KA";
    if (!age) return stop("Enter your age.");
    if (age > 110) return stop("Enter your age in full years.");
    if (days > 366 || need > 366) return stop("Enter days in one year, up to 366.");

    var state = v.work === "pay" ? "out" : v.reg === "yes" ? "done" : age < D.minAge ? "young" : tax || mem ? "ask" : v.work === "dk" ? "maybe" : "yes";
    var X = {
      out: ["You look like <em>an employee</em>, not a gig worker", "A salary slip means a normal job. Ask your employer about PF and ESI instead."],
      done: ["You are <em>already registered</em>", "Keep your details up to date. The new benefits still have to be announced."],
      young: ["You <em>can’t register yet</em>", "The law asks for a completed age of " + D.minAge + "."],
      ask: ["<em>Ask before you register</em>", "The official note on e-Shram leaves out people who " + (tax && mem ? "pay income tax or have PF or ESI." : tax ? "pay income tax." : "have PF or ESI.")],
      maybe: ["If you have no employer, <em>you can register</em>", "It is free. Check first if you are on a payroll: look for a salary slip or a PF number."],
      yes: ["Yes, <em>you can register now</em>", "It is free and done once. The new benefits still have to be announced."]
    }[state];

    var rows = [];
    if (state !== "out") {
      rows.push(["Registration", { done: "Done", young: "From age " + D.minAge, ask: "Not clear for you", maybe: "Open, if you have no employer", yes: "Open to you now" }[state]],
        ["Cost", "Free"], ["New insurance, health and pension schemes", "Not started, as far as we found"]);
      if (days) rows.push(["Days you worked in the year", String(days)]);
      if (need) rows.push(["Days needed, as told to you", need + (days ? days >= need ? ": you have enough" : ": " + (need - days) + " short" : "")]);
      if (ka) rows.push(["Karnataka’s own law", v.work === "app" ? "Your app must send your name to the state board" : "Covers work through an app"]);
    }

    var notes = [];
    if (state === "ask") notes.push("The law itself does not leave you out for this. So the answer may change when the rules are clear.");
    if (state !== "out") {
      if (need) notes.push("We have not checked the number of days you were told. Ask to see the rule.");
      else if (days) notes.push("We could not read the official number of days. Keep your record, so you can show it later.");
      if (v.work === "own") notes.push("The law covers gig workers without an app too. But the money from app companies is worked out on app work.");
      notes.push("Your registration number does not promise a benefit. Each scheme will have its own conditions.");
    }

    var ready = state === "out" ? [] : ["Aadhaar number", "Mobile number, best if linked to Aadhaar", "Your app ID and the city you work in", "Monthly earnings pages from each app"], steps;
    if (state === "out") steps = ["Check your payslip for a PF number and an ESI number.", "No PF or ESI? Ask HR why, in writing.", "Do app work as well? Choose “Through an app” and check again."];
    else if (state === "young") steps = ["Come back when you turn " + D.minAge + ".", "Do not give a wrong age. It must match your Aadhaar."];
    else {
      steps = state === "done" ? ["Log in to e-Shram and check your work, address and mobile number.", "Give your number to every app you work for."]
        : state === "ask" ? ["Ask your app or a Common Service Centre if you can join.", "Ask again if you leave the job or stop paying tax."]
          : ["Go to register.eshram.gov.in, or a Common Service Centre.", "Fill in your work as it is. Save the card with your 12-digit number.", "Give the number to every app you work for."];
      steps.push("Save your earnings page every month.", "Take low-cost life and accident cover now. Do not wait for the new schemes.");
    }

    var L = ["Hello,", "", "I work through your app. My worker ID is [your ID].", "", "Please tell me:", "1. Have you sent my details to e-Shram?" + (state === "done" ? " I have an e-Shram number and can share it." : ""),
      "2. How many days have I worked in this year, by your record?", "3. Which insurance do I have through you, and how do I claim it?"];
    if (ka) L.push("4. Have you sent my details to the Karnataka gig workers’ board? What is my ID?");
    L.push("", "Thank you,", "[Your name]");
    var letter = L.join("\n"), app = v.work === "app" && state !== "young";

    return {
      verdict: X[0], sub: X[1], rows: rows, notes: notes,
      html: (ready.length ? '<p><b>Keep ready</b></p><ul class="gss-l"><li>' + ready.join("</li><li>") + "</li></ul>" : "") +
        (app ? '<p><b>A message you can send to your app</b></p><textarea id="gss-letter" class="gss-m" readonly aria-label="Message you can copy">' + TB.esc(letter) +
          '</textarea><p><button type="button" class="btn ghost small" data-copy-from="gss-letter">Copy the message</button></p>' : ""),
      next: '<p><b>What to do</b></p><ul class="gss-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      csv: [["Item", "Value"], ["Result", T.strip(X[0])]].concat(rows), text: T.strip(X[0]) + ". " + X[1],
      n: { state: state, gap: need && days < need ? need - days : 0, letter: app ? letter : "" }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
