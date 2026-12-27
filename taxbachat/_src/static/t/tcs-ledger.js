/* TCS ledger for sellers (tools/tcs_ledger.py). Income-tax Act, 2025, sections 394 and 402(6), (33) (old 206C). Rates and the no-PAN rate:
   TB.TCS.calc (static/t/tds-tcs.js). Deposit and statement dates: TB.ledger (static/t/tds-ledger.js). Both load first. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc, L = TB.ledger, SLUG = "tcs-seller-ledger", YS = 2026, CAP = 1e13;
  var KINDS = T.data().kinds;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var pc = function (x) { return Math.round(x * 100000) / 1000 + "%"; };
  function good(s) { var t = Date.parse(s + "T00:00:00Z"); return /^\d{4}-\d{2}-\d{2}$/.test(s || "") && !isNaN(t) && new Date(t).toISOString().slice(0, 10) === s; }
  function words(s) { return +s.slice(8) + " " + MON[+s.slice(5, 7) - 1] + " " + s.slice(0, 4); }
  function sales(n) { return n + (n === 1 ? " sale" : " sales"); }
  // The buyer's declaration goes to the tax office by the 7th of the month after it is received (section 394(3), rule 212(3)).
  function sendBy(s) { var y = +s.slice(0, 4), m = +s.slice(5, 7); return (m === 12 ? y + 1 : y) + "-" + ("0" + (m === 12 ? 1 : m + 1)).slice(-2) + "-07"; }

  // Buyers the Act leaves out (section 402(6) Table), by the group of the thing sold: g goods, v vehicles and luxury goods, t tours.
  var OUT = {
    own: { g: "Retail sale for personal use" }, gov: { g: "Government or embassy buyer", v: "Government or embassy buyer" },
    psu: { g: "Public sector company", t: "Public sector company" }, club: { g: "Club" },
    bus: { g: "Public sector company", v: "Public sector passenger transport company", t: "Public sector company" }, loc: { v: "Local authority", t: "Local authority" }
  };

  // The TCS on one sale: { tcs, rate, why, make }.
  function one(r, seller) {
    var k = KINDS[r.kind], res = { tcs: 0, rate: 0, why: "", make: 0 };
    if (seller === "small" && (k.grp === "g" || k.grp === "v")) { res.why = "Your sales last year were within the limit"; return res; }
    var out = OUT[r.use] && OUT[r.use][k.grp];
    if (out) { res.why = out + ": no TCS"; return res; }
    var high = r.pan === "n" && r.res !== "nope", x = TB.TCS.calc({ kind: k.eng, amt: r.amt, pan: high ? "n" : "y" }).n;
    if (!x.tcs) { res.why = x.base ? "Too small for any TCS" : "Not above ₹10 lakh"; return res; }
    if (k.grp === "g" && r.use === "make" && r.res === "in") {
      if (r.decl && r.decl <= r.dt) { res.why = "Form 127 in hand: no TCS"; res.make = 1; return res; }
      res.make = r.decl ? 3 : 2;
    }
    res.tcs = x.tcs; res.rate = x.rate;
    res.why = pc(x.rate) + (high ? ", the higher rate with no valid PAN" : "") + (res.make === 3 ? ". Form 127 came after the sale" : res.make === 2 ? ". No Form 127 yet" : "");
    return res;
  }

  function calc(v) {
    if (TB.year() !== "2026-27") return { empty: true, emptySub: "Choose tax year 2026-27 at the top of the page. The rates here are for that year only." };
    var today = good(v._today) ? v._today : TB.todayIST(), seller = v.styp === "small" || v.styp === "other" ? v.styp : "yes", rows = [], left = 0, wiped = 0, badDecl = 0;
    T.list(v, "sl").forEach(function (r) {
      var amt = r.amt > 0 && r.amt <= CAP ? Math.round(r.amt) : 0, nm = String(r.nm || "").trim();
      if (!r.dt && !amt) return;
      if (!good(r.dt) || !amt || r.dt < YS + "-04-01" || r.dt > (YS + 1) + "-03-31") { left++; return; }
      if (L.idLike(nm)) { nm = ""; wiped++; }
      if (r.decl && !good(r.decl)) badDecl++;
      rows.push({ dt: r.dt, nm: nm, kind: KINDS[r.kind] ? r.kind : "scrap", amt: amt, use: r.use || "oth", pan: r.pan === "n" ? "n" : "y",
        res: r.res === "nope" || r.res === "pe" ? r.res : "in", decl: good(r.decl) ? r.decl : "" });
    });
    if (!rows.length) return { empty: true, emptySub: left ? "Enter a date from 1 April 2026 to 31 March 2027 and an amount for each sale." : "Add a sale, with its date and amount." };
    rows.sort(function (a, b) { return a.dt < b.dt ? -1 : a.dt > b.dt ? 1 : 0; });

    var months = {}, quarters = {}, decls = {}, asks = [], n = { sales: rows.length, tcs: 0, taxed: 0, value: 0, saved: 0, ask: 0 }, foreign = 0, lux = 0, dealer = 0;
    rows.forEach(function (r) {
      var x = r.x = one(r, seller), k = KINDS[r.kind];
      n.value += r.amt; n.tcs += x.tcs;
      if (x.make === 1) {
        n.saved += TB.TCS.calc({ kind: k.eng, amt: r.amt, pan: r.pan }).n.tcs;
        var key = r.nm.toLowerCase() + "|" + r.kind + "|" + r.decl, d = decls[key] || (decls[key] = { nm: r.nm, kind: k.name, got: r.decl, due: sendBy(r.decl), n: 0 });
        d.n++;
      }
      if (x.make > 1) { asks.push(r); n.ask += x.tcs; }
      if (!x.tcs) return;
      n.taxed++;
      if (r.res !== "in") foreign = 1;
      if (r.kind === "lux") lux = 1;
      if (k.grp === "v" && r.use === "trade") dealer = 1;
      var ym = r.dt.slice(0, 7), q = L.quarterOf(ym);
      months[ym] = (months[ym] || 0) + x.tcs; quarters[q] = (quarters[q] || 0) + x.tcs;
    });

    var ev = [], put = function (iso, what, amt, when) { ev.push({ iso: iso, what: what, amt: amt, period: when }); };
    Object.keys(months).forEach(function (ym) { put(L.depositDue(ym), "Deposit the TCS", months[ym], MON[+ym.slice(5) - 1] + " " + ym.slice(0, 4)); });
    Object.keys(quarters).forEach(function (q) {
      var d = L.quarterDates(+q, YS);
      put(d.ret, "File Form 143", quarters[q], d.label); put(d.cert, "Give Form 133 to buyers", quarters[q], d.label);
    });
    var D = Object.keys(decls).map(function (k) { return decls[k]; });
    D.forEach(function (d) { put(d.due, "Send Form 127 to the tax office", null, (d.nm || "Buyer") + ", " + d.kind.toLowerCase()); });
    ev.sort(function (a, b) { return a.iso < b.iso ? -1 : a.iso > b.iso ? 1 : 0; });
    var past = ev.filter(function (e) { return e.iso < today; }).length, next = ev.filter(function (e) { return e.iso >= today; })[0];
    n.past = past; n.decl = D.length; n.months = Object.keys(months).length; if (next) n.next = +next.iso.replace(/-/g, "");

    var nx = next ? "Next: " + next.what.charAt(0).toLowerCase() + next.what.slice(1) + (next.amt !== null && /^Dep/.test(next.what) ? ", " + M(next.amt) : "") + ", by " + words(next.iso) + "." : "";
    var o = { n: n, notes: [], hint: "" };
    o.verdict = n.tcs ? "Collect <em>" + M(n.tcs) + "</em> of TCS on " + n.taxed + " of " + sales(n.sales) : "<em>No TCS</em> on " + (n.sales === 1 ? "this sale" : "these " + n.sales + " sales");
    o.sub = nx || (n.tcs ? "Every date here has passed. If something is still open, do it now." : "The reason is beside each sale.");
    if (asks.length) o.hint = "<b>" + sales(asks.length) + " to a buyer who will make goods or power, with no Form 127 in time.</b> TCS of " + M(n.ask) + " applies. A declaration before the sale would make it nil.";
    o.rows = [["Total sales", M(n.value)], ["TCS to collect", M(n.tcs)], ["Buyers pay you in all", M(n.value + n.tcs)], ["TCS not collected because of Form 127", M(n.saved)],
      ["Dates that have passed", String(past)]];
    o.table = { head: ["Date", "Sale", "Amount", "TCS", "Why"], rows: rows.map(function (r) {
      return { cls: r.x.tcs ? "hi" : "", cells: [words(r.dt), (r.nm ? esc(r.nm) + ": " : "") + KINDS[r.kind].name, M(r.amt), M(r.x.tcs), r.x.why] };
    }) };
    var h = "";
    if (ev.length) h += "<h3>Your dates</h3>" + tab(["By", "What to do", "For", "TCS"], ev.map(function (e) {
      return [words(e.iso) + (e.iso < today ? " (passed)" : ""), e.what, esc(e.period), e.amt === null ? "–" : M(e.amt)];
    }));
    if (D.length || asks.length) h += "<h3>Declarations (Form 127)</h3>" + tab(["Buyer", "Goods", "Status"], D.map(function (d) {
      return [esc(d.nm || "No name"), d.kind, "Received " + words(d.got) + ", covers " + sales(d.n) + ". One copy to the tax office by " + words(d.due)];
    }).concat(asks.map(function (r) {
      return [esc(r.nm || "No name"), KINDS[r.kind].name, r.x.make === 3 ? "Received " + words(r.decl) + ", after the sale on " + words(r.dt) : "Not received for the sale on " + words(r.dt)];
    })));
    var ahead = ev.filter(function (e) { return e.iso >= today; });
    if (ahead.length) h += "<h3>Add to your calendar</h3><p>" + ahead.map(function (e) {
      var c = { iso: e.iso, slug: SLUG, name: e.what + " (" + e.period + ")", line: "From your TCS ledger. Check the amount on your own records." };
      return '<button type="button" class="btn ghost small" data-ics-one="' + esc(JSON.stringify(c)) + '" data-file="tcs-' + e.iso + '.ics">' + e.what + ", " + words(e.iso) + "</button>";
    }).join(" ") + "</p>";
    o.html = h;

    if (seller === "other") o.notes.push("The Act’s list of sellers does not name a trust or an association. TCS is shown as if you must collect. Ask a chartered accountant before you rely on it.");
    if (seller === "small" && rows.some(function (r) { return KINDS[r.kind].grp === "p" || KINDS[r.kind].grp === "t"; })) o.notes.push("The small-seller limit is only for goods and vehicles. It does not cover tour packages, parking, tolls or mines.");
    if (asks.some(function (r) { return r.x.make === 3; })) o.notes.push("The law does not say that a declaration works for a sale made before it was given. It is treated here as too late.");
    if (foreign) o.notes.push("For a non-resident buyer, a surcharge and cess may be added to the TCS. They are not counted here.");
    if (lux) o.notes.push("Luxury goods are only those the government has notified, such as some watches, art and yachts. Check that yours is on the list.");
    if (dealer) o.notes.push("Selling a vehicle or luxury goods to a dealer who will resell? An older circular may leave these sales out. We could not confirm it for the 2025 Act, so TCS is shown.");
    if (rows.some(function (r) { return KINDS[r.kind].grp === "t" && r.use === "gov"; })) o.notes.push("The Act’s list of buyers left out for tour packages does not clearly cover a government buyer. TCS is shown. Check before you collect.");
    if (badDecl) o.notes.push("A Form 127 date that is not a real date was ignored.");
    if (left) o.notes.push(sales(left) + " left out: the date is outside 2026-27, or the date or amount is missing.");
    if (wiped) o.notes.push("A name that looked like a PAN or Aadhaar number was left out. Use a name or initials.");

    var todo = [];
    if (asks.length) todo.push("Ask each buyer who will use the goods to make something for Form 127, in two copies, before the next sale.");
    if (n.tcs) todo.push("Show the TCS as its own line on the invoice.", "Deposit it with your TAN, then file Form 143 for the quarter.");
    if (D.length) todo.push("Send one copy of each Form 127 to the tax office and keep the other.");
    if (past) todo.push("Check that everything due on the passed dates is done. Late deposits carry interest.");
    if (!todo.length) todo.push("Keep the invoice and the reason for each sale without TCS.");
    o.next = "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>";
    o.csv = [["Date", "Buyer", "What was sold", "Amount", "Rate", "TCS", "Why", "Form 127 received"]].concat(rows.map(function (r) {
      return [r.dt, r.nm, KINDS[r.kind].name, r.amt, pc(r.x.rate), r.x.tcs, r.x.why, r.decl];
    }), [["Date due", "What to do", "For", "TCS"]], ev.map(function (e) { return [e.iso, e.what, e.period, e.amt === null ? "" : e.amt]; }));
    o.text = T.strip(o.verdict) + ". " + o.sub;
    return o;
  }
  function tab(head, rows) { return T.table({ head: head, rows: rows }); }
  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    init: function (ctx) {
      ctx.form.addEventListener("change", function (e) {   // never keep a PAN or Aadhaar number in the saved ledger
        var el = e.target;
        if (el && /^nm_/.test(el.id || "") && L.idLike(el.value)) { el.value = ""; el.dispatchEvent(new Event("input", { bubbles: true })); }
      });
      var b = document.getElementById("tcs-clear"), r = document.getElementById("treset");
      if (b && r) b.addEventListener("click", function () { r.click(); });
    }
  });
})();
