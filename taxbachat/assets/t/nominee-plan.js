/* Nominee check (tools/nomination_planner.py quotes the rules). Names are typed as "Asha 60, Ravi 40": a number at the end of a name is its share.
   Names are escaped, shown in the table and the print only: the copied text and the CSV say "2 people" instead. */
(function () {
  var T = TB.T, K = T.data().kinds, SLUG = "nomination-planner";
  function people(s) {
    return String(s || "").split(/[,;\n]+/).map(function (x) {
      x = x.trim();
      if (!x) return null;
      var m = /^(.*?)[\s:=(-]*(\d+(?:\.\d+)?)\s*(?:%|per ?cent)?\s*\)?$/i.exec(x);
      return m ? { name: m[1].trim() || "[name]", pct: +m[2] } : { name: x, pct: null };
    }).filter(Boolean);
  }
  var num = function (x) { return String(Math.round(x * 100) / 100); };

  function check(r) {
    var k = K[r.npk] || K.bank, st = r.nps || "yes", who = people(r.npn), fix = [], look = [], n = who.length;
    var given = who.filter(function (p) { return p.pct !== null; }).length, sum = who.reduce(function (a, p) { return a + (p.pct || 0); }, 0);
    var mode = n < 2 ? "one" : k.mode === "order" ? "ord" : k.mode === "share" ? "tog" : r.npo || "tog";
    if (st === "no") return { k: k, who: [], mode: "", gap: true, fix: ["No nominee. Ask for the nomination form."], look: [] };
    if (st === "ns") return { k: k, who: who, mode: mode, gap: false, fix: [], look: ["Find out if a nominee is on record."] };
    if (!n) return { k: k, who: [], mode: "", gap: false, fix: [], look: ["Add who is named."] };
    if (k.most && n > k.most) fix.push("You listed " + n + ". The most allowed is " + k.most + ".");
    if (r.npk === "lock" && n > 1 && given) look.push("Shares do not apply here. Only the first living person on the list gets access.");
    if (mode === "tog") {
      if (given && given < n) fix.push("Give a share for each person.");
      else if (given && Math.abs(sum - 100) > 0.001) fix.push("The shares add to " + num(sum) + ", not 100.");
      else if (!given && r.npk === "bank") fix.push("Give each person a share. Without shares that add to 100, it is not valid.");
      else if (!given) look.push(r.npk === "gov" || r.npk === "mf" ? "No shares given, so it is split equally." : "Ask how it is split.");
      if (who.some(function (p) { return p.pct === 0; })) fix.push("Someone has a share of 0.");
    }
    if (mode === "ord" && r.npk === "bank" && given) look.push("Named one after another, so shares do not apply.");
    if (mode === "dk") look.push("Ask the bank if they are named together or one after another.");
    if (n === 1 && given && who[0].pct !== 100) fix.push("One person is named for " + num(who[0].pct) + ", not 100.");
    if (r.npm) look.push("A nominee is under 18. Name an adult to receive it for the child.");
    if (r.npc) look.push("Your family has changed. Check the names are still right.");
    if (r.npk === "gov") look.push("Check if each nominee is marked as owner or as trustee.");
    return { k: k, who: who, mode: mode, gap: false, fix: fix, look: look };
  }

  function calc(v) {
    var L = T.list(v, "np").map(function (r, i) {
      // A row left as it came (registered: yes, with no name typed) is not counted.
      if ((r.nps || "yes") === "yes" && !String(r.npn || "").trim() && !String(r.npl || "").trim()) return null;
      var c = check(r); c.label = String(r.npl || "").trim(); c.i = i + 1; return c;
    }).filter(Boolean);
    if (!L.length) return { empty: true, emptySub: "Choose if a nominee is registered, and enter the names.", n: { total: 0, gaps: 0, fix: 0, look: 0 } };
    var gaps = 0, fix = 0, look = 0, rows = [], csv = [["Account", "Kind", "Nominees", "What to do"]], lines = [];
    L.forEach(function (c) {
      if (c.gap) gaps++; else if (c.fix.length) fix++; else if (c.look.length) look++;
      var todo = c.fix.concat(c.look), txt = todo.join(" ") || "Looks complete.", cnt = c.who.length;
      var who = c.who.map(function (p, j) { return (c.mode === "ord" ? j + 1 + ". " : "") + TB.esc(p.name) + (p.pct !== null && c.mode !== "ord" ? ": " + num(p.pct) + "%" : ""); }).join("<br>") || "Nobody listed";
      var cells = [(c.label ? "<b>" + TB.esc(c.label) + "</b><br>" : "") + c.k.name, who, (c.fix.length ? "<b>Fix:</b> " : c.look.length ? "<b>Check:</b> " : "") + txt];
      rows.push(c.fix.length ? { cls: "hi", cells: cells } : cells);
      csv.push(["Account " + c.i, c.k.name, cnt === 1 ? "1 person" : cnt + " people", txt]);
      lines.push("Account " + c.i + " (" + c.k.name + "): " + txt);
    });
    var bad = gaps + fix, tot = L.length, of = function (n) { return n === 1 ? "1 account" : n + " accounts"; };
    var verdict = gaps ? "<em>" + of(gaps) + "</em> " + (gaps === 1 ? "has" : "have") + " no nominee" : fix ? "<em>" + of(fix) + "</em> " + (fix === 1 ? "needs" : "need") + " a correction"
      : look ? "Nothing is missing, but <em>check " + of(look) + "</em>" : "Every account listed <em>looks complete</em>";
    var parts = [];
    if (gaps && fix) parts.push(of(fix) + " more " + (fix === 1 ? "needs" : "need") + " a correction.");
    if (bad && look) parts.push(of(look) + " to check.");
    parts.push("You listed " + of(tot) + ".");
    var title = String(v.npd || "").trim();
    return {
      verdict: verdict, sub: parts.join(" "),
      table: { cls: "np-t", head: ["Account", "Nominees", "What to do"], rows: rows },
      html: title ? "<p><b>Nominee list: " + TB.esc(title) + "</b>, " + new Date(TB.todayIST() + "T00:00:00Z").toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }) + "</p>" : "",
      hint: "A nominee is not always the owner of the money. Who owns it can depend on the kind of account, your will and the law on heirs.",
      notes: ["This checks what you typed. It can’t see what the bank or fund has on record.", "The printed sheet shows the names. Keep it with your important papers."],
      next: '<p><b>What to do</b></p><ul class="np-l">' + (bad ? "<li>For each account marked Fix, ask for the nomination form or do it in the bank’s or fund’s own app.</li>" : "") +
        "<li>Get an acknowledgment for each change, and check that the name shows on the statement.</li><li>In a joint account, all the holders must sign for a bank or fund nomination.</li><li>Look at the list again after a marriage, birth, separation or death.</li></ul>",
      n: { total: tot, gaps: gaps, fix: fix, look: look, people: L.reduce(function (a, c) { return a + c.who.length; }, 0) },
      share: "I checked which of my accounts have no nominee. Names stay on the page.",
      text: T.strip(verdict) + ". " + parts.join(" ") + "\n" + lines.join("\n"), csv: csv
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
