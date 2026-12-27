/* Donation statement and certificate desk (tools/ngo_donation_desk.py). Income-tax Act, 2025, sections 354(1)(e) to (g) and 429; rule 190 of the
   Income-tax Rules, 2026. CSV and dates: TB.cgi (static/t/cgi-core.js), loaded first.
   PRIVACY: the list is other people's personal data. Nothing here writes to storage or a link; text, share and csv carry row numbers only. Donor
   names appear in one place, the per-donor table on the page, with the ID cut to its last four characters. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc, C = TB.cgi, SLUG = "donation-statement-and-certificate-desk", D = T.data() || {}, SHOW = 200;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function words(s) { return +s.slice(8) + " " + MON[+s.slice(5, 7) - 1] + " " + s.slice(0, 4); }
  function good(s) { var t = Date.parse(s + "T00:00:00Z"); return /^\d{4}-\d{2}-\d{2}$/.test(s || "") && !isNaN(t) && new Date(t).toISOString().slice(0, 10) === s; }
  function gap(a, b) { return Math.round((Date.parse(b + "T00:00:00Z") - Date.parse(a + "T00:00:00Z")) / 864e5); }
  function many(n, one, more) { return n + " " + (n === 1 ? one : more || one + "s"); }
  function clean(x) { return String(x == null ? "" : x).replace(/\s+/g, " ").trim(); }

  // The columns, by their names. "ID type" is looked for before "ID number", and both before the plain name.
  var COLS = [["type", /\bid\w*\s*(type|code|kind)|type of id/], ["id", /\bpan\b|aadha+r|\bid\b|identification|\bid ?(no|number)/], ["addr", /address/],
    ["date", /date/], ["amt", /amount|\bamt\b|rupees|\binr\b|₹/], ["mode", /mode|paid by|payment/], ["nat", /nature|donation type|type of donation|corpus/], ["name", /name|donor/]];
  function heads(row) {
    var m = {};
    row.forEach(function (c, i) {
      c = clean(c).toLowerCase().replace(/_/g, " ");
      for (var k = 0; k < COLS.length; k++) if (COLS[k][1].test(c)) { if (m[COLS[k][0]] == null) m[COLS[k][0]] = i; return; }
    });
    return m;
  }
  function modeOf(s) {
    s = s.toLowerCase();
    if (!s) return "";
    if (/kind|goods/.test(s)) return "kind";
    if (/cash/.test(s) && !/non|other than|cashless/.test(s)) return "cash";
    return /bank|upi|neft|rtgs|imps|cheque|check|chq|draft|\bdd\b|card|online|transfer|electronic|net|ecs|nach|wallet|cashless|non|other/.test(s) ? "bank" : "?";
  }
  // What is wrong with an ID: "" if nothing. Patterns only: whether it is the donor's own cannot be seen here.
  function idProblem(id, type) {
    var t = type.toLowerCase(), pan = /^[A-Z]{5}\d{4}[A-Z]$/, aad = /^[2-9]\d{11}$/;
    if (!id) return "No ID number";
    if (/^\d(\.\d+)?E\+?\d+$/i.test(id)) return "The spreadsheet shortened the ID number. Format the column as text";
    if (/\bpan\b|permanent/.test(t)) return pan.test(id) ? "" : "PAN is not 5 letters, 4 digits and 1 letter";
    if (/aadha/.test(t)) return aad.test(id) ? "" : "Aadhaar number is not 12 digits, or starts with 0 or 1";
    if (!t && !pan.test(id) && !aad.test(id)) return "ID looks like neither a PAN nor an Aadhaar number. Check it, or name its type";
    return "";
  }

  function read(text, y) {
    var rows = C.csv(text).rows, h = -1, m = {}, i;
    for (i = 0; i < Math.min(rows.length, 20) && h < 0; i++) { m = heads(rows[i]); if (m.name != null && m.amt != null) h = i; }
    if (h < 0) return { bad: "head" };
    var o = { rows: 0, bad: [], look: [], total: 0, cash: 0, kind: 0, donors: [], badRows: 0, noName: 0, missing: [] }, by = {}, seen = {}, ids = {};
    ["id", "addr", "date", "mode"].forEach(function (k) { if (m[k] == null) o.missing.push({ id: "ID number", addr: "address", date: "date", mode: "mode" }[k]); });
    for (i = h + 1; i < rows.length; i++) {
      var r = rows[i], g = function (k) { return m[k] == null ? "" : clean(r[m[k]]); };
      if (!r.some(function (c) { return clean(c); })) continue;
      var name = g("name"), id = g("id").replace(/[\s-]/g, "").toUpperCase(), amt = C.num(g("amt"));
      if (/^(grand |sub ?)?total\b/i.test(name || clean(r[0])) && !id) continue;
      var line = i + 1, probs = [], look = [], type = g("type"), addr = g("addr"), mode = modeOf(g("mode")), nat = g("nat"), iso = "";
      o.rows++;
      if (!name) probs.push("No donor name");
      if (!name && !addr) o.noName++;
      if (m.id != null) { var ip = idProblem(id, type); if (ip) probs.push(ip); }
      if (m.addr != null && !addr) probs.push("No address");
      if (m.date != null) {
        var dn = C.date(g("date")); iso = dn == null ? "" : C.iso(dn);
        if (!g("date")) probs.push("No date"); else if (!iso) probs.push("Date can’t be read. Use a form like 10/06/2026");
        else if (iso < y + "-04-01" || iso > (y + 1) + "-03-31") probs.push("Date is outside the year chosen");
      }
      if (amt == null || !(amt > 0)) { probs.push(g("amt") ? "Amount is not a number above zero" : "No amount"); amt = 0; }
      if (m.mode != null) { if (!mode) probs.push("No mode of payment"); else if (mode === "?") look.push("Mode is not cash, kind or a bank mode"); }
      o.total += amt;
      if (mode === "cash") { o.cash += amt; if (amt > D.cash) look.push("Cash over " + M(D.cash) + ": the donor gets no deduction"); }
      if (mode === "kind") { o.kind += amt; look.push("Gift in kind: the donor gets no deduction"); }
      var who = id || name.toLowerCase(), same = [who, iso || g("date"), amt, mode, nat.toLowerCase()].join("|");
      if (who && amt) { if (seen["=" + same]) look.push("Same donor, date and amount as row " + seen["=" + same]); else seen["=" + same] = line; }
      if (id && name) {
        var nk = name.toLowerCase().replace(/[^\p{L}\p{N}]/gu, "");
        if (!ids["=" + id]) ids["=" + id] = { nk: nk, line: line }; else if (ids["=" + id].nk !== nk) look.push("Same ID as row " + ids["=" + id].line + ", but another name");
      }
      if (probs.length) { o.badRows++; o.bad.push([line, probs.join(". ")]); }
      if (look.length) o.look.push([line, look.join(". ")]);
      if (who) {   // rule 190(3)(a): add up the gifts of the same nature from one person
        var key = "=" + who + "|" + nat.toLowerCase();
        if (!by[key]) { by[key] = { name: name || "No name", id: id, nat: nat, n: 0, amt: 0 }; o.donors.push(by[key]); }
        by[key].n++; by[key].amt += amt;
      }
    }
    return o;
  }

  function calc(v) {
    var text = String(v.csv || ""), typed = v.tot > 0 ? Math.round(v.tot) : 0, has = !!text.trim(), L = null;
    if (!has && !typed) return { empty: true, emptySub: "Add your donor list, or type your total donations." };
    var y = v.fy === "2025-26" ? 2025 : 2026, old = y === 2025, F1 = old ? "Form 10BD" : "Form 113", F2 = old ? "Form 10BE" : "Form 114";
    if (has) {
      if (/^(%PDF|PK\x03\x04)/.test(text)) return { empty: true, emptySub: "Choose a CSV file. In your spreadsheet, use Save as, then CSV." };
      L = read(text, y);
      if (L.bad === "head") return { empty: true, emptySub: "Add a first line with column names. Name and Amount are needed." };
      if (!L.rows) return { empty: true, emptySub: "Add at least one donation under the column names." };
    }
    var today = good(v._today) ? v._today : TB.todayIST(), due = (y + 1) + "-05-31", total = L ? Math.round(L.total * 100) / 100 : typed;
    var sd = good(v.sd) ? v.sd : today, cd = good(v.cd) ? v.cd : today;
    var early = good(v.sd) && sd <= (y + 1) + "-03-31";
    var ds = Math.max(0, gap(due, sd)), dc = Math.max(0, gap(due, cd)), cap = function (d) { return Math.min(d * D.fee, total); };
    var fs = cap(ds), fc = cap(dc), low = Math.max(fs, fc), high = fs + fc;
    var n = { rows: L ? L.rows : 0, badRows: L ? L.badRows : 0, look: L ? L.look.length : 0, donors: L ? L.donors.length : 0, total: total, cash: L ? L.cash : 0,
      daysS: ds, daysC: dc, feeS: fs, feeC: fc, low: low, high: high };
    var o = { n: n, notes: [], hint: "" };

    var feeSay = low ? (high > low ? "Late fee: " + M(low) + ", or " + M(high) + " if both are charged." : "Late fee: " + M(low) + ".") : "No late fee on these dates.";
    if (L) o.verdict = L.badRows ? "<em>" + many(L.badRows, "row") + "</em> of " + L.rows + " to fix before you file" : "<em>No mistakes found</em> in " + many(L.rows, "row");
    else o.verdict = low ? "Late fee: <em>" + M(low) + "</em>" + (high > low ? " to <em>" + M(high) + "</em>" : "") : "<em>No late fee</em> on these dates";
    o.sub = (L ? feeSay + " " : "") + "Both " + F1 + " and " + F2 + " " + (due < today ? "were" : "are") + " due by " + words(due) + ".";
    if (L && L.look.length) o.hint = "<b>" + many(L.look.length, "more row") + " to look at.</b> They may be right, but check them.";

    o.rows = [["Total donations", M(total)], L ? ["Donors, counted once for each kind of gift", String(L.donors.length)] : null, L && L.cash ? ["Of this, in cash", M(L.cash)] : null,
      L && L.kind ? ["Of this, in kind", M(L.kind)] : null, ["Fee for the statement", M(fs) + (ds ? ", " + many(ds, "day") + " late" : "")],
      ["Fee for the certificates", M(fc) + (dc ? ", " + many(dc, "day") + " late" : "")]];
    var all = L ? L.bad.map(function (x) { return [x[0], "Fix", x[1]]; }).concat(L.look.map(function (x) { return [x[0], "Check", x[1]]; })) : [];
    all.sort(function (a, b) { return a[0] - b[0]; });
    if (all.length) o.table = { head: ["Row", "", "What we found"], rows: all.slice(0, SHOW).map(function (x) { return { cls: x[1] === "Fix" ? "hi" : "", cells: [String(x[0]), x[1], x[2]] }; }) };
    if (L && L.donors.length) {
      o.html = "<h3>Total for each donor</h3>" + T.table({ head: ["Donor", "ID ends", "Nature", "Gifts", "Total"], rows: L.donors.slice(0, SHOW).map(function (d) {
        return [esc(d.name), d.id ? esc(d.id.slice(-4)) : "None", esc(d.nat || "–"), String(d.n), M(d.amt)];
      }) }) + (L.donors.length > SHOW ? '<p class="small">Showing the first ' + SHOW + " of " + L.donors.length + ".</p>" : "");
    }
    if (ds || dc) o.work = [
      ["Statement: days late", "From the day after " + words(due) + " to " + words(sd), String(ds)], ["Fee", M(D.fee) + " a day, not more than the donations of " + M(total), fs],
      ["Certificates: days late", "To " + words(cd), String(dc)], ["Fee", "The same rate and limit", fc]];

    if (all.length > SHOW) o.notes.push("The table shows the first " + SHOW + " of " + all.length + " entries. The download has all of them.");
    if (L) o.notes.push("Row 1 is the first line of your file. Donor names and IDs are not in the copied text or the download.");
    if (L && L.missing.length) o.notes.push("Your list has no column for: " + L.missing.join(", ") + ". Those checks were skipped.");
    if (L && L.noName) o.notes.push(many(L.noName, "gift") + " with no name and no address may count as anonymous, which has its own tax rule (section 337 of the 2025 Act).");
    if (early) o.notes.push("Your filing date is before the year ends. Gifts that come in later would be left out.");
    if (ds || dc) {
      o.notes.push("The law gives one fee rule for both papers. It is not clear if the fee is charged once or for each. The fee must be paid before you file or give the certificate.");
      o.notes.push("The officer may also impose a penalty of " + M(D.pmin) + " to " + M(D.pmax) + ".");
      if (L && L.badRows) o.notes.push("The fee limit uses the amounts that could be read in your list.");
    }
    if (old) o.notes.push("For donations up to 31 March 2026 the old Act applies, with Forms 10BD and 10BE and the fee in old section 234G (now section 429). We did not check those old rules again. " + words(due) + " was a Sunday, so ask your accountant if the next day counted as in time.");

    var todo = [];
    if (L && L.badRows) todo.push("Correct the rows marked Fix. Ask the donor for a missing PAN, address or name.");
    todo.push(due < today && ds ? "File " + F1 + " on the e-Filing portal as soon as you can. The fee grows each day." : "File " + F1 + " on the e-Filing portal by " + words(due) + ".");
    todo.push("Give every donor " + F2 + (dc && due < today ? " without more delay." : " by the same day."));
    todo.push("Clear the list from this page when you are done.");
    o.next = "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>";
    if (all.length) o.csv = [["Row", "Fix or check", "What we found"]].concat(all);
    o.text = T.strip(o.verdict) + ". " + o.sub;
    o.share = "I checked our donation statement dates and donor list for mistakes.";
    return o;
  }

  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    init: function (ctx) {
      var f = ctx.form, inp = f.querySelector(".ndd-in"), st = f.querySelector(".ndd-st"), area = document.getElementById("csv");
      function set(text, msg) { area.value = text; st.textContent = msg; ctx.update(); }
      inp.addEventListener("change", function () {
        var file = inp.files && inp.files[0]; if (!file) return;
        var rd = new FileReader();
        rd.onload = function () { inp.value = ""; set(String(rd.result || ""), "List read in this browser. Nothing was uploaded or saved."); };
        rd.onerror = function () { st.textContent = "We couldn’t read that file. Save it as CSV and try again."; };
        rd.readAsText(file);
      });
      f.querySelector(".ndd-clear").addEventListener("click", function () { set("", "Cleared."); });
    }
  });
})();
