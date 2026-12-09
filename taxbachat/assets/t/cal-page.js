/* Tax calendar page: filter by who you are, next-up with a countdown, and calendar files made in the browser. */
(function () {
  var D = JSON.parse(document.getElementById("tb-data").textContent);
  var who = "all", showPast = false;
  var items = D.items, byId = {};
  items.forEach(function (x) { byId[x.id] = x; });
  var lis = [].slice.call(document.querySelectorAll(".cal-i"));
  var $ = function (id) { return document.getElementById(id); };

  // Today's date in India, as YYYY-MM-DD.
  function today() {
    var p = new Date(Date.now() + (330 + new Date().getTimezoneOffset()) * 60000);
    return p.getFullYear() + "-" + String(p.getMonth() + 1).padStart(2, "0") + "-" + String(p.getDate()).padStart(2, "0");
  }
  function mine(x) { return who === "all" || x.who.indexOf(who) >= 0 || x.who.indexOf("all") >= 0; }
  function nice(iso) {
    var d = new Date(iso + "T12:00:00");
    return d.toLocaleDateString("en-IN", { weekday: "long", day: "numeric", month: "long", year: "numeric" });
  }
  function left(iso) {
    var n = TB.daysLeft(iso);
    return n <= 0 ? "today" : n === 1 ? "tomorrow" : "in " + n + " days";
  }

  function apply() {
    var t = today(), shown = 0;
    lis.forEach(function (li) {
      var x = byId[li.id], past = li.getAttribute("data-iso") < t;
      li.classList.toggle("cal-past", past);
      var ok = mine(x) && (showPast || !past);
      li.hidden = !ok;
      if (ok) shown++;
    });
    [].forEach.call(document.querySelectorAll("[data-month]"), function (s) {
      s.hidden = !s.querySelector(".cal-i:not([hidden])");
    });
    $("cal-count").textContent = shown + (shown === 1 ? " date shown" : " dates shown");
    var up = items.filter(function (x) { return x.iso >= t && !x.approx && mine(x); });
    if (!up.length) {
      $("cal-next-t").textContent = "No dates left for this group";
      $("cal-next-w").textContent = "Pick another group, or show the dates that have passed.";
      $("cal-next-then").textContent = "";
      return;
    }
    var n = up[0];
    $("cal-next-t").textContent = n.title;
    $("cal-next-w").textContent = nice(n.iso) + ", " + left(n.iso) + ".";
    $("cal-next-then").textContent = up.length > 1 ? "Then: " + up.slice(1, 3).map(function (x) {
      return nice(x.iso).replace(/^\w+, /, "") + ", " + x.title;
    }).join("; ") : "";
  }

  // ---- calendar file: RFC 5545, CRLF, lines folded at 75 octets, text escaped.
  function esc(s) { return String(s).replace(/\\/g, "\\\\").replace(/;/g, "\\;").replace(/,/g, "\\,").replace(/\n/g, "\\n"); }
  function utf8(s) { return unescape(encodeURIComponent(s)); }
  function fold(line) {
    var out = [], cur = "", len = 0, limit = 75;
    Array.from(line).forEach(function (ch) {
      var b = utf8(ch).length;
      if (len + b > limit) { out.push(cur); cur = ""; len = 0; limit = 74; }
      cur += ch; len += b;
    });
    out.push(cur);
    return out.join("\r\n ");
  }
  function ymd(iso) { return iso.replace(/-/g, ""); }
  function nextDay(iso) {
    var d = new Date(iso + "T12:00:00Z");
    d.setUTCDate(d.getUTCDate() + 1);
    return d.toISOString().slice(0, 10).replace(/-/g, "");
  }
  function ics(list) {
    var stamp = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
    var url = D.site + "/calendar/";
    var L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//TaxBachat//Tax calendar 2026-27//EN", "CALSCALE:GREGORIAN"];
    list.forEach(function (x) {
      L.push("BEGIN:VEVENT", "UID:" + x.id + "-" + ymd(x.iso) + "@taxbachat", "DTSTAMP:" + stamp,
        "DTSTART;VALUE=DATE:" + ymd(x.iso), "DTEND;VALUE=DATE:" + nextDay(x.iso),
        "SUMMARY:" + esc("TaxBachat: " + x.title), "DESCRIPTION:" + esc(x.what + " Details: " + url), "URL:" + url, "TRANSP:TRANSPARENT",
        "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(x.title + " is due in a week"), "TRIGGER:-P7D", "END:VALARM",
        "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(x.title + " is due tomorrow"), "TRIGGER:-P1D", "END:VALARM",
        "END:VEVENT");
    });
    L.push("END:VCALENDAR");
    return L.map(fold).join("\r\n") + "\r\n";
  }
  function save(text, name) {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([text], { type: "text/calendar" }));
    a.download = name;
    document.body.appendChild(a);
    a.click();
    a.remove();
  }
  TB.cal = { ics: ics, fold: fold, items: items, mine: mine };

  document.addEventListener("click", function (e) {
    var chip = e.target.closest(".cal-chip");
    if (chip) {
      who = chip.getAttribute("data-who");
      [].forEach.call(document.querySelectorAll(".cal-chip"), function (c) { c.setAttribute("aria-pressed", c === chip ? "true" : "false"); });
      apply();
      return;
    }
    var one = e.target.closest("[data-cal-add]");
    if (one) { var x = byId[one.getAttribute("data-cal-add")]; save(ics([x]), x.id + ".ics"); return; }
    if (e.target.closest("#cal-all")) {
      var t = today();
      var list = items.filter(function (x) { return x.iso >= t && !x.approx && mine(x); });
      if (list.length) save(ics(list), "taxbachat-dates.ics");
    }
  });
  $("cal-past").addEventListener("change", function (e) { showPast = e.target.checked; apply(); });
  apply();
})();
