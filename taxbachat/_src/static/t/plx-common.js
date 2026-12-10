/* Planning tools (health cover, education cost, wedding budget): shared sums. */
(function () {
  var P = (window.PLX = {});
  // A typed amount, or the default when the box was left blank.
  P.pick = function (v, k, def) { return v._given && v._given[k] ? +v[k] || 0 : def; };
  // Numbers from a typed list such as "35, 33, 5".
  P.ages = function (s) {
    return String(s || "").split(/[^0-9.]+/).filter(function (x) { return x !== ""; }).map(Number).filter(function (n) { return n >= 0 && n <= 120; });
  };
  // Monthly saving that grows to `target` in `months` at an effective yearly return r.
  P.sip = function (target, r, months) {
    if (target <= 0 || months < 1) return 0;
    var j = Math.pow(1 + r, 1 / 12) - 1;
    if (!j) return target / months;
    return target * j / (Math.pow(1 + j, months) - 1);
  };
  P.up = function (x, step) { return x <= 0 ? 0 : Math.ceil(x / step - 1e-9) * step; };
})();
