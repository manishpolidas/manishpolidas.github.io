/* Marks this month in a guide's plan and greys out the dates that have passed. Runs in the browser only. */
(function () {
  var now = new Date();
  var pad = function (n) { return (n < 10 ? "0" : "") + n; };
  var ym = now.getFullYear() + "-" + pad(now.getMonth() + 1);
  var today = ym + "-" + pad(now.getDate());
  var rows = document.querySelectorAll(".guide-months > li[data-m]");
  var i, j, ms, b, pill;
  for (i = 0; i < rows.length; i++) {
    ms = rows[i].getAttribute("data-m").split(" ");
    for (j = 0; j < ms.length; j++) {
      if (ms[j] === ym) {
        rows[i].className += " guide-now";
        b = rows[i].querySelector("b");
        if (b) {
          pill = document.createElement("span");
          pill.className = "pill guide-pill";
          pill.textContent = "This month";
          b.appendChild(pill);
        }
        break;
      }
    }
  }
  var ds = document.querySelectorAll(".guide-dates li[data-d]");
  for (i = 0; i < ds.length; i++) {
    if (ds[i].getAttribute("data-d") < today) ds[i].className += " guide-past";
  }
})();
