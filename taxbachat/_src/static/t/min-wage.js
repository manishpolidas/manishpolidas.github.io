/* Minimum wage checker (tools/min_wage.py). The minimum rate is the visitor's. Both sides are turned into a month and a day:
     month = day × paid days in a month; day = hour × normal hours.
   Pay that counts: basic and DA, plus the part of the allowances above half of the total (Code on Wages, 2019, section 2(y), first
   proviso). If the pay reaches the minimum only when every allowance is counted, the answer is "depends". No names are asked for. */
(function () {
  var TB = window.TB, T = TB.T, G = TB.gstb, m2 = G.m2, r2 = G.r2, D = T.data() || {}, SLUG = "minimum-wage-checker";
  var PER = { d: "a day", m: "a month", h: "an hour" };
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var num = function (x) { return (+x).toLocaleString("en-IN", { maximumFractionDigits: 2 }); };
  var stop = function (s) { return { empty: true, emptySub: s }; };
  var per = function (x, d) { return PER[x] ? x : d; };

  function calc(v) {
    var rate = n0(v.rate), wage = n0(v.wage), allow = n0(v.allow), rp = per(v.rper, "d"), wp = per(v.wper, "m");
    var days = n0(v.days), hours = n0(v.hours), hr = rp === "h" || wp === "h", mon = Math.floor(n0(v.months)) || 1;
    if (!rate) return stop("Enter the minimum wage for your work. Your state labour department’s list has it.");
    if (!wage) return stop("Enter your own pay.");
    if (!days || days > 31) return stop("Enter the paid days in a full month, from 1 to 31.");
    if (hr && (!hours || hours > 24)) return stop("Enter the hours in your normal day, up to 24.");
    if (mon > 600) return stop("Enter the number of months, up to 600.");

    var month = function (x, p) { return p === "m" ? x : x * (p === "h" ? hours : 1) * days; };
    var how = function (x, p) { return m2(x) + (p === "m" ? " a month" : (p === "h" ? " × " + num(hours) + " hours" : "") + " × " + num(days) + " days"); };
    var back = Math.max(0, allow - (wage + allow) * D.half), counted = wage + back;
    var min = r2(month(rate, rp)), got = r2(month(counted, wp)), all = r2(month(wage + allow, wp));
    var gap = r2(min - got), low = gap > 0, maybe = low && all >= min, sure = low && !maybe;
    var most = low ? r2(gap * mon) : 0, least = sure ? r2((min - all) * mon) : 0;
    var day = function (x) { return m2(x / days); };

    var W = [["The minimum for a month", how(rate, rp), m2(min)]];
    if (back) W.push(["Allowances above half of your pay", m2(allow) + " − half of " + m2(wage + allow), m2(back)]);
    W.push(["Your pay that counts, for a month", how(counted, wp), m2(got)], [low ? "Short each month" : "Above the minimum each month", m2(Math.max(min, got)) + " − " + m2(Math.min(min, got)), m2(Math.abs(gap))]);
    if (low && mon > 1) W.push(["Short so far", m2(gap) + " × " + num(mon) + " months", m2(most)]);

    var head = ["", "Minimum", "You get", low ? "Short by" : "Above by"];
    var tab = [["A month", m2(min), m2(got), m2(Math.abs(gap))], ["A day", day(min), day(got), day(Math.abs(gap))]];
    if (hr) tab.push(["An hour", m2(min / days / hours), m2(got / days / hours), m2(Math.abs(gap) / days / hours)]);

    var rows = [["Minimum for a month", m2(min)], ["Your pay that counts", m2(got)], [low ? "Short each month" : "Above the minimum by", m2(Math.abs(gap))]];
    if (sure && mon > 1) rows.push(["Short over " + num(mon) + " months", m2(most)]);
    if (allow) rows.push(["With all allowances", m2(all)]);

    var verdict, sub, hint, letter = "", html = "";
    if (sure) {
      verdict = "You are paid <em>" + m2(gap) + " a month less</em> than this minimum";
      sub = "That is " + day(gap) + " a day." + (mon > 1 ? " Over " + num(mon) + " months it comes to " + m2(most) + "." : "") + (allow ? " Even with all your allowances, you are " + m2(min - all) + " short." : "");
      hint = "Check first that the rate is the latest one for your kind of work and area. Then ask your employer in writing.";
      letter = "To [employer’s name]\n\nSubject: My pay is below the minimum wage\n\nI work for you as [your job] at [place of work]. " +
        "The minimum wage for my work" + (v.cat || v.area ? " (" + [v.cat ? v.cat.toLowerCase() : "", v.area ? (/\d/.test(v.area) ? "zone " : "area ") + v.area : ""].filter(Boolean).join(", ") + ")" : "") +
        " is " + m2(rate) + " " + PER[rp] + ", as per the " + (v.who === "c" ? "Central" : "state") + " government’s list dated [date of the list].\n\n" +
        "For a full month of " + num(days) + " paid days, that comes to " + m2(min) + ". My pay that counts is " + m2(got) + ". I am short by " + m2(gap) + " a month." +
        (mon > 1 ? " Over the last " + num(mon) + " months this adds up to " + m2(most) + "." : "") + (allow ? "\n\nEven if all my allowances are counted, my pay is " + m2(all) + " a month, which is still less." : "") +
        "\n\nSection 5 of the Code on Wages, 2019 says no employer shall pay less than the minimum wage. Please:\n1. pay me the " + m2(most) + " I am short by, and\n2. pay at least the minimum wage from now on.\n\n" +
        "If you work it out differently, please show me how in writing. Please reply by [date]. If this is not settled, I may file a claim under section 45 of the Code.\n\n[your name]\n[date]";
      html = '<p><b>A letter you can copy</b></p><textarea id="mw-letter" class="mw-m" readonly aria-label="A letter you can copy">' + TB.esc(letter) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="mw-letter">Copy</button></p>';
    } else if (maybe) {
      verdict = "It <em>depends on your allowances</em>";
      sub = "Your basic pay and DA come to " + m2(got) + " a month, " + m2(gap) + " below this minimum. With all your allowances it is " + m2(all) + ", which reaches it.";
      hint = "Ask the labour office if your HRA and other allowances count towards the minimum wage. If they do not, you are short by " + m2(gap) + " a month.";
    } else {
      verdict = "Your pay is <em>not below</em> this minimum";
      sub = gap ? "You get " + m2(-gap) + " a month more than the minimum you typed." : "You get exactly the minimum you typed.";
      hint = "Check that the rate is the latest one for your work. If it has gone up since, try again with the new rate.";
    }
    var notes = ["The rate is the one you typed. This page has not checked it."];
    if (low && mon > D.claimMonths) notes.push("Part of this is more than three years old. A claim is normally filed within three years of when the money was due, unless there is a good reason for the delay.");
    return {
      verdict: verdict, sub: sub, rows: rows, table: { head: head, rows: tab }, work: W, hint: hint, html: html, notes: notes,
      next: "Worked extra hours too? <a href=\"../overtime-and-per-day-salary-calculator/\">Work out your overtime</a>.",
      share: "I checked my pay against the minimum wage on TaxBachat. Nothing leaves the browser.",
      csv: [["Item", "Figure"]].concat(rows),
      n: { min: min, got: got, all: all, back: r2(back), gap: gap, total: sure ? most : 0, least: least, state: sure ? "short" : maybe ? "depends" : "ok", letter: letter }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    render: function (r, v, ctx) {
      if (ctx.form) ctx.form.querySelectorAll(".mw-k").forEach(function (el) { el.hidden = v.rper !== "h" && v.wper !== "h"; });
    }
  });
})();
