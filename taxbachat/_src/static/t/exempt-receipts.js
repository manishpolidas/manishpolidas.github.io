/* Exempt receipt finder (tools/exempt_receipts.py, which holds the entries and the Gazette pages). Search by word or
   pick a receipt; with the answer to "do the conditions hold?" the result is exempt, taxable or unclear. NPS limits
   (Schedule II Sl. No. 6: 60% of the amount payable on closure; Schedule III Sl. No. 4: 25% of own contributions) are
   in the entries as cap; gratuity, leave encashment, life insurance and gifts point to the pages that work them out. */
(function () {
  var T = TB.T, M = T.money, SLUG = "exempt-receipt-finder";
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  function entries() { var d = T.data() || {}; return d.entries || []; }
  function words(s) { return String(s || "").toLowerCase().replace(/[^a-z0-9 ]+/g, " ").split(" ").filter(function (w) { return w.length > 1; }); }
  function match(E, q) {
    var ws = words(q);
    if (!ws.length) return [];
    return E.filter(function (e) {
      var hay = " " + words(e.n + " " + e.kw).join(" ") + " ";
      return ws.every(function (w) { return hay.indexOf(" " + w) >= 0; });
    });
  }
  function cite(e) { return e.ref + (e.pg ? " (Gazette page " + e.pg + ")" : "") + (e.old ? ", old " + e.old : ""); }

  function calc(v) {
    var E = entries(), q = v.q || "", hits = match(E, q), e = null;
    for (var i = 0; i < E.length; i++) if (E[i].k === v.kind) e = E[i];
    if (!e && hits.length === 1) e = hits[0];
    if (!e) {
      if (!String(q).trim()) return { empty: true, n: { matches: 0 } };
      if (!hits.length) return { empty: true, emptySub: "Search found nothing on this page. Try another word, or choose from the list.", n: { matches: 0 } };
      return {
        verdict: hits.length + " receipts match",
        sub: "Choose one from the list to see whether it is exempt.",
        notes: hits.map(function (h) { return "<b>" + h.n + "</b>: " + cite(h) + "."; }),
        n: { matches: hits.length, status: "" }
      };
    }
    var amt = v.amt > 0 ? v.amt : 0, ok = v.ok || "unk", status, exempt = 0, notes = [], cap = e.cap;
    if (e.calc) status = "depends";
    else if (!e.cond.length || ok === "yes") status = "exempt";
    else if (ok === "no") status = "taxable";
    else status = "unclear";

    if (status === "exempt") {
      exempt = amt;
      if (cap) {
        var base = v.base > 0 ? v.base : 0;
        if (base > 0) exempt = Math.min(amt, Math.round(base * cap[0] / 100));
        else { status = "unclear"; notes.push("Enter the amount the limit is a share of (" + cap[1].toLowerCase() + ") to work out the exempt part: up to " + cap[0] + "% of it."); }
      }
    }
    if (status === "unclear") exempt = 0;
    var taxable = status === "taxable" ? amt : (status === "exempt" ? Math.max(0, amt - exempt) : 0);

    var head = { exempt: "Exempt", taxable: "Taxable", unclear: "Unclear", depends: "Depends: worked out on another page" }[status];
    if (status === "exempt" && taxable > 0) head = "Partly exempt";
    var verdict = head + ": <em>" + e.n + "</em>";
    var sub = status === "exempt" ? (taxable > 0 ? M(exempt) + " is left out of your income; " + M(taxable) + " is income." : "Left out of your income under " + e.ref + ", in both regimes.")
      : status === "taxable" ? "The conditions do not hold, so the exemption does not apply. " + (e.no || "")
      : status === "depends" ? "Part or all of it may be exempt. " + a(e.link[0], e.link[1]) + "."
      : "Exempt only if every condition below holds. Check each against your letter or order.";

    notes.push("Entry: " + cite(e) + ".");
    if (e.cond.length) notes.push("Conditions: " + e.cond.join(" "));
    else notes.push("The Act sets no condition for this entry.");
    if (status === "taxable" && e.no === "") notes.push("Check how it is taxed with a chartered accountant.");
    if (status === "unclear" && e.no) notes.push("If a condition fails: " + e.no);
    notes.push("Keep the letter, order or statement that shows what the payment is.");

    var nx = [[e.link[0], e.link[1]]];
    if (taxable > 0) nx.push(["income-tax-calculator", "Your whole tax for the year"]);
    nx.push(["money-arrived-note", "A large sum arrived: is it taxed, and a note"]);
    var r = {
      verdict: verdict, sub: sub, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: { matches: hits.length, status: status, exempt: exempt, taxable: taxable, kind: e.k },
      text: e.n + ": " + head.toLowerCase() + " (" + e.ref + ")" + (amt ? "; exempt " + M(exempt) + ", taxable " + M(taxable) : "") + ".",
      csv: [["Item", "Value"], ["Receipt", e.n], ["Entry", e.ref], ["Result", head], ["Amount", amt], ["Exempt", exempt], ["Taxable", taxable]]
    };
    if (amt) r.rows = [["Amount received", amt], ["Exempt", exempt], ["Taxable", taxable]];
    return r;
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
