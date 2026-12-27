/* Deposit insurance: how much of each group of deposits is covered (tools/deposit_cover.py quotes the Act and RBI's questions).
     group   = same bank + same way of holding (own name and a sole owner's business are one; joint = same names in the same order)
     counted = balances - dues to that bank in the same capacity (section 16(3)), not below nil
     insured = the lower of counted and the limit
   Names are only compared with each other in the browser; they are never sent or put in a share link. */
(function () {
  var TB = window.TB, T = TB.T, K = T.data() || {}, SLUG = "deposit-insurance-cover-checker";
  var HOW = { own: "your own name", joint: "joint", child: "child’s account", firm: "firm", trust: "trust", co: "company" };
  var NEED = { child: "the child’s name", firm: "the firm’s name", trust: "the trust’s name", co: "the company’s name" };

  function names(s) {
    return String(s || "").split(/[,;&\/+\n]|\s+and\s+/i).map(function (x) { return x.replace(/\./g, " ").replace(/\s+/g, " ").trim(); }).filter(Boolean);
  }

  function calc(v) {
    var n = { total: null, dues: null, ins: null, un: null, groups: 0 };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var L = K.limit, list = T.list(v, "dep"), used = [], bad = "", G = {}, order = [], out = 0;
    list.forEach(function (r) {
      var bal = r.bal || 0, due = r.due || 0, at = "deposit " + r._i;
      if (bal > 0) used.push(r);
      else if ((due > 0 || String(r.nm || "").trim()) && !bad) bad = "Enter the balance for " + at + ", or clear that row.";
    });
    if (bad) return no(bad);
    if (!used.length) return no("Enter the balance of your first deposit.");
    used.forEach(function (r) {
      var cap = r.cap === "sole" ? "own" : r.cap || "own", nm = names(r.nm), key, label, at = "deposit " + r._i;
      if (r.bk === "nb") { out += r.bal; return; }
      if (cap === "joint" && nm.length < 2) { bad = bad || "Enter all the names on " + at + ", in order, with a comma between them."; return; }
      if (NEED[cap] && !nm.length) { bad = bad || "Enter " + NEED[cap] + " for " + at + ". Initials will do."; return; }
      label = cap === "own" ? HOW.own : HOW[cap] + ": " + (cap === "joint" ? nm.join(", then ") : nm.join(", "));
      key = [r.bk || "1", cap, cap === "own" ? "" : nm.join("|").toLowerCase()].join("#");
      if (!G[key]) { G[key] = { bk: r.bk || "1", label: label, bal: 0, due: 0, own: cap === "own" }; order.push(key); }
      G[key].bal += r.bal; G[key].due += r.due || 0;
    });
    if (bad) return no(bad);
    order.sort(function (a, b) { return +G[a].bk - +G[b].bk; });
    var tot = out, dues = 0, ins = 0, un = out, over = [], left = false, csv = [["Where and how", "Total", "Dues taken first", "Insured", "Not insured"]];
    var body = order.map(function (k) {
      var g = G[k], d = Math.min(g.due, g.bal), net = g.bal - d, i = Math.min(net, L), u = net - i, name = "Bank " + g.bk + ", " + g.label;
      tot += g.bal; dues += d; ins += i; un += u;
      if (g.due > g.bal) left = true;
      if (u > 0) over.push([name, u]);
      csv.push([name, g.bal, d, i, u]);
      return [name, g.bal, d, i, u];
    });
    if (out) { body.push(["Not a bank", out, 0, 0, out]); csv.push(["Not a bank", out, 0, 0, out]); }
    n = { total: tot, dues: dues, ins: ins, un: un, groups: order.length };

    var head = ["Where and how", "Total"].concat(dues ? ["Dues taken first"] : [], ["Insured", "Not insured"]);
    var html = '<h3>Bank by bank</h3><div class="tscroll"><table class="tt dc-t"><thead><tr><th>' + head.join("</th><th>") + "</th></tr></thead><tbody>" + body.map(function (r) {
      return "<tr><td>" + TB.esc(r[0]) + "</td><td>" + T.money(r[1]) + "</td>" + (dues ? "<td>" + T.money(r[2]) + "</td>" : "") + "<td>" + T.money(r[3]) + "</td><td>" + T.money(r[4]) + "</td></tr>";
    }).join("") + "</tbody></table></div>";

    var rows = [["Total you typed", T.money(tot)]], notes = [], steps = [];
    if (dues) rows.push(["Dues the bank can take first", T.money(dues)]);
    rows.push(["Insured", T.money(ins)], ["Not insured", T.money(un)], ["Limit for each group", T.money(L) + ", interest included"]);
    if (dues) notes.push("The bank can take what you owe it out of your deposit first. The insurance counts only what is left.");
    if (left) notes.push("Your dues are more than your deposit in at least one place. You would still owe the rest.");
    if (out) notes.push("Deposit insurance is for banks. Money with a company or a primary co-operative society is not covered.");
    if (order.some(function (k) { return !G[k].own; })) notes.push("The names must match the bank’s records. Type a name the same way each time, or this page will treat it as someone else’s.");
    if (over.length) {
      over.forEach(function (o) { steps.push(TB.esc(o[0]) + ": " + T.money(o[1]) + " is above the limit."); });
      steps.push("Money in your name in another bank has its own limit. So does a joint account.");
      steps.push('Before you move an FD, <a href="' + TB.base + 'fd-break-or-loan-calculator/">check what early closing costs</a>.');
    } else steps.push("Check again when an FD grows. Interest counts towards the limit too.");
    steps.push("Keep your FD receipts and statements, and keep your phone number and address with the bank up to date.");

    var verdict = un > 0 ? "<em>" + T.money(ins) + "</em> of your " + T.money(tot) + " is insured" : dues ? "All that is left after dues, <em>" + T.money(ins) + "</em>, is insured" : "All <em>" + T.money(ins) + "</em> is insured";
    var sub = un > 0 ? T.money(un) + " is not covered if the bank fails." + (over.length ? " That does not mean it is lost, but there is no fixed amount or date for it." : "")
      : "Each group of your deposits is within the limit of " + T.money(L) + ".";
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes, html: html,
      next: '<p><b>What to do</b></p><ul class="dc-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: csv
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
