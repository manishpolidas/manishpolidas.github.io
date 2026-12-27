/* Rent agreement draft (tools/rent_agreement.py). calc() never reads the names, addresses or own line: the draft it returns has
   {{owner}}-style blanks. render() writes what is typed into those blanks with textContent, on this page only; "Copy the draft"
   does the same for the clipboard. Links, saved figures, scenarios, "Copy result" and the CSV never hold them. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, D = T.data() || {}, M = T.money, E = TB.esc, SLUG = "rent-agreement-draft-maker";
  var BLANK = "____________________", TOKEN = /\{\{(\w+)\}\}/g;
  var stop = function (s) { return { empty: true, emptySub: s }; };
  var mo = function (n) { return n + (n === 1 ? " month" : " months"); };
  var whole = function (x, lo, hi) { return x === Math.floor(x) && x >= lo && x <= hi; };
  function pct(r) { return Math.round(r * 100) / 100 + "%"; }
  function typed(id) { var el = document.getElementById(id); return el ? el.value.replace(/\s+/g, " ").trim() : ""; }

  // Rent for each stretch of the term: a rise after every k months, on the rent just before it, in whole rupees.
  function table(rent, months, inc, k, start) {
    var out = [], r = rent;
    for (var a = 0; a < months; a += k) {
      var n = Math.min(k, months - a);
      out.push({ from: a + 1, to: a + n, n: n, rent: r, on: Q.addMonths(start, a), till: Q.iso(Q.day(Q.addMonths(start, a + n)) - 1), sum: r * n });
      r = Math.round(r * (1 + inc / 100));
    }
    out.next = r;
    return out;
  }

  function calc(v) {
    var rent = Math.round(+v.rent || 0), dep = Math.round(+v.dep || 0), months = +v.months, day = +v.day, inc = +v.inc || 0, every = +v.every, notice = +v.notice, lock = +v.lock || 0, back = +v.back;
    if (!(rent > 0)) return stop("Enter the rent for a month.");
    if (!v.start) return stop("Enter the date the tenancy starts.");
    if (!Q.valid(v.start)) return stop("Enter the start date again: it does not exist.");
    if (!whole(months, 1, D.maxMonths)) return stop("Enter the length in whole months, from 1 to " + D.maxMonths + ".");
    if (dep < 0) return stop("Enter a deposit of 0 or more.");
    if (!whole(day, 1, 28)) return stop("Enter a rent day from 1 to 28.");
    if (inc < 0 || inc > 50) return stop("Enter an increase from 0% to 50%.");
    if (inc && !whole(every, 1, D.maxMonths)) return stop("Enter after how many months the rent goes up, 1 or more.");
    if (!whole(notice, 0, 12)) return stop("Enter the notice in whole months, from 0 to 12.");
    if (!whole(lock, 0, months)) return stop("Enter a time before leaving that is no longer than the agreement.");
    if (!whole(back, 0, 365)) return stop("Enter the days to return the deposit, from 0 to 365.");

    var steps = table(rent, months, inc, inc ? every : months, v.start), end = steps[steps.length - 1].till;
    var total = steps.reduce(function (s, x) { return s + x.sum; }, 0), many = steps.length > 1, reg = months > D.regOver;

    var c = [];
    c.push("Home. The Owner lets the home at {{prem}} to the Tenant, to live in and for no other use.");
    c.push("Length. The tenancy is for " + mo(months) + ", from " + Q.words(v.start) + " to " + Q.words(end) + ". It does not renew by itself. To go on, both sides sign a new agreement.");
    c.push("Rent. The Tenant pays " + M(rent) + " a month, by day " + day + " of the month, through a bank or UPI. The Owner gives a receipt if asked.");
    c.push("Increase. " + (many ? "The rent goes up by " + pct(inc) + " after every " + mo(every) + ", as in the rent table below."
      : "The rent stays the same for the whole length." + (inc ? " If both sides sign a new agreement, they expect its rent to be about " + M(steps.next) + " a month." : "")));
    c.push(dep ? "Deposit. The Tenant pays a deposit of " + M(dep) + ". It earns no interest. The Owner returns it within " + back + (back === 1 ? " day" : " days") + " of getting the keys back, less any unpaid rent, unpaid bills and the cost of damage beyond normal wear, with a written list of what is taken off."
      : "Deposit. There is no deposit.");
    c.push("Leaving early. " + (notice ? "Either side can end the tenancy with " + mo(notice) + " of written notice." + (lock ? " Neither side can end it this way in the first " + mo(lock) + "." : "")
      : "This draft gives neither side a right to end the tenancy early by notice."));
    c.push("Bills. The Tenant pays for electricity, water and gas used. The " + (v.maint === "t" ? "Tenant" : "Owner") + " pays the society maintenance. The Owner pays the property tax.");
    c.push("Repairs. The Tenant keeps the home clean and does small day-to-day repairs. The Owner does the major ones, such as leaks, wiring and the structure.");
    c.push("Care. The Tenant does not let the home to anyone else, or change it, without the Owner’s written consent.");
    c.push("Visits. The Owner may visit at a reasonable time after telling the Tenant beforehand.");
    c.push("At the end. The Tenant hands back the home, the keys and the things listed with this agreement, in the same condition apart from normal wear.");

    var top = "DRAFT. Not a final agreement and not legal advice. Have a lawyer check it before anyone signs.";
    var tail = "Draft only. Stamp duty and registration follow the rules of the state where the home is. This sheet is not stamp paper.";
    var intro = ["Made at " + BLANK + " on " + BLANK + ".", "Owner: {{owner}}, of {{oaddr}}.", "Tenant: {{tenant}}, of {{taddr}}."];
    var sign = ["Owner’s signature", "Tenant’s signature", "Witness 1: name, address, signature", "Witness 2: name, address, signature"];
    var head = ["Months", "From", "To", "Rent a month", "Rent for these months"];
    var body = steps.map(function (x) { return [x.from === x.to ? String(x.from) : x.from + " to " + x.to, Q.words(x.on), Q.words(x.till), x.rent, x.sum]; });
    var foot = ["Total", "", "", "", total];
    var put = function (s) { return E(s).replace(TOKEN, '<span class="ra-f" data-f="$1">' + BLANK + "</span>"); };
    var cl = function (s) { var i = s.indexOf(". "); return "<li><b>" + s.slice(0, i + 1) + "</b> " + put(s.slice(i + 2)) + "</li>"; };
    var html = '<div class="ra-note"><p class="ra-draft">' + top + "</p><h3>Rent agreement (draft)</h3>" + intro.map(function (s) { return "<p>" + put(s) + "</p>"; }).join("") +
      "<ol>" + c.map(cl).join("") + '<li id="ra-own" hidden><b>Also agreed.</b> <span class="ra-f" data-f="extra"></span></li></ol>' +
      (many ? "<h3>Rent table</h3>" + T.table({ head: head, rows: body, foot: foot }) : "") +
      '<div class="ra-sig">' + sign.map(function (s) { return "<div>" + s + "</div>"; }).join("") + '</div><p class="ra-legal">' + tail + "</p></div>";
    var draft = [top, "", "RENT AGREEMENT (DRAFT)", ""].concat(intro, [""], c.map(function (s, i) { return i + 1 + ". " + s; }), ["{{own}}"],
      many ? ["", "Rent table"].concat(steps.map(function (x, i) { return "Months " + body[i][0] + " (" + body[i][1] + " to " + body[i][2] + "): " + M(x.rent) + " a month"; })) : [],
      [""], sign.map(function (s) { return s + ": " + BLANK; }), ["", tail]).join("\n");

    return {
      verdict: "Draft ready: <em>" + M(rent) + " a month</em> for " + mo(months),
      sub: many ? "The rent reaches " + M(steps[steps.length - 1].rent) + " a month by the end. Print the draft below and have a lawyer check it." : "Print the draft below and have a lawyer check it before anyone signs.",
      rows: [["Ends on", Q.words(end)], ["Rent for the whole length", M(total)], ["First month’s rent and deposit", M(rent + dep)],
        ["Registration, central law", reg ? "Needed: longer than one year" : "Section 17 does not require it"]],
      html: html,
      hint: reg ? "<b>This one has to be registered.</b> It runs for more than one year (section 17, Registration Act, 1908)." : "<b>Check your state’s rules too.</b> A state may ask you to register or report even a short agreement.",
      notes: ["Names and addresses are only on this page and in what you print or copy with “Copy the draft”. They are not in links or saved figures."],
      n: { end: end, total: total, steps: steps.map(function (x) { return x.rent; }), next: steps.next, reg: reg ? 1 : 0, start: rent + dep, draft: draft },
      csv: [["Rent table"], head].concat(body, [foot])
    };
  }

  var now = "", box = null, msg = null;
  function filled() {
    var own = typed("extra"), no = (now.match(/^\d+\. /gm) || []).length + 1;
    return now.replace(TOKEN, function (all, k) { return k === "own" ? (own ? no + ". Also agreed. " + own : "") : typed(k) || BLANK; });
  }
  TB.calc[SLUG] = calc;
  TB.rentDraft = filled;
  TB.tool({
    calc: calc,
    render: function (r) {
      now = r && !r.empty ? r.n.draft : "";
      if (box) { box.hidden = !now; msg.textContent = ""; }
      if (!now) return;
      document.querySelectorAll("#tx .ra-f").forEach(function (el) { var k = el.getAttribute("data-f"); el.textContent = typed(k) || (k === "extra" ? "" : BLANK); });
      var own = document.getElementById("ra-own");
      if (own) own.hidden = !typed("extra");
    },
    // The button sits outside the result HTML, so a repaint does not replace it mid-click (as on the family loan note).
    init: function () {
      document.body.classList.add("ra-pg");
      var slot = document.getElementById("tx");
      if (!slot) return;
      box = document.createElement("p"); box.className = "ra-copy"; box.hidden = !now;
      var b = document.createElement("button"); b.type = "button"; b.className = "btn ghost"; b.id = "ra-copy"; b.textContent = "Copy the draft";
      msg = document.createElement("span"); msg.id = "ra-copied";
      box.appendChild(b); box.appendChild(document.createTextNode(" ")); box.appendChild(msg);
      slot.parentNode.insertBefore(box, slot.nextSibling);
      b.addEventListener("click", function () {
        var done = function (ok) { msg.textContent = ok ? "Copied." : "Could not copy: select the draft and copy it."; };
        try { navigator.clipboard.writeText(filled()).then(function () { done(true); }, function () { done(false); }); }
        catch (e) { done(false); }
      });
    }
  });
})();
