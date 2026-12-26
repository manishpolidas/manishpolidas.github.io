/* Bonus and dividend stripping checker (tools/bonus_dividend_stripping.py). Section 175(8) to (10) of the Income-tax
   Act, 2025: shares or units bought within three months before a record date and sold soon after at a loss. With an
   exempt dividend or income, the loss is ignored up to it (175(8)); with a bonus, the whole loss is ignored while some
   bonus ones are still held, and it becomes their cost (175(9), (10)). The months come from the page data (RULES). */
(function () {
  var T = TB.T, M = T.money;
  var R = (T.data() || {}).r || {};
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 1900 && +m[1] <= 2200;
  };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var dim = function (y, mo) { return new Date(Date.UTC(y, mo, 0)).getUTCDate(); };
  // The same day n months on (n may be negative); a day the month does not have becomes its last day.
  function addMonths(iso, n) {
    var m = iso.split("-"), t = +m[0] * 12 + (+m[1] - 1) + n, y = Math.floor(t / 12), mo = t - y * 12 + 1;
    return y + "-" + p2(mo) + "-" + p2(Math.min(+m[2], dim(y, mo)));
  }
  var nextDay = function (iso) { var d = new Date(Date.parse(iso + "T00:00:00Z") + 864e5); return d.toISOString().slice(0, 10); };
  var tyOf = function (iso) { var m = iso.split("-"), s = +m[1] >= 4 ? +m[0] : +m[0] - 1; return s + "-" + String(s + 1).slice(2); };
  var per = function (x) {
    var r = Math.round(x * 100) / 100;
    return "₹" + r.toLocaleString("en-IN", { minimumFractionDigits: r % 1 ? 2 : 0, maximumFractionDigits: 2 });
  };

  TB.tool({
    calc: function (v) {
      if (!(R.pre > 0)) return { empty: true, emptySub: "The rules did not load. Reload the page.", n: { ignored: 0 } };
      var bonus = v["case"] === "bonus", unit = v.kind === "unit";
      var given = valid(v.sale), sale = given ? v.sale : TB.todayIST();
      if (!valid(v.buy) || !valid(v.rec)) return { empty: true, emptySub: "Enter the date you bought, the record date and the date you sold.", n: { ignored: 0 } };
      var buy = v.buy, rec = v.rec;
      if (sale < buy) return { empty: true, emptySub: "The sale date is before the date you bought.", n: { ignored: 0 } };
      var loss = v.loss || 0, inc = v.inc || 0, bq = v.bq || 0;
      if (loss < 0 || inc < 0 || bq < 0) return { empty: true, emptySub: "The amount can’t be below zero.", n: { ignored: 0 } };
      if (!loss) return { empty: true, emptySub: "Enter your loss on the sale.", n: { ignored: 0 } };

      var months = bonus ? R.bonus : unit ? R.unit : R.sec;
      var from = addMonths(rec, -R.pre), until = addMonths(rec, months), safe = nextDay(until);
      var notes = [];
      if (!given) notes.push("No sale date entered, so today’s date is used.");

      // Why the rule does not apply, if it does not; the first reason found.
      var why = "";
      if (buy > rec) why = "You bought after the record date, so this record date does not touch the sale.";
      else if (buy < from) why = "Bought on " + fmt(buy) + ", before the buying window that starts on " + fmt(from) + ".";
      else if (sale < rec) why = "You sold before the record date.";
      else if (sale > until) why = "Sold on " + fmt(sale) + ", after the selling window that ends on " + fmt(until) + ".";
      else if (!bonus && v.exempt !== "yes") why = "The dividend or income is taxed in your hands, so section 175(8) does not apply.";
      else if (!bonus && !inc) why = "No dividend or income was received on these, so nothing is ignored.";
      else if (bonus && !bq) why = "You no longer hold any of the bonus shares or units, so section 175(9) does not apply.";

      var ignored = why ? 0 : bonus ? loss : Math.min(loss, inc), counts = loss - ignored;
      var rows = [["Loss on the sale", loss]];
      if (!bonus && inc) rows.push([v.exempt === "yes" ? "Exempt dividend or income" : "Dividend or income (taxed)", inc]);
      rows.push(["Loss ignored", ignored], ["Loss you can still set off", counts]);
      if (bonus && ignored) rows.push(["Cost of the bonus shares or units you hold", ignored], ["Cost per bonus share or unit", per(ignored / bq)]);
      rows.push(["Buying window", fmt(from) + " to " + fmt(rec)], ["Selling window", fmt(rec) + " to " + fmt(until)], ["Safe to sell from", fmt(safe)]);

      var verdict, sub;
      if (why) {
        verdict = "Your loss counts: <em>" + M(loss) + "</em>";
        sub = why;
      } else {
        verdict = "Loss ignored: <em>" + M(ignored) + "</em>";
        sub = bonus ? "Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units."
          : "Section 175(8) applies: the loss is ignored up to the exempt dividend or income.";
        if (!bonus && counts) notes.push("Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.");
        if (bonus) {
          notes.push("When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.");
          notes.push("The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.");
        }
        notes.push(tyOf(safe) !== tyOf(sale)
          ? "Booking this loss in tax year " + tyOf(sale) + " does not work: it is ignored. A sale from " + fmt(safe) + " is outside the rule, in tax year " + tyOf(safe) + "."
          : "A sale from " + fmt(safe) + " is outside the rule and still falls in tax year " + tyOf(safe) + ".");
      }
      notes.push("A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.");
      if (sale < "2026-04-01") notes.push("For a sale before 1 April 2026, section 94(7) and (8) of the Income-tax Act, 1961 had similar rules.");

      return {
        verdict: verdict, sub: sub, rows: rows, notes: notes,
        n: { ignored: ignored, counts: counts, applies: why ? 0 : 1, bonusCost: bonus ? ignored : 0, perUnit: bonus && ignored ? Math.round(ignored / bq * 100) / 100 : 0 },
        csv: [["Item", "Amount"]].concat(rows.map(function (r) { return [r[0], r[1]]; }))
      };
    }
  });
})();
