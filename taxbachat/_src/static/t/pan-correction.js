/* PAN correction guide (tools/pan_correction.py quotes rule 158 and section 262). The paper is checked against the rule's
   table for a new PAN: columns identity, address, date of birth. Nothing is typed; no PAN is asked for. */
(function () {
  var TB = window.TB, T = TB.T, K = T.data() || {}, SLUG = "pan-correction-guide";
  var COL = { name: 2, newname: 2, father: 2, photo: 2, addr: 3, dob: 4 };
  var KIND = { 2: "identity", 3: "address", 4: "date of birth" };
  var LAB = { name: "name", newname: "name", dob: "date of birth", father: "parent’s name", addr: "address", photo: "photo or signature" };
  var find = function (k) { return (K.proof || []).filter(function (p) { return p[0] === k; })[0]; };

  function calc(v) {
    var n = { state: "", fits: "", col: 0 };
    var w = v.what || "pick", org = v.who === "org", aad = v.aad || "yes";
    if (w === "pick") return { empty: true, emptySub: "Choose what is wrong on your PAN.", n: n };
    var rows = [], notes = [], steps = [], verdict, sub, col = COL[w], p = find(v.doc);
    var go = "Type www.incometax.gov.in yourself and use its link to Protean or UTIITSL, the two PAN services.";

    if (w === "two") {
      n.state = "two";
      verdict = "Keep one, <em>give up the other</em>";
      sub = "The law does not let anyone hold two PANs.";
      steps.push("Keep the PAN used in your returns, your bank and Aadhaar.", "Ask a PAN service or your Assessing Officer to cancel the other one. Keep the receipt.", "Give the PAN you keep to anyone who has the other.");
      notes.push("A penalty is possible for holding two. If returns or large deals used both, see a tax professional first.");
    } else if (w === "lost") {
      n.state = "lost";
      verdict = "Ask for a <em>reprint</em>, not a new PAN";
      sub = "Your PAN is still yours when the card is lost. Never apply for a new number.";
      steps.push(go, "Choose a reprint of the card with no change in details.", "Need the number today? Look at your Form 16 or an old return.");
      notes.push("Card stolen? You may want to report it to the police, and watch your loans and tax records for things that are not yours.");
    } else {
      n.col = org ? 0 : col;
      var fixAad = !org && aad === "no" && (w === "name" || w === "newname" || w === "dob");
      n.state = fixAad ? "aadhaar" : "fix";
      if (fixAad) {
        verdict = "Fix your <em>Aadhaar first</em>";
        sub = "PAN and Aadhaar must match on your " + LAB[w] + ". Correct Aadhaar with UIDAI, then ask for the PAN change.";
        steps.push("Correct your Aadhaar with UIDAI.");
      } else {
        verdict = "Ask for a <em>PAN correction</em>";
        sub = "Change only the " + LAB[w] + ". Your PAN number stays the same.";
      }
      if (!org && aad === "ns") steps.push("Look at your Aadhaar first. The name and date of birth should match your PAN after the change.");
      rows.push(["What to change", LAB[w].charAt(0).toUpperCase() + LAB[w].slice(1)]);
      if (org) {
        rows.push(["Proof", "The registration paper or deed with the right detail"]);
        if (w === "dob") notes.push("For a firm or company this is the date it was formed.");
        notes.push("The papers differ for each kind of body. The form lists them.");
      } else {
        var good = K.proof.filter(function (x) { return x[col]; }).map(function (x) { return x[1]; });
        if (p) {
          n.fits = p[col] ? "yes" : "no";
          rows.push(["Your paper", p[1]], ["Listed as proof of " + KIND[col] + "?", p[col] ? "Yes" : "No"]);
          if (!p[col]) notes.push("On the official list for a new PAN, that paper does not prove " + KIND[col] + ". These do: " + good.join("; ") + ".");
        } else {
          n.fits = "none";
          rows.push(["Papers listed as proof of " + KIND[col], good.slice(0, 4).join("; ") + (good.length > 4 ? ", and more below" : "")]);
        }
        if (w === "newname") notes.push("Also keep a paper that links the old name to the new one, such as a marriage certificate or a Gazette notice. The form says which it takes.");
        if (w === "father") notes.push("We found no official list for a parent’s name. Use a paper that prints it, such as a passport or Class 10 certificate.");
        if (w === "photo") notes.push("The form tells you how to give the new photo and signature.");
      }
      rows.push(["Fee", "Shown before you pay. We could not confirm it"]);
      steps.push(go, "Choose a change or correction of PAN details, not a new PAN.", "Attach the proof, pay the fee it shows, and keep the receipt number.");
      if (w === "addr") steps.push("Update the address in your profile on the income tax portal too.");
      else if (w !== "photo") steps.push("Once it is done, update your bank, employer, EPF and investments to match.");
      if (w === "addr") notes.push("The law asks you to tell your Assessing Officer when this address changes.");
      notes.push("Stuck? The income tax portal lists " + K.tin + " for PAN applications and updates.");
    }
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      next: '<p><b>What to do</b></p><ul class="pc-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
