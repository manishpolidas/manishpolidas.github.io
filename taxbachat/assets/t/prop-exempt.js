/* Capital gains exemption planner: sections 54, 54F, 54EC and 54B of the Income-tax Act, 1961 (82, 86, 85 and, for 54B,
   the matching section of the 2025 Act), what to invest for full relief and the tax left. Needs prop-lib.js. */
(function () {
  var T = TB.T, P = TB.prop, M = P.M;
  var CAP54 = 1e8, CAP54EC = 5e6, TWO = 2e7;

  // ---- BEGIN round-92 E32: the ways open for what was sold and when, with last dates, shown above the money fields.
  // exemptWays(v, today) is pure and separate from calc, so no result changes. Sections 82(1), (2), (7); 83(1), (2);
  // 85(1), (2); 86(1), (2), (5), (8), (10), Gazette pages 126 to 131. v.asset, v.sdate, v.owned, v.gain, v.net.
  P.exemptWays = function (v, today) {
    if (!P.valid(v.sdate)) return null;
    var s = v.sdate, a = v.asset, G = P.pos(v.gain), N = P.pos(v.net), neu = s >= "2026-04-01", ways = [];
    var sec = function (o, n) { return neu ? "section " + n + ", old " + o : "section " + o + ", now " + n; };
    var closed = a !== "house" && v.owned === "2";
    if (a !== "other") ways.push({ k: "bonds", name: "Bonds such as REC", sec: sec("54EC", "85"), last: P.addMonths(s, 6), cover: G && G <= CAP54EC ? G : 0,
      need: G > CAP54EC ? "At most " + M(CAP54EC) + " counts, so the rest of the gain needs another way" : "To cover the whole gain, put in all of it. At most " + M(CAP54EC) + " counts" });
    if (a === "agri") ways.push({ k: "farm", name: "More farmland", sec: sec("54B", "83"), last: P.addMonths(s, 24), cover: G,
      need: "To cover the whole gain, put in all of it. Only if you or a parent farmed the land you sold for the 2 years before the sale" });
    if (!closed) ways.push({ k: "house", name: "A house in India", sec: a === "house" ? sec("54", "82") : sec("54F", "86"),
      from: P.addMonths(s, -12), last: P.addMonths(s, 24), build: P.addMonths(s, 36),
      cover: a === "house" ? (G <= CAP54 ? G : 0) : (G && N && N <= CAP54 ? N : 0),
      need: "To cover the whole gain, put in " + (a === "house" ? "all of it" : "the whole net sale price, not only the gain") + ". At most " + M(CAP54) + " counts" });
    ways.forEach(function (w) { w.open = today <= (w.build || w.last); w.buyOpen = today <= w.last; });
    ways.sort(function (x, y) { return x.last < y.last ? -1 : x.last > y.last ? 1 : 0; });
    var cgas = ways.some(function (w) { return w.k !== "bonds"; }) ? { last: (P.fy(s) + 1) + "-07-31" } : null;
    if (cgas) cgas.open = today <= cgas.last;
    var open = ways.filter(function (w) { return w.open; }), fit = open.filter(function (w) { return w.cover; }), least = null;
    if (fit.length) {
      var m = Math.min.apply(null, fit.map(function (w) { return w.cover; }));
      // A house under 54F needs the net sale price, never less than the gain, so leaving it out while N is blank is safe.
      least = { amount: m, ways: fit.filter(function (w) { return w.cover === m; }) };
    }
    return { ways: ways, open: open, cgas: cgas, least: least, closed: closed, a: a };
  };
  // The panel's lines: [bold part, the rest].
  P.exemptLines = function (v, today) {
    var R = P.exemptWays(v, today);
    if (!R) return { head: "Enter the sale date to see which ways are open to you, with last dates.", items: [], foot: "" };
    var items = R.ways.map(function (w) {
      var d;
      if (w.k === "house") {
        d = w.buyOpen ? "buy by " + P.day(w.last) + ", or finish building by " + P.day(w.build) + ". One bought on or after " + P.day(w.from) + " counts too"
          : w.open ? "the last date to buy, " + P.day(w.last) + ", has passed. Finish building one by " + P.day(w.build)
            : "last dates passed: " + P.day(w.last) + " to buy, " + P.day(w.build) + " to build";
      } else d = w.open ? "buy by " + P.day(w.last) : "last date passed: " + P.day(w.last);
      return [w.name + " (" + w.sec + ")", d + "." + (w.open ? " " + w.need + "." : "")];
    });
    if (R.cgas) items.push(["Capital Gains Account, for money not yet spent on " + (R.a === "agri" ? (R.closed ? "farmland" : "a house or farmland") : "a house"),
      R.cgas.open ? "deposit it before you file your return, and by the return’s due date: " + P.day(R.cgas.last) + " for most people, later for some businesses."
        : "the usual last date, " + P.day(R.cgas.last) + ", has passed. It is later only if your own return’s due date was later."]);
    if (R.closed) items.push(["A house is not open to you", "you own two or more other houses (" + (v.sdate >= "2026-04-01" ? "section 86, old 54F" : "section 54F, now 86") + ")."]);
    var next = R.open.map(function (w) { return { d: w.buyOpen ? w.last : w.build, w: w }; }).sort(function (x, y) { return x.d < y.d ? -1 : x.d > y.d ? 1 : 0; })[0];
    var head = !next ? "No way is still open for money you have not yet put in." : "First last date still ahead: " + P.day(next.d) + ", for " + ({ bonds: "bonds", farm: "farmland", house: "a house" })[next.w.k] + ".";
    var foot = R.least ? "Least money that covers the whole gain: " + M(R.least.amount) + ", in " + R.least.ways.map(function (w) { return ({ bonds: "bonds", farm: "farmland", house: "a house" })[w.k]; }).join(" or ") + "." : "";
    return { head: head, items: items, foot: foot };
  };
  // Show only the fields that matter for what was sold. A bonds figure from an old link stays in view, as the result mentions it.
  var FOR = { newagri: function (v) { return v.asset === "agri"; }, two: function (v) { return v.asset === "house"; },
    owned: function (v) { return v.asset !== "house"; }, net: function (v) { return v.asset !== "house"; },
    bonds: function (v) { return v.asset !== "other" || v.bonds > 0; } };
  function paint(v) {
    Object.keys(FOR).forEach(function (k) { var e = document.getElementById(k); if (e) e.closest(".fld").hidden = !FOR[k](v); });
    var box = document.getElementById("exways"); if (!box) return;
    var L = P.exemptLines(v, TB.todayIST()), add = function (tag, text, to) { var e = document.createElement(tag); e.textContent = text; to.appendChild(e); return e; };
    var key = JSON.stringify(L); if (box.getAttribute("data-k") === key) return;   // unchanged: do not read it out again
    box.setAttribute("data-k", key); box.textContent = "";
    add("b", L.head, add("p", "", box));
    if (L.items.length) { var ul = add("ul", "", box); ul.className = "bullets"; L.items.forEach(function (x) { var li = add("li", "", ul); add("b", x[0] + ": ", li); li.appendChild(document.createTextNode(x[1])); }); }
    if (L.foot) add("p", L.foot, box);
  }
  // ---- END round-92 E32

  P.add("capital-gains-exemption-calculator", {
    render: function (r, v) { paint(v); },   // round-92 E32
    calc: function (v) {
      var G = v.gain || 0;
      if (G <= 0) return { empty: true, emptySub: "Enter your long-term capital gain to plan how to save the tax on it." };
      var asset = v.asset, N = v.net || 0;
      var hasSale = P.valid(v.sdate);
      var fy = hasSale ? P.fy(v.sdate) : 2026;
      var year = P.yearName(Math.min(2026, Math.max(2023, fy)));
      var house = asset === "house", land = asset === "land", agri = asset === "agri", other = asset === "other";
      var rows = [], work = [], notes = [], left = G, total = 0;
      // Farmland: one Capital Gains Account deposit counts once. It goes to farmland first (54B saves rupee for rupee, 54F
      // only a share), up to the gain that the house and farmland already bought leave open; the rest goes to the house.
      var dep = v.cgas || 0, depAgri = 0;
      if (agri && dep) {
        var got54f = (v.owned || "0") !== "2" && N > 0 ? G * Math.min(v.newhouse || 0, CAP54, N) / N : 0;
        depAgri = Math.min(dep, Math.max(0, Math.ceil(G - got54f - (v.newagri || 0))));
        notes.push("Your Capital Gains Account deposit is counted once: " + M(depAgri) + " for farmland" + (dep > depAgri ? " and " + M(dep - depAgri) + " for a house" : "") + ". It must be spent on what you deposited it for.");
      }
      var invHouse = (v.newhouse || 0) + dep - depAgri;
      var invAgri = (v.newagri || 0) + depAgri;
      var tbl = [];

      // Section 54: a house sold, another house bought or built.
      var e54 = 0;
      if (house) {
        e54 = Math.min(G, Math.min(invHouse, CAP54));
        left -= e54; total += e54;
        tbl.push(["54 (now 82): a new house", invHouse, e54, Math.min(G, CAP54)]);
        work.push(["Section 54", "The lower of the gain and the cost of the new house, counting up to ₹10 crore of it", -e54]);
        if (v.two && G > TWO) notes.push("<b>Two houses.</b> Section 54 allows two houses in one go, once in your lifetime, only when the gain is ₹2 crore or less. Yours is more, so it counts one house.");
        if (invHouse > CAP54) notes.push("Only ₹10 crore of the cost of the new house counts.");
      }
      // Section 54F: any other long-term asset into one house, in proportion to the net sale price.
      var e54f = 0;
      if (!house) {
        var ok54f = (v.owned || "0") !== "2";
        if (!ok54f) {
          tbl.push(["54F (now 86): a house", invHouse, 0, 0]);
          notes.push("<b>Section 54F is closed to you.</b> It needs you to own no more than one residential house, apart from the new one, on the day of the sale.");
        } else if (N > 0) {
          e54f = Math.min(G, G * Math.min(Math.min(invHouse, CAP54), N) / N);
          e54f = Math.round(e54f);
          left -= e54f; total += e54f;
          tbl.push(["54F (now 86): a house", invHouse, e54f, Math.min(N, CAP54)]);
          work.push(["Section 54F", "Gain × the part of the net sale price you invest, " + M(Math.min(Math.min(invHouse, CAP54), N)) + " of " + M(N), -e54f]);
        } else {
          tbl.push(["54F (now 86): a house", invHouse, "Enter the net sale price", "Net sale price"]);
          if (invHouse) notes.push("Enter the net sale price to see the section 54F relief: it is worked out as a share of it.");
        }
      }
      // Section 54B: farmland into farmland.
      var e54b = 0;
      if (agri) {
        e54b = Math.min(left, invAgri);
        left -= e54b; total += e54b;
        tbl.push(["54B: more farmland", invAgri, e54b, G]);
        work.push(["Section 54B", "The lower of the gain and the cost of the new farmland", -e54b]);
      }
      // Section 54EC: bonds, for land and buildings.
      var e54ec = 0, bonds = v.bonds || 0;
      if (!other) {
        e54ec = Math.min(Math.max(0, left), Math.min(bonds, CAP54EC));
        left -= e54ec; total += e54ec;
        tbl.push(["54EC (now 85): bonds", bonds, e54ec, Math.min(left + e54ec, CAP54EC)]);
        work.push(["Section 54EC", "The lower of the gain left and the bonds bought, counting up to ₹50 lakh", -e54ec]);
        if (bonds > CAP54EC) notes.push("Only ₹50 lakh of bonds counts, in the year of the sale and the next together.");
      } else if (bonds) {
        notes.push("Section 54EC bonds only help with gains from land or a building, so the bonds are left out.");
      }
      left = Math.max(0, left);

      var rate = v.rate || "flat", key = rate === "idx" ? "ltcg112idx" : rate === "a" ? "ltcg112a" : "ltcg112";
      var base = P.income(v, year), a1 = {}, a2 = {};
      a1[key] = G; a2[key] = left;
      var full = P.extra(base, a1).tax, rest = P.extra(base, a2).tax, saved = full - rest;
      if (rate === "a") notes.push("The ₹1.25 lakh yearly exemption on listed shares and equity funds is applied to the gain that is left.");

      var table = { head: ["Section", "You put in", "Gain made exempt", "Put in to exempt it all"], rows: tbl.map(function (r) { return { cells: r }; }) };

      var needs = [];
      if (house) needs.push(["Section 54", "a new house costing " + M(Math.min(G, CAP54)) + " or more"]);
      if (!house && N > 0 && (v.owned || "0") !== "2") needs.push(["Section 54F", "a house costing " + M(Math.min(N, CAP54)) + ", the whole net sale price" + (N > CAP54 ? " (only ₹10 crore of cost counts, so part of the gain stays taxable)" : "")]);
      if (agri) needs.push(["Section 54B", "farmland costing " + M(G) + " or more"]);
      if (!other) needs.push(["Section 54EC", "bonds of " + M(Math.min(G, CAP54EC)) + (G > CAP54EC ? ", the most that counts: the rest of the gain needs another route" : "")]);

      var verdict;
      if (!total) verdict = "No exemption yet: <em>" + M(rest) + "</em> tax on this gain";
      else if (left <= 0) verdict = "The whole gain is exempt: you save <em>" + M(saved) + "</em> of tax";
      else verdict = "<em>" + M(total) + "</em> of the gain is exempt; tax left <em>" + M(rest) + "</em>";

      var dates = "";
      if (hasSale) {
        var s = v.sdate, due = (fy + 1) + "-07-31";
        var d = [["Buy a house", "from " + P.day(P.addMonths(s, -12)) + " to " + P.day(P.addMonths(s, 24)) + " (sections 54 and 54F); or finish building one by " + P.day(P.addMonths(s, 36))],
          ["Bonds under 54EC", "bought by " + P.day(P.addMonths(s, 6)) + ": six months from the sale, with no extension"]];
        if (agri) d.push(["Farmland under 54B", "bought by " + P.day(P.addMonths(s, 24))]);
        d.push(["Capital Gains Account Scheme", "deposit what is still unspent by the due date of your return for the year of the sale, " + P.day(due) + " for most individuals"]);
        dates = "<p><b>Your deadlines</b>, from a sale on " + P.day(s) + ":</p><ul class=\"bullets\">" + d.map(function (x) { return "<li><b>" + x[0] + ":</b> " + x[1] + ".</li>"; }).join("") + "</ul>";
      }

      work.unshift(["Long-term gain", "From your sale", G]);
      work.push(["Gain left to tax", "", left]);
      work.push(["Tax without any exemption", "Extra tax on your income with the whole gain, with cess", full]);
      work.push(["Tax on the gain left", "Extra tax with only what is left, with cess", rest]);
      work.push(["Tax saved", "", saved]);

      if (!total) notes.push("Enter what you plan to put into a house, bonds or land to see the tax you save.");
      notes.push("Sections are shown by their 1961 numbers and, where confirmed, the 2025 Act’s. Exemptions can be lost: a new house sold within 3 years, or 54EC bonds sold or pledged within 5 years, brings the gain back into tax.");
      if (!other && !house && (e54f || invHouse) && e54ec) notes.push("You are using 54F and 54EC together. Both are allowed, but how the bond money counts toward 54F is worth checking with a chartered accountant.");

      return {
        verdict: verdict,
        sub: total ? "Gain " + M(G) + ", exempt " + M(total) + ", taxed " + M(left) + ". Tax without any exemption would be " + M(full) + "." : "Tax without any exemption: " + M(full) + ".",
        table: tbl.length ? table : null,
        rows: [["Long-term gain", G], ["Exempt", -total], ["Gain left to tax", left], ["Tax left, with cess", rest], ["Tax saved", saved]],
        html: (needs.length ? "<p><b>To make it all exempt, put in:</b></p><ul class=\"bullets\">" + needs.map(function (x) { return "<li><b>" + x[0] + ":</b> " + x[1] + ".</li>"; }).join("") + "</ul>" : "") + dates,
        work: work,
        notes: notes,
        n: { gain: G, e54: e54, e54f: e54f, e54b: e54b, e54ec: e54ec, exempt: total, left: left, tax: rest, taxFull: full, saved: saved },
        share: "Planning my capital gains exemption: " + M(total) + " of " + M(G) + " exempt, tax left " + M(rest) + "."
      };
    }
  });
})();
