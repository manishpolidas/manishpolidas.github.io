/* Family loan note: a plain acknowledgement of a loan between family or friends, its repayment schedule and the tax
   pointers the site already states. Names stay in the form (data-noshare, data-nosave): they go into the note on this
   page and into "Copy the note" (the clipboard), never into a link, the share text or storage. TB.fl holds the sums. */
(function () {
  var T = TB.T, E = TB.esc, D = T.data();
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
    "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"];
  var TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"];
  var MODE = { bank: "bank transfer", cheque: "cheque", cash: "cash" };
  var BLANK = "____________________";

  function below100(n) { return n < 20 ? ONES[n] : TENS[Math.floor(n / 10)] + (n % 10 ? "-" + ONES[n % 10] : ""); }
  function below1000(n) {
    var h = Math.floor(n / 100), r = n % 100;
    return (h ? ONES[h] + " hundred" + (r ? " " : "") : "") + (r ? below100(r) : "");
  }
  // 125000 -> "One lakh twenty-five thousand" (Indian grouping).
  function words(n) {
    n = Math.round(n);
    if (!(n > 0)) return "Zero";
    var parts = [], cr = Math.floor(n / 1e7), la = Math.floor(n / 1e5) % 100, th = Math.floor(n / 1e3) % 100, rest = n % 1000;
    if (cr) parts.push((cr >= 1000 ? words(cr).toLowerCase() : below1000(cr)) + " crore");
    if (la) parts.push(below100(la) + " lakh");
    if (th) parts.push(below100(th) + " thousand");
    if (rest) parts.push(below1000(rest));
    var s = parts.join(" ");
    return s.charAt(0).toUpperCase() + s.slice(1);
  }
  function parse(iso) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || "");
    return m ? { y: +m[1], m: +m[2], d: +m[3] } : null;
  }
  function dayNo(p) { return Date.UTC(p.y, p.m - 1, p.d) / 864e5; }
  function addMonths(p, k) {
    var t = p.y * 12 + (p.m - 1) + k, y = Math.floor(t / 12), m = t % 12 + 1, last = new Date(Date.UTC(y, m, 0)).getUTCDate();
    return { y: y, m: m, d: Math.min(p.d, last) };
  }
  function show(p) { return p ? p.d + " " + MONTHS[p.m - 1] + " " + p.y : ""; }
  function taxYear(p) { var y = p.m >= 4 ? p.y : p.y - 1, z = (y + 1) % 100; return y + "-" + (z < 10 ? "0" : "") + z; }
  function pct(r) { return (Math.round(r * 100) / 100) + "%"; }

  // Equal monthly instalments on the reducing balance, rounded to the rupee; the last one clears what is left.
  function schedule(amt, rate, n, first) {
    var r = rate / 1200, emi = r ? amt * r * Math.pow(1 + r, n) / (Math.pow(1 + r, n) - 1) : amt / n;
    emi = Math.round(emi);
    var bal = amt, rows = [], tint = 0, tpay = 0;
    for (var i = 1; i <= n; i++) {
      var it = Math.round(bal * r), pr = i === n ? bal : Math.min(bal, emi - it), pay = pr + it;
      bal -= pr; tint += it; tpay += pay;
      rows.push({ no: i, date: first ? addMonths(first, i - 1) : null, pay: pay, int: it, prin: pr, bal: bal });
    }
    return { emi: emi, rows: rows, interest: tint, paid: tpay, last: rows[rows.length - 1].pay };
  }
  // Simple interest for the exact days between the loan and the repayment.
  function lump(amt, rate, on, due) {
    var days = dayNo(due) - dayNo(on), it = Math.round(amt * rate / 100 * days / 365);
    return { days: days, interest: it, paid: amt + it };
  }
  // Interest paid in each tax year (April to March), from the schedule.
  function byYear(rows) {
    var o = {}, keys = [];
    rows.forEach(function (x) {
      if (!x.date || !x.int) return;
      var k = taxYear(x.date);
      if (!(k in o)) { o[k] = 0; keys.push(k); }
      o[k] += x.int;
    });
    return keys.map(function (k) { return [k, o[k]]; });
  }

  TB.fl = { words: words, schedule: schedule, lump: lump, byYear: byYear, taxYear: taxYear };

  var noteText = "", copyBox = null, copyMsg = null;

  function link(href, text) { return '<a href="' + E(href) + '">' + E(text) + "</a>"; }

  TB.tool({
    calc: function (v) {
      var amt = Math.round(v.amt || 0), rate = v.rate || 0, plan = v.plan === "emi" ? "emi" : "lump";
      if (!(amt > 0)) return { empty: true, emptySub: "Enter the amount lent to see the note." };
      if (rate < 0 || rate > 50) return { empty: true, emptySub: "Enter an interest rate from 0% to 50% a year." };
      var on = parse(v.on);
      if (!on) return { empty: true, emptySub: "Pick the date the money is lent." };
      var mode = MODE[v.mode] ? v.mode : "bank";
      var L = String(v.lender || "").trim(), B = String(v.borrower || "").trim(), extra = String(v.extra || "").trim();
      var relWord = D.rels[v.rel] || "", purpose = D.purposes[v.purpose] || "";
      var s, due = null, first = null, n = 0;

      if (plan === "lump") {
        due = parse(v.due);
        if (!due) return { empty: true, emptySub: "Pick the repayment date, or choose monthly instalments." };
        if (dayNo(due) <= dayNo(on)) return { empty: true, emptySub: "The repayment date must be after the date the money is lent." };
        s = lump(amt, rate, on, due);
      } else {
        n = Math.round(v.months || 0);
        if (!(n >= 1 && n <= 360)) return { empty: true, emptySub: "Enter the number of monthly instalments, from 1 to 360." };
        first = parse(v.first) || addMonths(on, 1);
        if (dayNo(first) <= dayNo(on)) return { empty: true, emptySub: "The first instalment must be after the date the money is lent." };
        s = schedule(amt, rate, n, first);
      }
      var interest = s.interest, paid = s.paid;
      var cashBad = mode === "cash" && amt >= D.cash, repayBank = paid >= D.repay;

      // The note: the same words as HTML (names escaped) and as plain text for the clipboard.
      var name = function (x) { return x || BLANK; };
      var intLine = !rate ? "This loan is interest-free."
        : plan === "lump" ? "This loan carries simple interest at " + pct(rate) + " a year."
        : "This loan carries interest at " + pct(rate) + " a year on the reducing balance.";
      var payLine = plan === "lump"
        ? "I will repay " + T.money(paid) + " in one payment on " + show(due) + (interest ? ": the loan of " + T.money(amt) + " with " + T.money(interest) + " of interest." : ".")
        : "I will repay " + T.money(paid) + " in " + n + (n === 1 ? " monthly instalment" : " monthly instalments") +
          (n > 1 ? " of " + T.money(s.emi) : "") + ", the first on " + show(first) + ", as in the schedule below" +
          (n > 1 && s.last !== s.emi ? "; the last instalment is " + T.money(s.last) : "") + ".";
      var head = "I, ", mid = ", acknowledge that I have received " + T.money(amt) + " (Rupees " + words(amt) + " only) from ";
      var tail = (relWord ? ", my " + relWord : "") + ", on " + show(on) + " by " + MODE[mode] + (purpose ? ", for: " + purpose.toLowerCase() : "") + ".";
      var legal = "This note records a loan between the two people named. It is not a legal document: it is not on stamp " +
        "paper and was not drafted by a lawyer. For a large sum, ask a lawyer about a written agreement and the stamp duty " +
        "in your state. Made with TaxBachat; information, not advice.";
      var sched = plan === "emi" ? T.table({
        head: ["No.", "Date", "Payment", "Interest", "Principal", "Left to repay"],
        rows: s.rows.map(function (x) { return [String(x.no), show(x.date), x.pay, x.int, x.prin, x.bal]; }),
        foot: ["Total", "", paid, interest, amt, ""]
      }) : "";
      var noteHtml = '<div class="fl-note"><h3>Loan acknowledgement</h3>' +
        "<p>" + head + "<b>" + E(name(B)) + "</b>" + mid + "<b>" + E(name(L)) + "</b>" + E(tail) + "</p>" +
        "<p>" + E(intLine) + " " + E(payLine) + "</p>" + (extra ? "<p>" + E(extra) + "</p>" : "") + sched +
        '<div class="fl-sig"><div>Borrower: ' + E(B) + "</div><div>Lender: " + E(L) + "</div><div>Witness 1: name and address</div>" +
        "<div>Witness 2: name and address</div><div>Place and date</div></div>" +
        '<p class="fl-legal">' + E(legal) + "</p></div>";
      var noteText = ["Loan acknowledgement", "", head + name(B) + mid + name(L) + tail, "", intLine + " " + payLine]
        .concat(extra ? ["", extra] : [])
        .concat(plan === "emi" ? [""].concat(s.rows.map(function (x) {
          return x.no + ". " + show(x.date) + ": " + T.money(x.pay) + " (interest " + T.money(x.int) + ", principal " + T.money(x.prin) + ", left " + T.money(x.bal) + ")";
        })).concat(["Total: " + T.money(paid) + " (interest " + T.money(interest) + ")"]) : [])
        .concat(["", "Borrower: " + name(B), "Lender: " + name(L), "Witness 1: " + BLANK, "Witness 2: " + BLANK, "Place and date: " + BLANK, "", legal])
        .join("\n");

      // Tax pointers, each as the linked page states it.
      var P = [];
      if (cashBad)
        P.push('<b class="bad">Not allowed in cash.</b> Taking a loan of ₹20,000 or more in cash, or by a cheque that is not account payee, ' +
          "is not allowed (section 185, old 269SS), and there is no exception for relatives. The penalty can equal the amount " +
          "(section 450). Pay it by bank transfer or account payee cheque instead. " + link(D.links.cash, "Cash rules checker"));
      else if (mode === "cash")
        P.push('<b class="ok">Under ₹20,000 in cash.</b> A loan under ₹20,000 may be taken in cash (section 185), but earlier loans from ' +
          "the same person that are still unpaid are added: with ₹15,000 unpaid, a new ₹6,000 cash loan makes ₹21,000 and is not allowed. " +
          link(D.links.cash, "Cash rules checker"));
      else
        P.push('<b class="ok">Through a bank.</b> ' + (mode === "cheque" ? "Use an account payee cheque: a cheque that is not account payee is treated as cash. "
          : "A bank transfer is a bank mode, so the cash rule of section 185 is met. ") + "Keep the bank record with this note. " +
          link(D.links.cash, "Cash rules checker"));
      P.push(repayBank
        ? "<b>Repay through a bank.</b> The loan with its interest is " + T.money(paid) + ", ₹20,000 or more, so repaying it in cash is not " +
          "allowed (section 188, old 269T). The test is the loan, not the instalment: even a small instalment must go through a bank."
        : "<b>Repayment.</b> The loan with its interest is " + T.money(paid) + ", under ₹20,000, so section 188 allows repaying it in cash, " +
          "unless other loans from the same person held that day take the total to ₹20,000 or more.");
      var yrs = plan === "emi" ? byYear(s.rows) : [];
      P.push(interest
        ? "<b>Interest is the lender’s income.</b> The " + T.money(interest) + " of interest is taxed as the lender’s income, at their slab rate, " +
          "as income from other sources." + (yrs.length ? " Interest in the schedule by tax year: " + yrs.map(function (y) { return y[0] + " " + T.money(y[1]); }).join("; ") + "." : "")
        : "<b>No interest.</b> The loan is interest-free, so the lender has no interest income from it.");
      if (v.purpose === "home")
        P.push("<b>Buying or building a home.</b> " + (interest
          ? "Interest the borrower pays on a family loan for a home can come off their income like bank-loan interest, up to ₹2 lakh a year for a home they live in, in the old regime, with the lender’s certificate of interest each year. Principal gets no 80C deduction. "
          : "An interest-free loan has no interest to claim. With interest, it could come off the borrower’s income like bank-loan interest, up to ₹2 lakh a year for a home they live in, in the old regime. ") +
          link(D.links.home, "Home loan interest on a loan from family or friends"));
      var isRel = D.relative.indexOf(v.rel) >= 0;
      P.push("<b>Gift or loan.</b> " + (isRel ? "A gift from a relative is not taxed, whatever the amount." :
        "This person " + (v.rel === "other" ? "may not be" : "is not") + " a relative for the gift rule: from them, money gifts over ₹50,000 in a year are taxed in full.") +
        " If the lender later lets the borrower off the loan, the amount let off may be treated as a gift: check with a chartered accountant before forgiving a large loan. " +
        link(D.links.gifts, "Gifts from relatives") + " · " + link(D.links.gifttool, "Gift tax calculator"));
      if (v.rel === "spouse")
        P.push("<b>Between husband and wife.</b> " + (interest ? "A genuine loan at interest keeps the income from the money with your spouse. "
          : "Income from money you give your spouse is taxed as yours; a genuine loan at interest is not, so an interest-free loan may be treated like a gift for this. ") +
          link(D.links.spouse, "Investing through your spouse without clubbing"));
      var html = noteHtml + '<div class="fl-ptrs"><h3>Tax rules for this loan</h3><ul class="fl-ptr"><li>' + P.join("</li><li>") + "</li></ul></div>";

      var verdict = plan === "lump"
        ? "<em>" + T.money(paid) + "</em> repaid in one payment on " + show(due)
        : "<em>" + T.money(s.emi) + "</em> a month for " + n + (n === 1 ? " month" : " months");
      var rows = [["Amount lent", amt], ["Interest", rate ? pct(rate) + " a year" : "None"], ["Total interest", interest], ["Total repaid", paid]];
      if (plan === "emi") rows.push(["Monthly instalment", s.emi], ["Last instalment", s.last]);
      else rows.push(["Days lent", String(s.days)]);
      var csv = [["Family loan note"], ["Amount lent", amt], ["Date lent", v.on], ["Paid by", MODE[mode]], ["Interest % a year", rate]];
      if (plan === "emi") csv = csv.concat([[], ["No.", "Date", "Payment", "Interest", "Principal", "Left to repay"]])
        .concat(s.rows.map(function (x) { return [x.no, x.date ? x.date.y + "-" + ("0" + x.date.m).slice(-2) + "-" + ("0" + x.date.d).slice(-2) : "", x.pay, x.int, x.prin, x.bal]; }));
      else csv.push(["Repayment date", v.due], ["Interest", interest], ["Total repaid", paid]);
      var hints = [];
      if (cashBad) hints.push("<b>Do not pay this in cash.</b> A loan of ₹20,000 or more must go through a bank (section 185).");
      if (amt >= D.big) hints.push("<b>A large sum.</b> This note is not a legal document. For " + T.money(amt) + ", ask a lawyer about a written loan agreement, stamp paper and the stamp duty in your state.");
      return {
        verdict: verdict,
        sub: "A loan of " + T.money(amt) + (rate ? " at " + pct(rate) + " a year" : ", interest-free") + ", lent on " + show(on) + " by " + MODE[mode] + ". Print the note below for both of you to sign.",
        rows: rows,
        html: html,
        hint: hints.join(" "),
        notes: ["The note is a plain record, not a legal document. Names stay in this form: they are not saved and not put in links or the share text."],
        n: { amt: amt, interest: interest, paid: paid, emi: plan === "emi" ? s.emi : 0, last: plan === "emi" ? s.last : paid,
          count: plan === "emi" ? n : 1, cashBad: cashBad ? 1 : 0, repayBank: repayBank ? 1 : 0, big: amt >= D.big ? 1 : 0,
          prinTotal: plan === "emi" ? s.rows.reduce(function (a, x) { return a + x.prin; }, 0) : amt },
        // Share and "Copy result" text: no names.
        text: "Family loan of " + T.money(amt) + (rate ? " at " + pct(rate) + " a year" : ", interest-free") + ": " +
          (plan === "lump" ? T.money(paid) + " repaid on " + show(due) : n + " monthly instalments of " + T.money(s.emi) + ", " + T.money(paid) + " in all") + ".",
        csv: csv,
        noteText: noteText
      };
    },
    // "Copy the note" lives outside the result HTML, so a repaint (a field losing focus) does not replace it mid-click.
    render: function (r) {
      noteText = r && !r.empty ? r.noteText || "" : "";
      if (copyBox) { copyBox.hidden = !noteText; copyMsg.textContent = ""; }
    },
    init: function () {
      document.body.classList.add("fl-pg");
      var slot = document.getElementById("tx");
      if (!slot) return;
      copyBox = document.createElement("p"); copyBox.className = "fl-copy"; copyBox.hidden = true;
      var b = document.createElement("button"); b.type = "button"; b.className = "btn ghost"; b.id = "fl-copy"; b.textContent = "Copy the note as text";
      copyMsg = document.createElement("span"); copyMsg.id = "fl-copied";   // inside the result, already a polite live region: no second one
      copyBox.appendChild(b); copyBox.appendChild(document.createTextNode(" ")); copyBox.appendChild(copyMsg);
      slot.parentNode.insertBefore(copyBox, slot.nextSibling);
      b.addEventListener("click", function () {
        var done = function (ok) { copyMsg.textContent = ok ? "Copied." : "Could not copy: select the note and copy it."; };
        try { navigator.clipboard.writeText(noteText).then(function () { done(true); }, function () { done(false); }); }
        catch (e) { done(false); }
      });
    }
  });
})();
