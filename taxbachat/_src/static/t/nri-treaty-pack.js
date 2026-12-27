/* NRI treaty papers (tools/nri_treaty_pack.py). Section 159(8) of the Income-tax Act, 2025: a residence certificate from the foreign
   government plus the prescribed details (rule 75, Form 41; Form 41A from 4 December 2026 for gains on investments made before April 2017,
   from published summaries). Each paper is Ready, Missing or Check. The summary is a plain cover note, never a copy of the form. */
(function () {
  var T = TB.T, Q = TB.eq, SLUG = "nri-treaty-paper-pack", NEWRULE = "2026-12-04";
  var TYPE = { int: "Interest", div: "Dividends", roy: "Royalty", fts: "Fees for technical services", old: "Gain on an investment made before April 2017",
    "new": "Gain on an investment made from April 2017", oth: "Other income" };
  var SHOW = [["s_nm", "your name"], ["s_st", "your status"], ["s_tn", "your tax number"], ["s_ad", "your address"], ["s_pr", "the period it covers"]];
  var sheet = "", box = null;

  function calc(v) {
    var C = T.data().countries, ctry = C[v.ctry], none = { ready: -1, missing: 0, check: 0 };
    if (!ctry) return { empty: true, emptySub: "Choose the country you are tax resident in.", n: none };
    if (v.nr === "no") return { verdict: "These papers are for <em>non-residents</em>", sub: "Section 159(8) asks them of someone who is not resident in India. As a resident you claim credit for tax paid abroad instead.",
      rows: [], notes: [], next: '<p><b>What to do</b></p><ul class="tp-l"><li>Use the foreign tax credit calculator for tax paid abroad.</li></ul>', n: none, text: "Treaty papers for a non-resident payee: not needed by a resident of India." };
    var typ = TYPE[v.typ] ? v.typ : "int", pd = Q.valid(v.pd) ? v.pd : "", cf = Q.valid(v.cf) ? v.cf : "", ct = Q.valid(v.ct) ? v.ct : "", fd = Q.valid(v.fd) ? v.fd : "";
    var has = v.trc === "yes", form = typ === "old" ? "Form 41A" : "Form 41", items = [], notes = [], covers = -1;
    var add = function (name, st, what) { items.push([name, st, what]); };

    if (!has) add("Residence certificate", "Missing", "Apply to the tax office of the country you live in. It can take weeks.");
    else if (v.by === "prv") add("Residence certificate", "Missing", "It must come from the government of that country. Ask its tax office for one.");
    else add("Residence certificate", "Ready", "Send a copy, keep the original.");
    if (has && v.by !== "prv") {
      if (cf && ct && Q.before(ct, cf)) add("Dates on the certificate", "Check", "The last date is before the first. Check the two dates.");
      else if (!cf || !ct || !pd) add("Dates on the certificate", "Check", "Fill in the payment date and both dates of the certificate to compare them.");
      else {
        covers = !Q.before(pd, cf) && !Q.before(ct, pd) ? 1 : 0;
        if (covers) add("Dates on the certificate", "Ready", "It covers " + Q.words(pd) + ". For a payment after " + Q.words(ct) + " you may need a new one.");
        else add("Dates on the certificate", "Missing", "It runs " + Q.words(cf) + " to " + Q.words(ct) + ", so it does not cover " + Q.words(pd) + ". Ask for one that does.");
      }
      var gone = SHOW.filter(function (s) { return !v[s[0]]; }).map(function (s) { return s[1]; });
      if (gone.length) add("Details on the certificate", "Check", "You did not tick " + gone.join(", ") + ". Give these in the form and to the payer, and ask if a fuller certificate is needed.");
      else add("Details on the certificate", "Ready", "It shows all five details on this list.");
    }
    if (v.f41 !== "yes") add(form, "Missing", "File it on the e-filing portal after you have the certificate. It is online only.");
    else if (!fd) add(form, "Check", "Fill in the date you filed it, and keep the acknowledgement.");
    else if (Q.before(fd, NEWRULE)) add(form, "Check", "You filed before 4 December 2026, when the rule and form are reported to have changed. Ask the payer if it still accepts it.");
    else add(form, "Ready", "Send the payer the acknowledgement.");
    if (v.pan === "no") add("Details in place of a PAN", "Check", typ === "oth" ? "Rule 217 does not name this kind of income. Ask the payer if you need a PAN to avoid a higher rate."
      : "Give the payer your name, e-mail, phone number, address abroad, certificate and tax number, or a higher rate can apply.");
    else add("PAN", "Ready", "Give the payer the number.");
    if (v.pe === "yes") add("Place of business in India", "Check", "The treaty may let India tax this income differently. Ask a chartered accountant before you claim the lower rate.");
    else if (v.pe === "ns") add("Place of business in India", "Check", "Settle this first. Payers usually want a signed letter about it.");
    else add("Letter: no place of business in India", "Check", "Not in the section, but payers usually ask. Ask for its wording.");
    if (typ === "new") add("Papers for the gain", "Check", "Summaries of the December 2026 rule say this kind of gain needs more papers with Form 41. See the list in the form.");

    var cnt = function (s) { return items.filter(function (x) { return x[1] === s; }).length; }, miss = cnt("Missing"), check = cnt("Check"), ready = cnt("Ready");
    var first = items.filter(function (x) { return x[1] === "Missing"; })[0];
    var verdict = miss ? "<em>" + miss + (miss === 1 ? " paper" : " papers") + "</em> still missing" : check ? "Nothing missing, <em>" + check + (check === 1 ? " point" : " points") + "</em> to check" : "Your papers look <em>ready</em>";
    var sub = miss ? "Start with this: " + first[0].charAt(0).toLowerCase() + first[0].slice(1) + ". " + first[2] : "Send them before the payment, so the payer can act on them.";
    if (first && /^(Form|PAN)/.test(first[0])) sub = "Start with this: " + first[0] + ". " + first[2];
    notes.push("The rule and form for treaty relief are reported to have changed on 4 December 2026. We have not read that notification, so go by what the portal shows you.");
    notes.push("Having every paper does not settle that the treaty applies. The payer and the tax office can still ask questions.");

    var tx = function (k) { return String(v[k] || "").trim() || "____________________"; };
    sheet = ["MY SUMMARY FOR THE PAYER (my own note, not an official form)", "", "To: " + tx("pyr"), "From: " + tx("nm"), "Contact: " + tx("con"), "",
      "I live in: " + (v.ctry === "ZZ" ? "____________________" : ctry), "My address there: " + tx("adr"), "My tax number there: " + tx("tin"), "",
      "Payment: " + TYPE[typ] + (pd ? ", due " + Q.words(pd) : ""), "I am asking you to deduct tax at the treaty rate, if it is lower.", "", "Papers with this note:",
      "- Residence certificate: " + (has && v.by !== "prv" ? "attached" + (cf && ct ? ", for " + Q.words(cf) + " to " + Q.words(ct) : "") : "to follow"),
      "- " + form + ": " + (v.f41 === "yes" ? "filed" + (fd ? " on " + Q.words(fd) : "") + ", acknowledgement attached" : "to follow"),
      "- PAN: " + (v.pan === "no" ? "I do not have one" : "____________________"), "", "Please tell me if you need anything else.", "", "Date: ____________________"].join("\n");

    return {
      verdict: verdict, sub: sub,
      rows: [["Ready", ready + " of " + items.length], ["Missing", String(miss)], ["To check", String(check)]],
      table: { head: ["Paper or detail", "Status", "What to do"], rows: items.map(function (x) { return { cls: x[1] === "Ready" ? "" : "hi", cells: x }; }) },
      html: '<h3>Summary to send with your papers</h3><p>A cover note in your own words. It does not replace the form.</p><div class="tp-s">' + TB.esc(sheet) + "</div>",
      notes: notes, sheet: sheet,
      next: '<p><b>What to do</b></p><ul class="tp-l"><li>' + ["Ask the payer for its own list and its last date for papers.", "Fill the gaps in the summary before you send it.",
        "Keep a copy of everything you send."].join("</li><li>") + "</li></ul>",
      n: { ready: ready, missing: miss, check: check, covers: covers },
      text: "Treaty papers for " + TYPE[typ].toLowerCase() + ": " + ready + " ready, " + miss + " missing, " + check + " to check.",
      csv: [["Paper or detail", "Status", "What to do"]].concat(items)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    render: function (r) { sheet = r && !r.empty ? r.sheet || "" : ""; if (box) box.hidden = !sheet; },
    init: function () {
      var slot = document.getElementById("tx");
      if (!slot) return;
      box = document.createElement("p"); box.hidden = true;
      var b = document.createElement("button"); b.type = "button"; b.className = "btn ghost"; b.id = "tp-copy"; b.textContent = "Copy the summary";
      b.addEventListener("click", function () { TB.copyText(sheet, b); });
      box.appendChild(b); slot.parentNode.insertBefore(box, slot.nextSibling);
    }
  });
})();
