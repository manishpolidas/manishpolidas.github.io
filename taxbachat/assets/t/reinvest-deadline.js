/* Reinvestment deadline tracker (tools/reinvest_deadline.py). Income-tax Act, 2025: section 82 (old 54) and 86 (old 54F),
   buy a house one year before to two years after the sale or build one within three years; 85 (old 54EC), bonds within six
   months; 82(2) / 86(2), Capital Gains Account deposit before filing and by the due date of section 263(1); 82(4) / 86(4),
   an unused deposit is taxed in the tax year in which three years from the sale end; 82(1), 86(7), new house kept three
   years; 85(3), (4), bonds kept five years. It tracks dates only (exempt amounts: capital-gains-exemption-calculator).
   TB.rdt.compute(v, today) is pure: dates are "YYYY-MM-DD" strings and today is passed in, so tests can fix it.
   Every text it writes is translated by tools/i18n/<code>/calc/reinvestment_deadline_tracker.py: keep the two in step. */
(function () {
  var T = TB.T;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var DUE = { jul: [7, 31], aug: [8, 31], oct: [10, 31], nov: [11, 30] };
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 1950 && +m[1] <= 2200;
  };
  var days = function (iso) { var m = iso.split("-"); return Math.round(Date.UTC(+m[0], +m[1] - 1, +m[2]) / 864e5); };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var dim = function (y, mo) { return new Date(Date.UTC(y, mo, 0)).getUTCDate(); };
  // n months on, the same date; a date the month doesn't have becomes its last day (31 August + 6 months = 28 or 29 February).
  function addMonths(iso, n) {
    var m = iso.split("-"), t = (+m[0]) * 12 + (+m[1] - 1) + n, y = Math.floor(t / 12), mo = t % 12 + 1;
    return y + "-" + p2(mo) + "-" + p2(Math.min(+m[2], dim(y, mo)));
  }
  var addYears = function (iso, n) { return addMonths(iso, 12 * n); };
  // The tax year (April to March) a date falls in, as its first year, and as "2029-30".
  var tyStart = function (iso) { var m = iso.split("-"); return +m[1] >= 4 ? +m[0] : +m[0] - 1; };
  var tyLabel = function (y) { return y + "-" + p2((y + 1) % 100); };

  var L = {
    buy: "Buy a new house (from a year before the sale)", build: "Build a new house", bond: "Buy section 85 bonds (old 54EC)",
    cgas: "Deposit in the Capital Gains Account Scheme", ubuy: "Use the deposit to buy a house", ubuild: "Use the deposit to build a house",
    khouse: "Keep the new house until", kbond: "Keep the bonds until", nbuy: "Don’t buy another house before", nbuild: "Don’t build another house before"
  };
  var S = {
    done: "Done in time", early: "Too early: doesn’t count", late: "Too late: doesn’t count", missed: "Missed", today: "Last day today",
    unused: "Not used", usedall: "Used in full", over: "Lock-in over", soon: "Sold too soon: the exempt gain is taxed", ended: "Period over"
  };

  // v: the form's values; today "YYYY-MM-DD".
  function compute(v, today) {
    if (!valid(v.sdate)) return null;
    var sd = v.sdate, t0 = days(today), house = v.asset === "house" || !v.asset, bondsOk = v.asset !== "other";
    var d = function (k) { return valid(v[k]) ? v[k] : ""; };
    var buy = d("buy"), build = d("build"), bond = d("bond"), filed = d("filed"), cdt = d("cgasdt"), nsold = d("nsold"), bsold = d("bsold");
    var cgas = Math.max(0, +v.cgas || 0), used = Math.min(cgas, Math.max(0, +v.used || 0));
    var items = [];
    // a "do by" row: done when the date is in [from, last], else early or late; with no date, open until the last day.
    function doBy(key, last, from, yours, alt) {
      var x = { key: key, label: L[key], last: last, yours: yours, act: true };
      if (yours) x.status = from && yours < from ? "early" : yours > last ? "late" : "done";
      else if (alt) x.status = alt;
      else { x.left = days(last) - t0; x.status = x.left < 0 ? "missed" : x.left === 0 ? "today" : "open"; }
      items.push(x); return x;
    }
    // a "keep until" or "don't before" row.
    function hold(key, until, yours) {
      var x = { key: key, label: L[key], last: until, yours: yours, act: false };
      if (yours && yours < until) x.status = "soon";
      else { x.left = days(until) - t0; x.status = x.left > 0 ? (key.charAt(0) === "k" ? "keep" : "avoid") : key.charAt(0) === "k" ? "over" : "ended"; }
      items.push(x); return x;
    }
    doBy("buy", addYears(sd, 2), addYears(sd, -1), buy);
    doBy("build", addYears(sd, 3), sd, build);
    if (bondsOk) doBy("bond", addMonths(sd, 6), sd, bond);
    var ty = tyStart(sd), dd = DUE[v.due] || DUE.jul, due = (ty + 1) + "-" + p2(dd[0]) + "-" + p2(dd[1]);
    var cLast = filed && filed < due ? filed : due;
    var c = doBy("cgas", cLast, "", cdt, (!cdt && !cgas && days(cLast) < t0) ? "unused" : "");
    if (cgas && !cdt) c.note = "nodate";
    if (cgas) {
      var full = used >= cgas;
      doBy("ubuy", addYears(sd, 2), "", "", full ? "usedall" : "");
      doBy("ubuild", addYears(sd, 3), "", "", full ? "usedall" : "");
    }
    var newDate = build || buy;
    if (newDate) hold("khouse", addYears(newDate, 3), nsold);
    if (bond && bondsOk) hold("kbond", addYears(bond, 5), bsold);
    if (!house) { hold("nbuy", addYears(sd, 2), ""); hold("nbuild", addYears(sd, 3), ""); }
    items.forEach(function (x) {
      x.statusText = x.status === "open" ? "Open: " + x.left + (x.left === 1 ? " day" : " days") + " left"
        : x.status === "keep" ? "Locked: " + x.left + (x.left === 1 ? " day" : " days") + " to go"
          : x.status === "avoid" ? "Avoid: " + x.left + (x.left === 1 ? " day" : " days") + " to go" : S[x.status];
    });
    // the next open "do by" date
    var open = items.filter(function (x) { return x.act && (x.status === "open" || x.status === "today"); })
      .sort(function (a, b) { return a.last < b.last ? -1 : a.last > b.last ? 1 : 0; });
    // tax on a deposit left unused (82(4): the unused amount; 86(4): X − Y = gain × unused ÷ net sale price, held to the gain)
    var unused = cgas - used, gain = Math.max(0, +v.gain || 0), net = Math.max(0, +v.net || 0), taxable = null, tax = null;
    if (unused > 0) {
      if (house) taxable = gain ? Math.min(unused, gain) : unused;
      else if (gain && net) taxable = Math.min(gain, Math.round(gain * Math.min(unused, net) / net));
      if (taxable !== null) {
        var oth = Math.max(0, +v.oth || 0);
        tax = Math.max(0, TB.tax.compute({ regime: "new", other: oth, ltcg112: taxable }).total - TB.tax.compute({ regime: "new", other: oth }).total);
      }
    }
    var end3 = addYears(sd, 3);
    return { items: items, open: open, unused: unused, taxable: taxable, tax: tax, end3: end3, taxYear: tyLabel(tyStart(end3)), house: house,
      lateDeposit: !!(cdt && c.status === "late"), cgasNoDate: c.note === "nodate",
      soldHouse: items.some(function (x) { return x.key === "khouse" && x.status === "soon"; }),
      soldBonds: items.some(function (x) { return x.key === "kbond" && x.status === "soon"; }) };
  }

  function calc(v) {
    var R = compute(v, TB.todayIST());
    if (!R) return { empty: true, emptySub: "Enter the date of the sale to start." };
    var nx = R.open[0], verdict, sub;
    if (nx) {
      verdict = "Next last date: <em>" + fmt(nx.last) + "</em>";
      sub = nx.status === "today" ? nx.label + ": today is the last day." : nx.label + ": " + nx.left + (nx.left === 1 ? " day" : " days") + " left.";
    } else {
      verdict = "No reinvestment dates still open";
      sub = "The table shows what was done in time and what was missed.";
    }
    var rows = R.items.map(function (x) {
      var hi = x.status === "open" || x.status === "today", bad = x.status === "missed" || x.status === "late" || x.status === "early" || x.status === "soon";
      return { cls: hi ? "hi" : bad ? "mu" : "", cells: [x.label, fmt(x.last), x.yours ? fmt(x.yours) : "–", x.statusText] };
    });
    var hints = [];
    if (R.soldHouse) hints.push(R.house
      ? "You sold the new house within three years. The exempt gain comes off its cost (to nil if the gain was more), so it is taxed in the gain on this sale (section 82(1))."
      : "You sold the new house within three years. The gain left untaxed on the old sale is taxed as long-term capital gain in the year of this sale (section 86(7)).");
    if (R.soldBonds) hints.push("You sold, redeemed or borrowed against the bonds within five years. The gain left untaxed is taxed as long-term capital gain in that year (section 85(3) and (4)).");
    if (R.lateDeposit) hints.push("The deposit was made after its last date, so it doesn’t count towards the cost of the new house (section 82(2) or 86(2)).");
    if (R.cgasNoDate) hints.push("Enter the date of the deposit to check it was made in time.");
    var tr = [];
    if (R.unused > 0) {
      tr.push(["Deposit not yet used", R.unused]);
      if (R.taxable !== null) {
        tr.push(["Taxed as long-term capital gain if left unused", R.taxable], ["Extra tax at this year’s rates (new regime)", R.tax]);
        hints.push("Any part of the deposit still unused on " + fmt(R.end3) + " is taxed as long-term capital gain in tax year " + R.taxYear + ".");
      } else hints.push("Enter the gain and the net sale price to see the tax on an unused deposit.");
    }
    var notes = ["Dates are counted from the sale date you entered. Act well before a last date.",
      R.house ? "Section 82 (old 54): buy a house one year before to two years after the sale, or build one within three years."
        : "Section 86 (old 54F): the same dates as for a house sold. On the day of the sale you must not own more than one other house.",
      "This page tracks dates only. How much is exempt is worked out on the capital gains exemption calculator."];
    if (v.asset !== "other") notes.splice(2, 0, "Section 85 (old 54EC) bonds: within six months of the sale. A Capital Gains Account deposit doesn’t extend this.");
    var csv = [["What", "Last date", "Your date", "Status"]].concat(R.items.map(function (x) { return [x.label, x.last, x.yours, x.statusText]; }));
    var html = '<p class="rdt-ics"><button type="button" class="btn ghost small" id="rdt-ics">Download calendar file (.ics)</button> ' +
      '<span id="rdt-msg" role="status" aria-live="polite"></span></p>';
    var strip = function (s) { return s.replace(/<[^>]+>/g, ""); };
    return { verdict: verdict, sub: sub, table: { head: ["What to do", "Last date", "Your date", "Status"], rows: rows, cls: "rdt-t" },
      rows: tr.length ? tr : null, html: html, hint: hints.length ? hints.join("<br>") : null, notes: notes, csv: csv, items: R.items,
      n: { open: R.open.length, done: R.items.filter(function (x) { return x.status === "done"; }).length,
        missed: R.items.filter(function (x) { return x.status === "missed" || x.status === "late" || x.status === "early"; }).length,
        unused: R.unused, taxable: R.taxable || 0, tax: R.tax || 0 },
      text: strip(verdict) + "\n" + sub };
  }

  // Calendar file: one all-day event for each date still ahead. TB.icsText words each event as a deadline ("Last day: ..."),
  // which fits the "do by" rows; the lock-in rows are reworded. Each event gets its own UID (two rows can share a day).
  var ENDS = { khouse: "New house lock-in ends", kbond: "Bond lock-in ends", nbuy: "Bar on buying another house ends",
    nbuild: "Bar on building another house ends" };
  function ics(items, today) {
    var ev = items.filter(function (x) { return x.last >= today && (x.status === "open" || x.status === "today" || x.status === "keep" || x.status === "avoid"); })
      .map(function (x) {
        return { iso: x.last, slug: "reinvestment-deadline-tracker", name: x.act ? x.label : ENDS[x.key],
          line: (x.act ? x.label : ENDS[x.key]) + " on this date, by the rule on this page. Check it with your own documents." };
      });
    if (!ev.length) return "";
    var k = 0, ends = {};
    Object.keys(ENDS).forEach(function (q) { ends[ENDS[q]] = 1; });
    return TB.icsText(ev).replace(/\r\n /g, "").split("\r\n").map(function (l) {
      if (l.indexOf("UID:") === 0) l = "UID:rdt-" + (++k) + "-" + /\d{8}/.exec(l)[0] + "@taxbachat";
      var m = /^SUMMARY:Last day: (.*)$/.exec(l);
      if (m && ends[m[1]]) l = "SUMMARY:" + m[1];
      return TB.icsFold(l);
    }).join("\r\n");
  }

  TB.rdt = { compute: compute, ics: ics, addMonths: addMonths, addYears: addYears };

  TB.tool({
    calc: calc,
    init: function (ctx) {
      document.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("#rdt-ics"); if (!b) return;
        var r = ctx.last, text = r && r.items ? ics(r.items, TB.todayIST()) : "", m = document.getElementById("rdt-msg");
        if (!text) { if (m) m.textContent = TB.t("No dates are left to put in a calendar."); return; }
        if (m) m.textContent = "";
        var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "text/calendar" }));
        a.download = "reinvestment-deadlines.ics"; document.body.appendChild(a); a.click(); a.remove();
      });
    }
  });
})();
