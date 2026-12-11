/* The embeddable deadline countdown: embed/next-deadline/?who=salaried|business|senior|all&n=1..3
   Reads the dates from the page's own JSON (built from the same items as the calendar page). No cookies, no storage,
   no requests. ?today=YYYY-MM-DD pretends it is that day (for tests and previews).
   Exposes window.TBEmbed for the tests. */
(function () {
  var AUD = { salaried: ["sal"], business: ["biz", "gst"], senior: ["senior"], all: null };
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var DAY = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];

  function parts(iso) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || ""); return m ? [+m[1], +m[2], +m[3]] : null; }
  function utc(iso) { var p = parts(iso); return p ? Date.UTC(p[0], p[1] - 1, p[2]) : NaN; }
  // Today in India (Asia/Kolkata), the same as TB.todayIST on the main pages.
  function localToday() { return new Date(Date.now() + 330 * 6e4).toISOString().slice(0, 10); }
  function days(iso, today) { return Math.round((utc(iso) - utc(today)) / 864e5); }
  function fmt(iso) {
    var p = parts(iso), d = new Date(utc(iso));
    return DAY[d.getUTCDay()].slice(0, 3) + ", " + p[2] + " " + MON[p[1] - 1] + " " + p[0];
  }
  function fmtLong(iso) { var p = parts(iso); return p[2] + " " + MON[p[1] - 1] + " " + p[0]; }

  // The next n items for an audience on or after today. Dates that fall on the same day all count.
  function pick(items, who, n, today) {
    var tags = AUD.hasOwnProperty(who) ? AUD[who] : AUD.salaried;
    n = Math.max(1, Math.min(3, parseInt(n, 10) || 1));
    var out = items.filter(function (x) {
      if (!(x.iso >= today)) return false;
      if (!tags) return !x.m;
      return x.who.indexOf("all") >= 0 && !x.m || tags.some(function (t) { return x.who.indexOf(t) >= 0; });
    });
    return out.slice(0, n);
  }
  function label(d) { return d === 0 ? "today" : d === 1 ? "day left" : "days left"; }
  function big(d) { return d === 0 ? "0" : String(d); }
  function words(d) { return d === 0 ? "Due today" : d === 1 ? "1 day left" : d + " days left"; }

  function render(data, who, n, today, root) {
    var list = root.querySelector("#ed-l"), foot = root.querySelector("#ed-c");
    var chosen = pick(data.items, who, n, today);
    list.textContent = "";
    chosen.forEach(function (x) {
      var d = days(x.iso, today), li = document.createElement("li"); li.className = "ed-i";
      var c = document.createElement("div"); c.className = "ed-d"; c.setAttribute("aria-hidden", "true");
      var b = document.createElement("b"); b.textContent = big(d);
      var s = document.createElement("span"); s.textContent = label(d);
      c.appendChild(b); c.appendChild(s);
      var t = document.createElement("div");
      var h = document.createElement("div"); h.className = "ed-t"; h.textContent = x.t;
      var m = document.createElement("div"); m.className = "ed-s";
      var tm = document.createElement("time"); tm.setAttribute("datetime", x.iso); tm.textContent = fmt(x.iso);
      m.appendChild(tm); m.appendChild(document.createTextNode(" · " + words(d)));
      t.appendChild(h); t.appendChild(m);
      li.appendChild(c); li.appendChild(t); list.appendChild(li);
    });
    if (!chosen.length) {
      var e = document.createElement("li"); e.className = "ed-n";
      e.textContent = "No dated deadline is left in the list. See the TaxBachat calendar for what is next.";
      list.appendChild(e);
    }
    if (foot) foot.textContent = "Dates checked " + fmtLong(data.checked) + ". Information, not advice.";
    return chosen.map(function (x) { return { id: x.id, iso: x.iso, days: days(x.iso, today), title: x.t }; });
  }

  window.TBEmbed = { pick: pick, days: days, fmt: fmt, today: localToday, render: render };

  var node = document.getElementById("tb-data"), root = document.getElementById("ed");
  if (!node || !root) return;
  var data = JSON.parse(node.textContent), q = new URLSearchParams(location.search);
  var who = q.get("who") || "salaried", n = q.get("n") || "1", fixed = /^\d{4}-\d{2}-\d{2}$/.test(q.get("today") || "") ? q.get("today") : "";
  function paint() { render(data, who, n, fixed || localToday(), root); }
  paint();
  // Count again just after midnight, so a page left open stays right.
  if (!fixed) {
    (function tick() {
      var ist = Date.now() + 330 * 6e4, wait = 864e5 - (ist % 864e5) + 5000; // just after midnight in India
      setTimeout(function () { paint(); tick(); }, Math.min(wait, 2147483000));
    })();
  }
})();
