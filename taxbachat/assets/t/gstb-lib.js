/* Shared by the GST basics calculators (GST calculator, registration checker, composition calculator). GST is a
   separate tax from income tax: nothing here touches TB.tax. */
(function () {
  var TB = window.TB;
  var G = (TB.gstb = TB.gstb || {});
  // Round to paise.
  G.r2 = function (n) { return Math.round(n * 100 + (n < 0 ? -1e-7 : 1e-7)) / 100; };
  G.near = function (n, lim) { return Math.abs(n - lim) < 1e5 ? TB.T.money(n) : TB.T.lakh(n); };
  // Rupees with paise only when there are some: ₹1,180 or ₹1,180.50
  G.m2 = function (n) {
    n = G.r2(n);
    var neg = n < 0, a = Math.abs(n), whole = Math.abs(a - Math.round(a)) < 1e-9;
    return (neg ? "−" : "") + "₹" + a.toLocaleString("en-IN", { minimumFractionDigits: whole ? 0 : 2, maximumFractionDigits: 2 });
  };
  G.pc = function (r) { return String(+(+r).toFixed(2)) + "%"; };
  G.ul = function (a) { return '<ul class="bullets">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
  // The state's group: "normal" or one of the lower-limit groups in the page data.
  G.group = function (state) {
    var d = TB.T.data() || {}, g = d.groups || {}, k;
    for (k in g) if (g[k].indexOf(state) >= 0) return k;
    return "normal";
  };
  // The GST registration limit (CGST Act section 22) for a kind of supply ("goods", "services" or "both") in a state:
  // { limit (rupees), grp }. Shared by the registration checker (gstb-reg.js) and the business limits meter
  // (biz-limits.js); the page's data must carry the state groups (tools/gst_basics.py GROUPS).
  G.LIM = { // lakh rupees: goods only, services only (or both goods and services)
    normal: [40, 20], g20s10: [20, 20], ne4: [20, 10], p20: [20, 20]
  };
  G.regLimit = function (biz, state) {
    var grp = G.group(state), lim = G.LIM[grp] || G.LIM.normal;
    return { limit: (biz === "goods" ? lim[0] : lim[1]) * 1e5, grp: grp };
  };
})();
