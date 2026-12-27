/* Builder delay interest (tools/builder_delay.py). RERA 2016, section 18(1) and 2(za). Simple interest, days / 365:
     keep the flat:  each payment from the promised date, or its own date if later, to possession (or today)
     money back:     each payment from the day the builder got it
   The rate is the visitor's. No names are asked for; the letter has blanks to fill. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, D = T.data() || {}, M = T.money, SLUG = "builder-delay-interest-calculator";
  var days = function (n) { return n.toLocaleString("en-IN") + (n === 1 ? " day" : " days"); };
  var sum = function (a, k) { return a.reduce(function (s, x) { return s + x[k]; }, 0); };
  function stop(s) { return { empty: true, emptySub: s }; }
  function pct(r) { return Math.round(r * 100) / 100 + "%"; }

  function calc(v) {
    var due = v.due || "", got = v.got || "", rate = +v.rate || 0, rs = v._given.rate2 && v.rate2 ? +v.rate2 : rate;
    if (!due) return stop("Enter the possession date in your agreement.");
    if ([due, got, v.upto].some(function (s) { return s && !Q.valid(s); })) return stop("Enter the dates again: one of them does not exist.");
    var ps = [], half = false, late = "", end = got || v.upto || Q.today();
    T.list(v, "pay").forEach(function (p) {
      var a = +p.amt || 0, on = p.on || "";
      if (!a && !on) return;
      if (!(a > 0) || !Q.valid(on)) { half = true; return; }
      if (Q.before(end, on)) late = on;
      ps.push({ no: p._i, amt: a, on: on });
    });
    if (half) return stop("Enter both the amount and the date for each payment.");
    if (!ps.length) return stop("Enter at least one payment you made to the builder.");
    if (!(rate > 0)) return stop("Enter the interest rate in your state’s rules.");
    if (rate > D.maxRate || rs > D.maxRate || rs < 0) return stop("Enter a yearly rate up to " + D.maxRate + "%. Rules set it by the year, not the month.");
    if (late) return stop("Enter payments made up to " + Q.words(end) + ". One is dated " + Q.words(late) + ".");

    var paid = sum(ps, "amt"), wait = Math.max(0, Q.day(end) - Q.day(due)), had = Math.max(0, +v.had || 0);
    var n = { paid: paid, late: wait, stay: 0, quit: 0, month: 0, back: 0, claim: 0, letter: "" };
    if (!wait) return {
      verdict: got ? "The flat came <em>on time</em>. No delay interest is due" : "The flat is <em>not late yet</em>",
      sub: got ? "It was promised by " + Q.words(due) + " and given on " + Q.words(got) + "." : "It is promised by " + Q.words(due) + ". Come back if that date passes.",
      rows: [["Promised by", Q.words(due)], ["Paid so far", M(paid)]], n: n
    };

    ps.forEach(function (p) {
      p.d1 = Q.day(end) - Math.max(Q.day(due), Q.day(p.on)); p.i1 = Math.round(p.amt * rs / 100 * p.d1 / D.year);
      p.d2 = Q.day(end) - Q.day(p.on); p.i2 = Math.round(p.amt * rate / 100 * p.d2 / D.year);
    });
    var stay = sum(ps, "i1"), quit = sum(ps, "i2"), month = Math.round(paid * rs / 1200), want = v.want === "quit" && !got ? "quit" : "stay";
    var claim = Math.max(0, (want === "quit" ? paid + quit : stay) - had);
    n.stay = stay; n.month = month; n.claim = claim;
    if (!got) { n.quit = quit; n.back = paid + quit; }

    var upto = Q.words(end), verdict, sub;
    if (want === "quit") {
      verdict = "<em>" + M(claim) + "</em> to come back to you";
      sub = M(paid) + " you paid and " + M(quit) + " interest up to " + upto + (had ? ", less " + M(had) + " already received" : "") + ".";
    } else if (!claim && had) {
      verdict = "You have already had <em>all the interest</em> worked out here";
      sub = M(stay) + " for " + days(wait) + " of delay up to " + upto + ".";
    } else {
      verdict = "<em>" + M(claim) + "</em> interest for the delay";
      sub = "The flat " + (got ? "came " : "is ") + days(wait) + " late" + (got ? "" : " on " + upto) + "." + (had ? " " + M(had) + " already received is taken off." : "") +
        (got ? "" : " About " + M(month) + " more is due for each month it stays late.");
    }
    var rows = [["Promised by", Q.words(due)], [got ? "Possession given" : "Worked out up to", upto], ["Delay", days(wait)], ["Paid to the builder", M(paid)]];
    if (had) rows.push(["Already received for the delay", M(had)]);
    var cmp = got ? null : [
      { label: "Keep the flat", value: stay, rows: [["Rate", pct(rs) + " a year"], ["Each month", month]] },
      { label: "Take the money back", value: paid + quit, rows: [["You paid", paid], ["Interest", quit]] }];

    var head = got ? ["Payment", "Paid on", "Amount", "Days", "Interest"] : ["Payment", "Paid on", "Amount", "Days late", "Interest if you stay", "Days with the builder", "Interest if you leave"];
    var line = function (p, i) { return [String(i + 1), Q.words(p.on), p.amt, String(p.d1), p.i1].concat(got ? [] : [String(p.d2), p.i2]); };
    var body = ps.map(line), foot = ["Total", "", paid, "", stay].concat(got ? [] : ["", quit]);

    var ask = want === "quit"
      ? "I want to leave the project. Please return the " + M(paid) + " I paid, with interest of " + M(quit) + " at " + pct(rate) + " a year from the date of each payment, up to " + upto + "." 
      : "I am keeping the flat. Please pay interest for the delay: " + M(stay) + " at " + pct(rs) + " a year up to " + upto + (got ? "." : ", and more for every month until you give me possession.");
    var txt = "To [builder’s name]\n\nSubject: Late possession of [flat number, project name, RERA number]\n\nMy agreement promised possession by " + Q.words(due) + ". " +
      (got ? "I was given possession on " + upto + ", " + days(wait) + " late." : "On " + upto + " the flat is " + days(wait) + " late.") +
      "\n\nWhat I have paid:\n" + ps.map(function (p) { return "- " + Q.words(p.on) + ": " + M(p.amt); }).join("\n") + "\nTotal: " + M(paid) + "\n\n" +
      "Under section 18(1) of the Real Estate (Regulation and Development) Act, 2016:\n" + ask + (had ? "\nI have already received " + M(had) + ", so " + M(claim) + " is left." : "") +
      "\n\nPlease reply in writing by [date]. If this is not settled, I may complain to the state’s Real Estate Regulatory Authority.\n\n[your name]\n[date]";
    n.letter = txt;
    var notes = ["The amounts use the rate you entered. Check it in your state’s rules before you write to the builder."];
    if (got && v.want === "quit") notes.push("You have entered a possession date, so only the delay interest is shown. See a lawyer about leaving after taking the flat.");
    return {
      verdict: verdict, sub: sub, cmp: cmp, rows: rows,
      html: "<h3>Payment by payment</h3>" + T.table({ head: head, rows: body, foot: foot }) +
        '<p><b>A letter you can copy</b></p><textarea id="bd-letter" class="bd-m" readonly aria-label="A letter you can copy">' + TB.esc(txt) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="bd-letter">Copy</button></p>',
      work: ps.map(function (p, i) {
        var d = want === "quit" ? p.d2 : p.d1;
        return ["Payment " + (i + 1), M(p.amt) + " × " + pct(want === "quit" ? rate : rs) + " × " + d + " ÷ " + D.year, want === "quit" ? p.i2 : p.i1];
      }),
      notes: notes, csv: [head].concat(body, [foot]), n: n
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
