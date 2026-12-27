/* Returned to India: can the NRI rate continue? (tools/nri_return_concession.py). Income-tax Act, 2025, section 217(1) as put in by the
   Finance Act, 2026 (old 115H): investment income from foreign exchange assets other than Indian shares keeps the section 214 rate after the
   person becomes resident, on a written declaration with that year's return, until the asset is sold or turned into money.
   Tax: TB.tax.compute, the 20% income in the 20% bucket (stcg111a). For a resident that bucket would soak up unused basic exemption, which
   section 214 does not give, so when the slab income is below it the sum runs with resident: false (no slab tax then, so no rebate is lost). */
(function () {
  var T = TB.T, Q = TB.eq, M = T.money, SLUG = "returning-nri-continue-concession", LAW = 2026;   // tax year the 2025 Act began
  var NAME = { dep: "Company deposit", deb: "Debentures", gs: "Central government securities", sh: "Shares in an Indian company", no: "Something else" };
  var pos = function (x) { return Math.max(0, +x || 0); };
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var tyL = function (y) { return y + "-" + String(y + 1).slice(2); };
  var draft = "", box = null;

  function calc(v) {
    var y0 = +TB.year().slice(0, 4), yr = +v.yr || y0, start = yr + "-04-01", oth = pos(v.oth), notes = [], hint = [], todo = [], list = [];
    T.list(v, "as").forEach(function (r) {
      var x = { no: list.length + 1, k: NAME[r.ak] ? r.ak : "dep", name: String(r.an || "").trim(), inc: amt(r.ai), end: Q.valid(r.ax) ? r.ax : "", ok: 0 };
      if (!x.inc) return;
      if (x.k === "sh") { x.st = "No"; x.why = "Indian shares are left out"; }
      else if (x.k === "no") { x.st = "No"; x.why = "Not a listed kind of asset"; }
      else if (r.af === "no") { x.st = "No"; x.why = "Not bought with foreign currency"; }
      else if (x.end && Q.before(x.end, start)) { x.st = "No"; x.why = "Sold or cashed before you became resident"; }
      else if (r.aw === "res") { x.st = "Unclear"; x.why = "Bought after you became resident"; x.un = 1; }
      else { x.ok = 1; x.st = "Yes"; x.why = x.end ? "Only until " + Q.words(x.end) : "Until you sell or cash it"; }
      list.push(x);
    });
    if (!list.length) return { empty: true, emptySub: "Enter the year’s income from at least one asset.", n: { can: -1, inc: 0 } };

    var was = v.was !== "no", old = yr < LAW, miss = v.dec === "miss", done = v.dec === "done";
    var sum = function (f) { return list.reduce(function (s, x) { return s + (f(x) ? x.inc : 0); }, 0); };
    var all = sum(function () { return true; }), inc = was ? sum(function (x) { return x.ok; }) : 0, rest = all - inc;
    var tax = function (o) { return TB.tax.compute(Object.assign({ regime: "new", age: 0, year: TB.year(), std: 0 }, o)); };
    var plain = tax({ resident: true, other: oth + all }), slab = oth + rest;
    var kept = inc ? tax({ resident: slab >= plain.basic, other: slab, stcg111a: inc }) : plain;
    var save = plain.total - kept.total, can = was && inc > 0, rate = Q.pc(Q.SP.stcg111a);
    var n = { can: can ? 1 : 0, inc: inc, rest: rest, plain: plain.total, kept: kept.total, save: save, draft: 0 };

    var verdict, sub;
    if (!was) {
      verdict = "The NRI rate <em>can’t continue</em> for you";
      sub = "Section 217(1) is only for someone who was a non-resident Indian in an earlier year.";
    } else if (!can) {
      verdict = list.some(function (x) { return x.un; }) ? "It is <em>not clear</em> that any of this can keep the NRI rate" : "<em>None of this</em> can keep the NRI rate";
      sub = "This income is taxed at your slab rates, like any resident’s. The table shows why for each asset.";
    } else {
      sub = save > 0 ? "At " + rate + " instead of your slab rates, you pay " + M(save) + " less for the year."
        : save < 0 ? "But it would cost " + M(-save) + " more than your slab rates for the year." : "It makes no difference to the year’s tax on these figures.";
      if (miss) { verdict = "The rate <em>may be lost</em>: your return went without the declaration"; sub = "The Act asks for it along with the return for " + tyL(yr) + ". " + sub; }
      else if (done) verdict = "Income of <em>" + M(inc) + "</em> can stay at " + rate;
      else verdict = save < 0 ? "You can keep the NRI rate, but <em>slab rates cost less</em>" : "Income of <em>" + M(inc) + "</em> can stay at " + rate + ", if you declare it";
    }

    if (can) {
      if (!done) hint.push("<b>Think it through first.</b> The declaration runs for every later year until you sell or cash the asset. The Act does not say a resident can withdraw it, so look at your income in later years too.");
      else if (save < 0) hint.push("<b>The rate costs you more this year.</b> The yearly opt-out is written for a non-resident Indian. Ask a chartered accountant whether you have any way out.");
      if (miss) todo.push("Ask a chartered accountant whether a revised return with the declaration can still help. The section does not say.");
      if (v.dec !== "done" && !miss) {
        todo.push("Compare the tax for the next few years, not just this one.");
        if (!old) todo.push("If you go ahead, complete the draft, sign it and give it to the Assessing Officer along with your return for " + tyL(yr) + ".");
        todo.push("Keep a copy and proof that it was received.");
      }
      if (done) todo.push("Keep the declaration and its proof of receipt for as long as you hold the assets.");
      todo.push("Keep the bank papers that show each asset was bought with foreign currency.", "Tell the company or bank paying you that you are now resident.");
    } else todo.push("Report this income at slab rates in your return, and claim any TDS.");
    if (old) notes.push("Your first resident year is before " + tyL(LAW) + ", when the 2025 Act began. Section 115H of the earlier Act (now section 217) covered it. Check what you sent with that return; no draft is shown.");
    if (yr > y0) notes.push("The tax shown uses " + TB.year() + " rates. Those for " + tyL(yr) + " may differ.");
    if (list.some(function (x) { return x.un; })) notes.push("The Act does not say whether an asset bought after you became resident is covered. It is taxed at slab rates here.");
    if (list.some(function (x) { return x.ok && x.k === "dep"; })) notes.push("The deposit must be with an Indian company that is not private. Whether a bank’s deposit counts, or one you renew, is not spelled out.");
    if (list.some(function (x) { return x.ok && x.end; })) notes.push("Enter only the income up to the date an asset was sold or cashed. Later income is at slab rates.");
    if (kept.ti > 2e7) notes.push("Above ₹2 crore the surcharge on this income may be higher than shown.");

    var html = "";
    draft = "";
    if (can && !miss && !done && !old) {
      var gap = "____________________";
      draft = ["DRAFT: MY OWN NOTE, NOT AN OFFICIAL FORM", "", "To: the Assessing Officer, " + gap, "From: " + gap + " (name)", "PAN: " + gap, "Tax year: " + tyL(yr), "",
        "Declaration under section 217(1) of the Income-tax Act, 2025", "",
        "I was a non-resident Indian in tax year " + gap + ". I am assessable as a resident in India for tax year " + tyL(yr) + ".", "",
        "I declare that the provisions of sections 212 to 216 of the Act shall continue to apply to me in relation to the investment income from the foreign exchange assets listed below. None of them is a share in an Indian company.", ""]
        .concat(list.filter(function (x) { return x.ok; }).map(function (x, i) { return (i + 1) + ". " + NAME[x.k] + ": " + (x.name || gap); }))
        .concat(["", "This goes along with my return of income for tax year " + tyL(yr) + ".", "", "Signature: " + gap, "Place and date: " + gap]).join("\n");
      n.draft = 1;
      html = '<h3>Draft to work from</h3><p>Your own note, not an official form. Check it, or have it checked, before you sign.</p><div class="rc-d">' + TB.esc(draft) + "</div>";
    }

    var head = ["Asset", "Can it continue?", "Why", "Income in the year"];
    var rows = list.map(function (x) { return { cls: x.ok && was ? "" : "hi", cells: [x.no + ". " + NAME[x.k], was ? x.st : "No", was ? x.why : "You were not a non-resident Indian", M(x.inc)] }; });
    return {
      verdict: verdict, sub: sub, hint: hint.join("<br>"), html: html, notes: notes, draft: draft,
      rows: can ? [["Income that can stay at " + rate, inc], ["Income at slab rates", rest], ["Year’s tax with the NRI rate", kept.total], ["Year’s tax at slab rates only", plain.total],
        [save < 0 ? "Extra tax with the NRI rate" : "Tax saved with the NRI rate", Math.abs(save)]] : [["Income at slab rates", all], ["Year’s tax", plain.total]],
      table: { head: head, rows: rows },
      work: can ? [["Other income at slab rates", "Yours, plus assets that don’t qualify", slab], ["Tax with the NRI rate", rate + " of " + M(inc) + ", slab rates on " + M(slab) + ", with cess", kept.total],
        ["Tax at slab rates only", "Slab rates on " + M(slab + inc) + ", with any rebate and cess", plain.total], ["Difference", "Second less first", save]] : [],
      next: '<p><b>What to do</b></p><ul class="rc-l"><li>' + todo.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub,
      csv: [head].concat(rows.map(function (r) { return r.cells; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    render: function (r) { if (box) box.hidden = !(r && !r.empty && r.draft); draft = r && !r.empty ? r.draft || "" : ""; },
    init: function () {
      var slot = document.getElementById("tx");
      if (!slot) return;
      box = document.createElement("p"); box.hidden = true;
      var b = document.createElement("button"); b.type = "button"; b.className = "btn ghost"; b.id = "rc-copy"; b.textContent = "Copy the draft";
      b.addEventListener("click", function () { TB.copyText(draft, b); });
      box.appendChild(b); slot.parentNode.insertBefore(box, slot.nextSibling);
    }
  });
})();
