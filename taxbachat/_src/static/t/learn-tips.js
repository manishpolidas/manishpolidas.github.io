/* Tax diary: highlights this month, filters by who you are, and makes calendar files in the browser. */
(function () {
  var D = JSON.parse(document.getElementById("tb-data").textContent);
  var items = D.items, byId = {}, who = "all", showPast = false;
  items.forEach(function (x) { byId[x.id] = x; });
  // An item's title and text are read from its list entry (not repeated in the page's JSON), as shown today.
  function title(x) { var h = document.querySelector("#" + x.id + " h3"); return h ? h.textContent.trim() : ""; }
  function what(x) {
    var p = document.querySelector("#" + x.id + " p");
    if (!p) return "";
    p = p.cloneNode(true);
    [].forEach.call(p.querySelectorAll(".learn-when"), function (w) { w.remove(); });
    return p.textContent.replace(/\s+/g, " ").trim();
  }
  var lis = [].slice.call(document.querySelectorAll(".learn-i"));
  var mos = [].slice.call(document.querySelectorAll(".learn-mo"));
  var $ = function (id) { return document.getElementById(id); };
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

  // Today in India, as YYYY-MM-DD.
  function today() {
    var d = new Date(Date.now() + (330 + new Date().getTimezoneOffset()) * 60000);
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
  }
  function mine(x) { return who === "all" || x.who.indexOf(who) >= 0 || x.who.indexOf("all") >= 0; }
  function nice(iso) {
    return new Date(iso + "T12:00:00").toLocaleDateString("en-IN", { weekday: "long", day: "numeric", month: "long", year: "numeric" });
  }

  // This week's tip: week 0 starts on the Monday of the week that holds 1 April 2026; week N shows tip N mod count.
  function weekTip() {
    var c = D.tips.length, p = D.week0.split("-"), q = today().split("-");
    var days = (Date.UTC(+q[0], +q[1] - 1, +q[2]) - Date.UTC(+p[0], +p[1] - 1, +p[2])) / 86400000;
    var w = Math.floor(days / 7), x = D.tips[((w % c) + c) % c];
    var box = $("learn-week-body");
    // A tip naming a date that has passed (until, India time) reads its past wording.
    var text = x.until && today() > x.until ? x.past : x.text;
    box.innerHTML = "<h3>" + TB.esc(x.title) + "</h3><p>" + TB.esc(text) + ' <a class="lnk" href="' + TB.esc(x.href) + '">' + TB.esc(x.name) + "</a></p>";
    box.setAttribute("data-tip", x.id);
  }

  function apply() {
    var t = today(), ym = t.slice(0, 7), shown = 0;
    mos.forEach(function (m) {
      var past = m.getAttribute("data-ym") < ym, vis = 0;
      [].forEach.call(m.querySelectorAll(".learn-i"), function (li) {
        var x = byId[li.id], ok = mine(x) && (showPast || !past);
        li.hidden = !ok;
        li.classList.toggle("learn-past", x.iso < t);
        if (ok) vis++;
      });
      m.hidden = vis === 0;
      shown += vis;
    });
    $("learn-cnt").textContent = shown + (shown === 1 ? " item shown" : " items shown");
  }

  // The "this month" box and the pill on the month heading.
  function now() {
    var t = today(), ym = t.slice(0, 7), box = $("learn-now"), cur = null;
    mos.forEach(function (m) { if (m.getAttribute("data-ym") === ym) cur = m; });
    if (!cur) return;
    var h = cur.querySelector("h2");
    cur.classList.add("learn-cur");
    h.insertAdjacentHTML("beforeend", ' <span class="learn-pill">This month</span>');
    var up = items.filter(function (x) { return x.iso >= t && x.iso.slice(0, 7) === ym && mine(x); });
    var n = new Date(t + "T12:00:00");
    var line = up.length ? "Still to do this month: " + up.length + (up.length === 1 ? " item" : " items") + "." : "Nothing more this month for this group.";
    box.innerHTML = "<h2>" + MON[n.getMonth()] + " " + n.getFullYear() + "</h2><p>" + line + ' <a class="lnk" href="#' + cur.querySelector("h2").id + '">Jump to this month</a></p>';
    box.hidden = false;
  }

  function ics1(x) {
    var d = x.iso.replace(/-/g, "");
    var nx = new Date(+d.slice(0, 4), +d.slice(4, 6) - 1, +d.slice(6) + 1);
    var end = "" + nx.getFullYear() + String(nx.getMonth() + 1).padStart(2, "0") + String(nx.getDate()).padStart(2, "0");
    var stamp = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
    var esc = function (s) { return String(s).replace(/[\\,;]/g, "\\$&").replace(/\n/g, "\\n"); };
    var L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//TaxBachat//Tax diary//EN", "BEGIN:VEVENT", "UID:" + x.id + "@taxbachat", "DTSTAMP:" + stamp,
      "DTSTART;VALUE=DATE:" + d, "DTEND;VALUE=DATE:" + end, "SUMMARY:" + esc("TaxBachat: " + title(x)),
      "DESCRIPTION:" + esc(what(x) + " " + TB.site + "/tips/#" + x.id), "URL:" + TB.site + "/tips/", "TRANSP:TRANSPARENT", "END:VEVENT", "END:VCALENDAR"];
    return L.map(TB.icsFold).join("\r\n") + "\r\n";
  }
  function save(text, name) {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([text], { type: "text/calendar" }));
    a.download = name;
    document.body.appendChild(a);
    a.click();
    a.remove();
  }
  // One item: a real deadline goes through TB.ics (reminders a week and a day before); a to-do gets a plain event.
  function addOne(x) {
    if (x.kind === "due" || x.kind === "usual") TB.ics([{ iso: x.iso, slug: "tips", name: title(x), line: what(x) }], "tax-diary-" + x.iso + ".ics");
    else save(ics1(x), "tax-diary-" + x.iso + ".ics");
  }
  function addShown() {
    var t = today(), ev = items.filter(function (x) {
      var li = $(x.id);
      return li && !li.hidden && x.iso >= t;
    });
    if (!ev.length) return;
    var stamp = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
    var esc = function (s) { return String(s).replace(/[\\,;]/g, "\\$&").replace(/\n/g, "\\n"); };
    var L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//TaxBachat//Tax diary//EN"];
    ev.forEach(function (x) {
      var d = x.iso.replace(/-/g, "");
      var nx = new Date(+d.slice(0, 4), +d.slice(4, 6) - 1, +d.slice(6) + 1);
      var end = "" + nx.getFullYear() + String(nx.getMonth() + 1).padStart(2, "0") + String(nx.getDate()).padStart(2, "0");
      L.push("BEGIN:VEVENT", "UID:" + x.id + "@taxbachat", "DTSTAMP:" + stamp, "DTSTART;VALUE=DATE:" + d, "DTEND;VALUE=DATE:" + end,
        "SUMMARY:" + esc("TaxBachat: " + title(x)), "DESCRIPTION:" + esc(what(x) + " " + TB.site + "/tips/#" + x.id), "URL:" + TB.site + "/tips/", "TRANSP:TRANSPARENT", "END:VEVENT");
    });
    L.push("END:VCALENDAR");
    save(L.map(TB.icsFold).join("\r\n") + "\r\n", "taxbachat-diary-shown.ics");
  }

  [].forEach.call(document.querySelectorAll("#learn-chips .learn-chip"), function (c) {
    c.addEventListener("click", function () {
      who = c.getAttribute("data-who");
      [].forEach.call(document.querySelectorAll("#learn-chips .learn-chip"), function (x) { x.setAttribute("aria-pressed", x === c ? "true" : "false"); });
      apply();
      now();
    });
  });
  $("learn-past").addEventListener("change", function () { showPast = this.checked; apply(); });
  $("learn-addshown").addEventListener("click", addShown);
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-add]");
    if (b) addOne(byId[b.getAttribute("data-add")]);
  });

  // A link to one item must show it even if a filter would hide it.
  function toHash() {
    var id = location.hash.slice(1), li = id && $(id);
    if (!li || !li.classList.contains("learn-i")) return;
    if (li.hidden) { showPast = true; who = "all"; $("learn-past").checked = true; [].forEach.call(document.querySelectorAll("#learn-chips .learn-chip"), function (x) { x.setAttribute("aria-pressed", x.getAttribute("data-who") === "all" ? "true" : "false"); }); apply(); }
    li.scrollIntoView();
  }
  addEventListener("hashchange", toHash);

  weekTip();
  apply();
  now();
  toHash();
  void nice;
})();
