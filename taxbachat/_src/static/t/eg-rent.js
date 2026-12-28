/* Rent receipt generator: one receipt per month or per quarter, ready to print from the browser (A4).
   Nothing is stored or sent: the names, address and PAN stay in the form. TB.eg.rent holds the sums so tests can reach them. */
(function () {
  var T = TB.T, E = TB.esc;
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
    "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"];
  var TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"];
  var LIMIT = 100000; // rent a year above which the landlord's PAN goes to the employer
  var PAN = /^[A-Z]{5}[0-9]{4}[A-Z]$/;

  function below100(n) { return n < 20 ? ONES[n] : TENS[Math.floor(n / 10)] + (n % 10 ? "-" + ONES[n % 10] : ""); }
  function below1000(n) {
    var h = Math.floor(n / 100), r = n % 100;
    return (h ? ONES[h] + " hundred" + (r ? " " : "") : "") + (r ? below100(r) : "");
  }
  // 125000 -> "One lakh twenty-five thousand" (Indian grouping: thousand, lakh, crore).
  function words(n) {
    n = Math.round(n);
    if (!(n > 0)) return "Zero";
    var parts = [], cr = Math.floor(n / 1e7), la = Math.floor(n / 1e5) % 100, th = Math.floor(n / 1e3) % 100, rest = n % 1000;
    if (cr) parts.push(below1000(cr) + " crore");
    if (la) parts.push(below100(la) + " lakh");
    if (th) parts.push(below100(th) + " thousand");
    if (rest) parts.push(below1000(rest));
    var s = parts.join(" ");
    return s.charAt(0).toUpperCase() + s.slice(1);
  }
  function monthLabel(ym) { var p = ym.split("-"); return MONTHS[+p[1] - 1] + " " + p[0]; }
  function lastDay(y, m) { return new Date(y, m, 0).getDate(); } // m is 1 to 12
  function dateWords(y, m, d) { return d + " " + MONTHS[m - 1] + " " + y; }
  // "2026-04" to "2027-03" -> [{ym, y, m}, ...]; [] if the end is before the start or a part is not a month.
  function months(from, to) {
    var a = /^(\d{4})-(\d{2})$/.exec(from || ""), b = /^(\d{4})-(\d{2})$/.exec(to || "");
    if (!a || !b) return [];
    var y = +a[1], m = +a[2], out = [], end = +b[1] * 12 + +b[2];
    if (m < 1 || m > 12 || +b[2] < 1 || +b[2] > 12) return [];
    while (y * 12 + m <= end && out.length < 60) {
      out.push({ ym: y + "-" + (m < 10 ? "0" : "") + m, y: y, m: m });
      m++; if (m > 12) { m = 1; y++; }
    }
    return out;
  }
  // The receipts: monthly, or in threes from the first month (the last one may cover fewer).
  function receipts(ms, rent, style, when) {
    var size = style === "quarter" ? 3 : 1, out = [];
    for (var i = 0; i < ms.length; i += size) {
      var chunk = ms.slice(i, i + size), first = chunk[0], last = chunk[chunk.length - 1], on = when === "start" ? first : last;
      out.push({
        from: first.ym, to: last.ym, count: chunk.length, amount: rent * chunk.length,
        period: chunk.length === 1 ? monthLabel(first.ym) : monthLabel(first.ym) + " to " + monthLabel(last.ym),
        date: dateWords(on.y, on.m, when === "start" ? 1 : lastDay(on.y, on.m))
      });
    }
    return out;
  }
  function panState(pan, total) {
    var p = String(pan || "").toUpperCase().replace(/\s+/g, "");
    return { pan: p, required: total > LIMIT, valid: PAN.test(p) };
  }
  var MODE = { cash: "cash", upi: "UPI", bank: "bank transfer", cheque: "cheque" };

  function receiptHtml(rc, i, n, d) {
    var stamp = d.mode === "cash" && rc.amount > 5000;
    return '<div class="eg-rc"><h3>Rent receipt</h3><p class="eg-no"><span>Receipt ' + (i + 1) + " of " + n + "</span><span>Date: " + E(rc.date) + "</span></p>" +
      "<p>Received with thanks from <b>" + E(d.tenant) + "</b> the sum of <b>" + T.money(rc.amount) + "</b> (Rupees " + E(words(rc.amount)) +
      " only) as rent for <b>" + E(rc.period) + "</b>, for the property at " + E(d.addr) + ", paid by " + MODE[d.mode] + ".</p>" +
      "<p>Landlord: <b>" + E(d.landlord) + "</b>" + (d.pan ? " &nbsp; PAN: <b>" + E(d.pan) + "</b>" : "") + "</p>" +
      '<div class="eg-sig"><div class="eg-stamp">' + (stamp ? "Revenue stamp goes here: commonly needed for cash receipts above ₹5,000"
        : "Revenue stamp box: commonly not needed for bank, UPI or cheque payments") + '</div><div class="eg-line">Signature of landlord</div></div>' +
      '<p class="eg-warn">Use only for rent you actually paid. The landlord must sign. False receipts are an offence.</p></div>';
  }

  // ---- BEGIN round-103 rent-receipt-generator: the month lists run to the March that ends today's tax year. The page is built
  // with April 2025 to March 2027; from 1 April 2027 the next twelve months are added (and so on each April). Older months stay.
  // A new month's name is copied from the same month a year before, so it is in the page's own language.
  // A fresh visit then starts on the new tax year. A link that names no month still means April 2026 to March 2027, and links
  // made from then on always name both months (data-dated).
  function roll(today) {
    var a = document.getElementById("from"), b = document.getElementById("to"), end = +today.slice(0, 4) + (+today.slice(5, 7) >= 4 ? 1 : 0), n = 0;
    if (!a || !b || !a.options.length) return;
    [a, b].forEach(function (s) {
      while (s.options.length < 240 && s.options[s.options.length - 1].value < end + "-03") {
        var o = s.options[s.options.length - 12].cloneNode(true), y = o.value.slice(0, 4);
        o.value = +y + 1 + o.value.slice(4); o.removeAttribute("selected"); o.textContent = o.textContent.replace(y, +y + 1);
        s.appendChild(o); n++;
      }
    });
    if (!n) return;
    var q = location.search, old = /[?&](rent|mode|style|when|from|to)=/.test(q);
    [[a, end - 1 + "-04"], [b, end + "-03"]].forEach(function (x) {
      x[0].setAttribute("data-dated", "");
      if (old) return;
      [].forEach.call(x[0].options, function (o) { if (o.value === x[1]) o.setAttribute("selected", ""); else o.removeAttribute("selected"); });
      x[0].value = x[1];
    });
  }
  roll(TB.todayIST());
  // ---- END round-103 rent-receipt-generator

  TB.eg = TB.eg || {};
  TB.eg.rent = { words: words, months: months, receipts: receipts, panState: panState, LIMIT: LIMIT };

  TB.tool({
    calc: function (v) {
      var ms = months(v.from, v.to);
      if (!v.tenant.trim() || !v.landlord.trim() || !v.addr.trim() || !v.rent)
        return { empty: true, emptySub: "Enter the tenant’s and landlord’s names, the property address and the monthly rent." };
      if (!ms.length) return { empty: true, emptySub: "Choose a last month that is not before the first month." };
      if (ms.length > 12) return { empty: true, emptySub: "Choose 12 months or fewer. Make a second set for the next year." };
      var total = v.rent * ms.length, ps = panState(v.pan, total);
      if (ps.required && !ps.pan)
        return { empty: true, emptySub: "Rent over ₹1 lakh a year: add your landlord’s PAN. Your employer needs it with your HRA claim." };
      if (ps.pan && !ps.valid)
        return { empty: true, emptySub: "A PAN has 10 characters: five letters, four digits, one letter (like ABCDE1234F)." };
      var rs = receipts(ms, v.rent, v.style, v.when);
      var d = { tenant: v.tenant.trim(), landlord: v.landlord.trim(), addr: v.addr.trim(), pan: ps.pan, mode: MODE[v.mode] ? v.mode : "bank" };
      var html = '<p class="eg-warnbar">Use only for rent you actually paid; the landlord must sign. False receipts are an offence.</p>' +
        rs.map(function (rc, i) { return receiptHtml(rc, i, rs.length, d); }).join("");
      var notes = ["Revenue stamps: a receipt for cash above ₹5,000 commonly needs a ₹1 revenue stamp under the Indian Stamp Act, 1899, but state rules differ. Check yours."];
      if (!ps.required) notes.push("Your rent for these months is ₹1 lakh or less, so the landlord’s PAN is not required for HRA.");
      return {
        verdict: "<em>" + rs.length + (rs.length === 1 ? " receipt" : " receipts") + "</em> for " + T.money(total) + " of rent",
        sub: ms.length + (ms.length === 1 ? " month" : " months") + " at " + T.money(v.rent) + " a month, " + monthLabel(ms[0].ym) +
          (ms.length > 1 ? " to " + monthLabel(ms[ms.length - 1].ym) : "") + ". Use “Print or save as PDF” below: each receipt stays on one page.",
        html: html,
        hint: ps.required ? "<b>Landlord’s PAN is required</b> because the rent is over ₹1 lakh a year." : "",
        notes: notes,
        n: { count: rs.length, months: ms.length, total: total, perReceipt: rs[0].amount, panRequired: ps.required ? 1 : 0, last: rs[rs.length - 1].amount },
        text: "Rent receipts: " + rs.length + " for " + T.money(total) + " of rent"
      };
    },
    init: function () { document.body.classList.add("eg-rent"); }
  });
})();
