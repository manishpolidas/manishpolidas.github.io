/* TaxBachat shared script: saved list, copy, countdowns, calendar files and sharing. */
(function () {
  var root = document.documentElement;
  var TB = (window.TB = {
    base: root.getAttribute("data-base") || "/",
    site: root.getAttribute("data-site") || location.origin,
    list: [],
    onFresh: []
  });

  TB.esc = function (s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  };
  // Indian digit grouping: 1,50,000 and 1.3 crore for big amounts.
  TB.inr = function (n, long) {
    n = Math.round(n);
    if (!long && n >= 1e7) {
      var c = n / 1e7;
      return "₹" + (Math.round(c * 100) / 100).toLocaleString("en-IN") + " crore";
    }
    return "₹" + n.toLocaleString("en-IN");
  };

  function readList() {
    try {
      TB.list = JSON.parse(localStorage.getItem("tb-list") || "[]");
      if (!Array.isArray(TB.list)) TB.list = [];
    } catch (e) {
      TB.list = [];
    }
  }
  readList();

  TB.showMine = function () {
    var a = document.getElementById("mine");
    if (!a) return;
    a.hidden = !TB.list.length && !a.hasAttribute("data-always");
    a.lastChild.textContent = TB.list.length || "";
  };

  // Theme: the switch in the header stores tb-theme; with nothing stored, the device's setting decides.
  // A script in <head> applies a stored choice before the page paints.
  var darkMQ = window.matchMedia ? matchMedia("(prefers-color-scheme: dark)") : null;
  TB.isDark = function () {
    var t = root.getAttribute("data-theme");
    return t ? t === "dark" : !!(darkMQ && darkMQ.matches);
  };
  function readTheme() {
    var t = null;
    try { t = localStorage.getItem("tb-theme"); } catch (e) {}
    if (t === "dark" || t === "light") root.setAttribute("data-theme", t);
    else root.removeAttribute("data-theme");
  }
  function paintTheme() {
    var d = TB.isDark(), b = document.getElementById("theme"), m = document.querySelector('meta[name="theme-color"]');
    if (b) {
      b.setAttribute("aria-pressed", d);
      b.title = d ? "Switch to the light theme" : "Switch to the dark theme";
    }
    if (m) m.setAttribute("content", d ? "#121417" : "#E4E6E9");
    try { document.dispatchEvent(new CustomEvent("tb-theme", { detail: { dark: d } })); } catch (e) {}
  }
  TB.setTheme = function (t) {
    root.setAttribute("data-theme", t);
    try { localStorage.setItem("tb-theme", t); } catch (e) {}
    paintTheme();
  };
  // Tax year: the picker in the header stores tb-year. TB.tax uses it when a calculation names no year; a
  // "tb-year" event tells calculators to run again. Other tabs follow through the storage event.
  var YRS = ["2026-27", "2025-26", "2024-25"];
  TB.years = YRS;
  TB.year = function () {
    var y = null;
    try { y = localStorage.getItem("tb-year"); } catch (e) {}
    return YRS.indexOf(y) >= 0 ? y : YRS[0];
  };
  function paintYear(fire) {
    var y = TB.year(), s = document.getElementById("yr"), n = document.getElementById("yrnote");
    if (s && s.value !== y) s.value = y;
    root.setAttribute("data-year", y);
    if (y === YRS[0]) { if (n) n.parentNode.removeChild(n); }
    else {
      if (!n) {
        n = document.createElement("div");
        n.id = "yrnote"; n.className = "yrnote"; n.setAttribute("role", "status");
        var h = document.querySelector("body > .w");
        if (h && h.parentNode) h.parentNode.insertBefore(n, h.nextSibling);
        else document.body.insertBefore(n, document.body.firstChild);
      }
      n.innerHTML = '<div class="w"><p>Calculators use the <b>' + y + '</b> slabs, rebate and standard deduction.' +
        (y === "2024-25" ? " Capital gains are still taxed at the rates in force from 23 July 2024." : "") +
        " Limits, rules and tax breaks on this site are for " + YRS[0] + " unless the page says otherwise. " +
        '<button type="button" id="yrback">Switch back to ' + YRS[0] + "</button></p></div>";
    }
    if (fire) try { document.dispatchEvent(new CustomEvent("tb-year", { detail: { year: y } })); } catch (e) {}
  }
  TB.setYear = function (y) {
    if (YRS.indexOf(y) < 0) y = YRS[0];
    try { localStorage.setItem("tb-year", y); } catch (e) {}
    paintYear(true);
  };
  document.addEventListener("change", function (e) { if (e.target && e.target.id === "yr") TB.setYear(e.target.value); });
  document.addEventListener("click", function (e) { if (e.target && e.target.id === "yrback") TB.setYear(YRS[0]); });
  if (darkMQ) {
    var onDevice = function () { if (!root.hasAttribute("data-theme")) paintTheme(); };
    if (darkMQ.addEventListener) darkMQ.addEventListener("change", onDevice);
    else if (darkMQ.addListener) darkMQ.addListener(onDevice);
  }

  // The menu in the header closes on a click outside it and on Escape.
  function closeMenus(except) {
    document.querySelectorAll("details.menu[open]").forEach(function (d) {
      if (d !== except) d.removeAttribute("open");
    });
  }
  document.addEventListener("click", function (e) {
    closeMenus(e.target.closest && e.target.closest("details.menu"));
    if (e.target.closest && e.target.closest("#theme")) TB.setTheme(TB.isDark() ? "light" : "dark");
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var d = document.querySelector("details.menu[open]");
    if (!d) return;
    d.removeAttribute("open");
    d.querySelector("summary").focus();
  });
  TB.saveList = function () {
    try {
      localStorage.setItem("tb-list", JSON.stringify(TB.list));
    } catch (e) {}
    TB.showMine();
  };
  TB.toggle = function (slug) {
    var i = TB.list.indexOf(slug);
    if (i >= 0) TB.list.splice(i, 1);
    else TB.list.push(slug);
    TB.saveList();
    return i < 0;
  };
  TB.copyText = function (text, btn) {
    var was = btn.textContent;
    var done = function (ok) {
      btn.textContent = ok ? "Copied" : "Copy didn’t work here";
      setTimeout(function () {
        btn.textContent = was;
      }, 1600);
    };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
    } else {
      var t = document.createElement("textarea");
      t.value = text;
      t.setAttribute("readonly", "");
      t.style.position = "fixed";
      t.style.opacity = "0";
      document.body.appendChild(t);
      t.select();
      var ok = false;
      try { ok = document.execCommand("copy"); } catch (e) {}
      t.remove();
      done(ok);
    }
  };
  TB.whatsapp = function (text) {
    window.open("https://wa.me/?text=" + encodeURIComponent(text), "_blank", "noopener");
  };

  // Calendar file: one all-day event per deadline, with reminders a week and a day before.
  TB.ics = function (events, filename) {
    var stamp = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
    var esc = function (s) { return String(s).replace(/[\\,;]/g, "\\$&").replace(/\n/g, "\\n"); };
    var L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//TaxBachat//EN", "CALSCALE:GREGORIAN"];
    events.forEach(function (e) {
      var d = e.iso.replace(/-/g, "");
      var next = new Date(+d.slice(0, 4), +d.slice(4, 6) - 1, +d.slice(6) + 1);
      var end = "" + next.getFullYear() + String(next.getMonth() + 1).padStart(2, "0") + String(next.getDate()).padStart(2, "0");
      L.push("BEGIN:VEVENT", "UID:" + e.slug + "-" + d + "@taxbachat", "DTSTAMP:" + stamp,
        "DTSTART;VALUE=DATE:" + d, "DTEND;VALUE=DATE:" + end,
        "SUMMARY:" + esc("Last day: " + e.name), "DESCRIPTION:" + esc(e.line + " " + TB.site + "/" + e.slug + "/"),
        "URL:" + TB.site + "/" + e.slug + "/",
        "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(e.name + " is due in a week"), "TRIGGER:-P7D", "END:VALARM",
        "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(e.name + " is due tomorrow"), "TRIGGER:-P1D", "END:VALARM",
        "END:VEVENT");
    });
    L.push("END:VCALENDAR");
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([L.join("\r\n")], { type: "text/calendar" }));
    a.download = filename || "tax-deadlines.ics";
    document.body.appendChild(a);
    a.click();
    a.remove();
  };

  // Days left, counted to the end of the day in India.
  TB.daysLeft = function (iso) {
    var end = new Date(iso + "T23:59:59+05:30").getTime();
    return Math.ceil((end - Date.now()) / 864e5);
  };
  function countdowns() {
    document.querySelectorAll("[data-left]").forEach(function (el) {
      var n = TB.daysLeft(el.getAttribute("data-left"));
      el.textContent = n > 1 ? n + " days left" : n === 1 ? "1 day left" : n === 0 ? "Today is the last day" : "Closed for this year";
    });
    document.querySelectorAll("[data-days]").forEach(function (el) {
      var n = TB.daysLeft(el.getAttribute("data-days"));
      if (n >= 0) el.textContent = n === 0 ? ", today" : ", in " + n + (n === 1 ? " day" : " days");
    });
  }

  function refresh() {
    readList();
    TB.showMine();
    TB.onFresh.forEach(function (f) { f(); });
  }
  addEventListener("pageshow", function (e) {
    if (!e.persisted) return;
    refresh();
    closeMenus();
    readTheme();
    paintTheme();
    paintYear(true);
  });
  addEventListener("storage", function (e) {
    if (e.key === "tb-list") refresh();
    if (e.key === "tb-theme") { readTheme(); paintTheme(); }
    if (e.key === "tb-year" || e.key === null) paintYear(true);
  });

  document.addEventListener("click", function (e) {
    var t = e.target.closest && e.target.closest("[data-saveall],[data-wa],#save,[data-ics-one],[data-copy-from]");
    if (!t) return;
    if (t.hasAttribute("data-saveall")) {
      t.getAttribute("data-saveall").split(" ").forEach(function (s) {
        if (s && TB.list.indexOf(s) < 0) TB.list.push(s);
      });
      TB.saveList();
      location.href = TB.base + "my-list/";
    } else if (t.hasAttribute("data-wa")) {
      TB.whatsapp(t.getAttribute("data-wa"));
    } else if (t.id === "save") {
      TB.toggle(t.getAttribute("data-slug"));
      paintSave();
    } else if (t.hasAttribute("data-ics-one")) {
      TB.ics([JSON.parse(t.getAttribute("data-ics-one"))], t.getAttribute("data-file") || "tax-deadline.ics");
    } else if (t.hasAttribute("data-copy-from")) {
      var src = document.getElementById(t.getAttribute("data-copy-from"));
      if (src) TB.copyText(src.value || src.textContent, t);
    }
  });

  function paintSave() {
    var b = document.getElementById("save");
    if (!b) return;
    var on = TB.list.indexOf(b.getAttribute("data-slug")) >= 0;
    b.setAttribute("aria-pressed", on);
    b.textContent = on ? "Saved to my list" : "Save to my list";
  }
  TB.onFresh.push(paintSave);

  TB.showMine();
  paintTheme();
  paintYear(false);
  countdowns();
  paintSave();
})();
