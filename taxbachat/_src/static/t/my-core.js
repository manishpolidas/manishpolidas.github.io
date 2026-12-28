/* My TaxBachat, the part that does the sums: profiles, saved calculations, links, the savings tracker,
   backups and the report. Nothing here reads or writes the page or localStorage: each function takes what
   was read (a "store" is {key: the raw string localStorage holds}) and returns what to show or write, so
   tests can call them on TB.my. my-page.js does the reading, writing and drawing. */
(function () {
  var TB = window.TB, my = (TB.my = TB.my || {});
  var L = TB.tax.L; // tax.js loads first on every page that has this script
  // The rate a break's "up to" is worked at: the top new-regime slab plus cess, 31.2% (config.TOP_RATE, the same
  // definition; taxjs.py fails the build if the two differ).
  var TOP = Math.round(TB.tax.slabsFor("new", 30, true, TB.tax.YEAR).pop().rate * (1 + L.cess) * 1e6) / 1e6;
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
    "November", "December"];

  function json(raw, d) {
    if (raw == null) return d;
    try { var x = JSON.parse(raw); return x == null ? d : x; } catch (e) { return d; }
  }
  function isObj(x) { return !!x && typeof x === "object" && !Array.isArray(x); }
  function keys(o) { return isObj(o) ? Object.keys(o) : []; }
  function assign(a, b) { keys(b).forEach(function (k) { a[k] = b[k]; }); return a; }
  // JSON with its keys sorted, to tell whether two values are the same.
  function canon(x) {
    if (Array.isArray(x)) return "[" + x.map(canon).join(",") + "]";
    if (isObj(x)) return "{" + keys(x).sort().map(function (k) { return JSON.stringify(k) + ":" + canon(x[k]); }).join(",") + "}";
    return JSON.stringify(x === undefined ? null : x);
  }
  function strArr(raw) {
    var a = json(raw, []);
    return Array.isArray(a) ? a.filter(function (s) { return typeof s === "string" && s; }) : [];
  }
  function union(a, b) {
    var out = a.slice();
    b.forEach(function (s) { if (out.indexOf(s) < 0) out.push(s); });
    return out;
  }
  // "A", "A and B", "A, B and C"; more than three become "A, B, C and 2 more".
  function and(xs, most) {
    most = most || 3;
    if (xs.length > most + 1) xs = xs.slice(0, most).concat([(xs.length - most) + " more"]);
    return xs.length < 2 ? xs.join("") : xs.slice(0, -1).join(", ") + " and " + xs[xs.length - 1];
  }
  function cleanName(s) { return String(s == null ? "" : s).replace(/\s+/g, " ").trim().slice(0, 40); }
  function words(slug) { var s = String(slug).replace(/-/g, " "); return s.charAt(0).toUpperCase() + s.slice(1); }
  my.json = json; my.canon = canon; my.and = and;
  my.isOurs = function (k) { return typeof k === "string" && k.indexOf("tb-") === 0 && k.length <= 120; };

  // ---------------------------------------------------------------- profiles

  // The shared profile's keys (TOOLS.md), how this page labels them, and which hold rupees a year.
  my.PKEYS = ["salary", "basic", "hra", "rent", "city", "age", "regime", "home", "prin", "epf", "res", "state"];
  my.AMOUNTS = ["salary", "basic", "hra", "rent", "home", "prin", "epf"];
  my.PLABEL = { salary: "Gross salary a year", basic: "Basic pay a year", hra: "HRA a year", rent: "Rent you pay a year",
    city: "City", age: "Age", regime: "Regime", home: "Home-loan interest a year", prin: "Home-loan principal a year",
    epf: "Your EPF a year", res: "Where you live for tax", state: "State" };
  my.CHOICES = { city: { metro: "Metro (50% HRA city)", other: "Other city" }, regime: { "new": "New regime", old: "Old regime" },
    res: { res: "Resident", nr: "Non-resident" } };
  my.MAXP = 12;

  // From what the browser holds to {list: [{id, name, p}], active, write}. tb-profile is the live copy of the
  // active profile (calculators read and write it); before profiles, it was the only one, so it becomes "Me".
  // write is true when storage should be brought up to date.
  my.migrate = function (store) {
    store = store || {};
    var live = json(store["tb-profile"], null);
    if (!isObj(live)) live = null;
    var raw = json(store["tb-profiles"], null), list = [], seen = {};
    (Array.isArray(raw) ? raw : []).forEach(function (x) {
      if (!isObj(x) || typeof x.id !== "string" || !/^[\w-]{1,40}$/.test(x.id) || seen[x.id]) return;
      seen[x.id] = 1;
      list.push({ id: x.id, name: cleanName(x.name) || "Profile " + (list.length + 1), p: isObj(x.p) ? assign({}, x.p) : {} });
    });
    if (!list.length) return { list: [{ id: "me", name: "Me", p: live || {} }], active: "me", write: !!(live && keys(live).length) };
    var a = store["tb-profile-active"], act = json(a, a), write = list.length !== raw.length;
    if (typeof act !== "string" || !seen[act]) { act = list[0].id; write = true; }
    var cur = list.filter(function (x) { return x.id === act; })[0];
    if (live) { if (canon(live) !== canon(cur.p)) { cur.p = live; write = true; } }
    else if (keys(cur.p).length) write = true;
    return { list: list, active: act, write: write };
  };
  my.activeProfile = function (st) { return st.list.filter(function (x) { return x.id === st.active; })[0] || st.list[0]; };
  // What to write for a state: the list, the active id, and the active profile as tb-profile for the calculators.
  my.profileStore = function (st) {
    return { "tb-profiles": JSON.stringify(st.list), "tb-profile-active": JSON.stringify(st.active),
      "tb-profile": JSON.stringify(my.activeProfile(st).p) };
  };
  function copyState(st) {
    return { list: st.list.map(function (x) { return { id: x.id, name: x.name, p: assign({}, x.p) }; }), active: st.active };
  }
  function nameError(st, name, id) {
    if (!name) return "Give the profile a name.";
    var clash = st.list.filter(function (x) { return x.id !== id && x.name.toLowerCase() === name.toLowerCase(); })[0];
    return clash ? "You already have a profile called " + clash.name + "." : "";
  }
  my.newId = function (now) {
    return "p" + Math.floor(now || Date.now()).toString(36) + Math.floor(Math.random() * 1296).toString(36);
  };
  my.addProfile = function (st, name, id) {
    name = cleanName(name);
    if (st.list.length >= my.MAXP) return { error: "You can keep up to " + my.MAXP + " profiles." };
    var err = nameError(st, name);
    if (err) return { error: err };
    var s = copyState(st);
    id = id || my.newId();
    s.list.push({ id: id, name: name, p: {} });
    return { state: s, id: id };
  };
  my.renameProfile = function (st, id, name) {
    name = cleanName(name);
    var err = nameError(st, name, id);
    if (err) return { error: err };
    var s = copyState(st);
    s.list.forEach(function (x) { if (x.id === id) x.name = name; });
    return { state: s };
  };
  my.deleteProfile = function (st, id) {
    if (st.list.length < 2) return { error: "You need at least one profile." };
    var s = copyState(st);
    s.list = s.list.filter(function (x) { return x.id !== id; });
    if (s.active === id) s.active = s.list[0].id;
    return { state: s };
  };
  // Make id the active profile. live is what tb-profile holds now: it goes back into the profile being left,
  // so figures a calculator saved to the profile are kept.
  my.switchProfile = function (st, id, live) {
    var s = copyState(st);
    if (!s.list.some(function (x) { return x.id === id; })) return s;
    if (isObj(live)) my.activeProfile(s).p = assign({}, live);
    s.active = id;
    return s;
  };
  // A field as typed to the value the profile keeps: rupees as whole numbers in a string ("1500000"), the age in
  // years, and the choices' own codes. "" means not set.
  my.cleanValue = function (k, text, states) {
    var t = String(text == null ? "" : text).trim();
    if (my.AMOUNTS.indexOf(k) >= 0) { var n = TB.tax ? TB.tax.parse(t) : Math.round(+t.replace(/[₹,\s]/g, "")) || 0; return n > 0 ? String(n) : ""; }
    if (k === "age") { var a = parseInt(t, 10); return a > 0 && a <= 120 ? String(a) : ""; }
    if (k === "state") return states && states[t] ? t : "";
    if (my.CHOICES[k]) return my.CHOICES[k][t] ? t : "";
    return t;
  };
  my.setField = function (st, k, v) {
    var s = copyState(st), p = my.activeProfile(s).p;
    if (v === "" || v == null) delete p[k]; else p[k] = String(v);
    return s;
  };
  // A profile value as words: ₹15,00,000, Metro (50% HRA city), Karnataka.
  my.showValue = function (k, v, states) {
    if (v == null || v === "") return "";
    if (my.AMOUNTS.indexOf(k) >= 0) { var n = TB.tax ? TB.tax.parse(v) : +v; return n ? TB.inr(n, true) : String(v); }
    if (k === "state") return (states && states[v]) || String(v);
    if (my.CHOICES[k]) return my.CHOICES[k][v] || String(v);
    return String(v);
  };
  my.hasProfileData = function (st) { return st.list.length > 1 || st.list.some(function (x) { return keys(x.p).length > 0; }); };

  // ---------------------------------------------------------------- saved calculations

  // Calculators that keep their numbers under keys of their own, from before tb-t-<slug>.
  my.PINNED = { "tb-calc": "old-vs-new", "tb-sim": "salary-simulator" };

  // tools.json to {slug: {name, blurb, url}}, with each url made a path on this site.
  my.toolMap = function (tj) {
    var m = {};
    ((tj && Array.isArray(tj.tools)) ? tj.tools : []).forEach(function (t) {
      if (!t || typeof t.slug !== "string") return;
      var u = String(t.url || ""), site = TB.site + "/";
      m[t.slug] = { name: t.name || words(t.slug), blurb: t.blurb || "", url: u.indexOf(site) === 0 ? TB.base + u.slice(site.length) : TB.base + t.slug + "/" };
    });
    return m;
  };

  // Every saved calculation, newest first: [{slug, key, name, summary, at, v, url, gone}]. tools is toolMap() or
  // null while it isn't known; gone means the calculator is no longer on the site.
  my.saved = function (store, tools) {
    var out = [], index = strArr(store["tb-t-index"]);
    keys(store).forEach(function (k) {
      var pinned = my.PINNED[k], slug = k.indexOf("tb-t-") === 0 && k !== "tb-t-index" ? k.slice(5) : pinned;
      if (!slug) return;
      if (pinned && isObj(json(store["tb-t-" + pinned], null))) return;   // the page also keeps its Recent entry: list that one
      var x = json(store[k], null);
      if (!isObj(x)) return;
      var t = tools ? tools[slug] : null;
      out.push({
        slug: slug, key: k,
        name: (t && t.name) || (typeof x.name === "string" && x.name.trim()) || words(slug),
        summary: !pinned && typeof x.summary === "string" ? x.summary : "",
        at: typeof x.at === "number" && isFinite(x.at) ? x.at : 0,
        v: pinned ? x : isObj(x.v) ? x.v : {},
        url: t ? t.url : TB.base + slug + "/",
        gone: !!tools && !t,
        rank: index.indexOf(slug) < 0 ? 1e6 : index.indexOf(slug)
      });
    });
    out.sort(function (a, b) { return (b.at - a.at) || (a.rank - b.rank) || (a.name < b.name ? -1 : a.name > b.name ? 1 : 0); });
    return out;
  };
  // What deleting one saved calculation writes: drop its key, take it out of the index.
  my.dropSaved = function (store, key) {
    var slug = key.indexOf("tb-t-") === 0 ? key.slice(5) : my.PINNED[key] || "", put = {}, drop = [key];
    Object.keys(my.PINNED).forEach(function (p) { if (my.PINNED[p] === slug && p !== key && store[p] != null) drop.push(p); });   // old vs new and the simulator keep two keys
    if (slug && key.indexOf("tb-t-") !== 0 && store["tb-t-" + slug] != null) drop.push("tb-t-" + slug);
    if (slug && store["tb-t-index"] != null) {
      var ix = strArr(store["tb-t-index"]).filter(function (s) { return s !== slug; });
      put["tb-t-index"] = JSON.stringify(ix);
    }
    return { put: put, drop: drop };
  };

  // A link that opens a calculator with these values, as the calculator's own "Copy link" builds it: amounts
  // as plain rupees ("15,00,000" and "15l" become 1500000), choices as they are, nothing left blank. Text
  // someone typed (a name, a pasted statement) stays out, as text boxes stay out of the calculators' links.
  var AMOUNT = /^[-−]?(\d+\.?\d*|\.\d+)(cr|crore|crores|l|lakh|lakhs|lac|lacs|k|%)?$/i;
  my.linkValue = function (x) {
    if (x == null || typeof x === "object") return null;
    var s = String(x).trim();
    if (s === "") return null;
    var bare = s.replace(/[₹,\s]/g, "");
    if (AMOUNT.test(bare)) {
      var n = TB.tax ? TB.tax.parse(bare, { dec: true, neg: true }) : parseFloat(bare.replace("−", "-"));
      return String(Math.round(n * 1e6) / 1e6);
    }
    return /^[\w.:-]{1,40}$/.test(s) ? s : null;
  };
  // The "#?a=1&b=x" part of such a link ("" when there is nothing to carry).
  my.query = function (v) {
    var p = [];
    keys(v).forEach(function (k) {
      var x = my.linkValue(v[k]);
      if (x != null && /^[\w-]{1,60}$/.test(k)) p.push(encodeURIComponent(k) + "=" + encodeURIComponent(x));
    });
    return p.length ? "#?" + p.join("&") : "";
  };
  my.link = function (slug, v) { return TB.site + "/" + slug + "/" + my.query(v); };

  // ---------------------------------------------------------------- named scenarios
  // A scenario is a saved calculation with a name: "Base plan", "With home loan", "After appraisal". They live in one
  // key, tb-scenarios: {v: 1, list: [{id, slug, name, at, v, summary, facts, inputs}]}. The single saved calculation
  // each calculator keeps (tb-t-<slug>) is not touched, so everything saved before this existed still works.
  //   v       the form's raw values, to reopen the calculator with
  //   facts   [[label, number or text]] from the result (tax, take-home...), for comparing
  //   inputs  [[label, shown value]] for the fields that were changed, for comparing
  my.SC_KEY = "tb-scenarios";
  my.SC_MAX = 30;
  function clip(s, n) { return String(s == null ? "" : s).replace(/\s+/g, " ").trim().slice(0, n || 120); }
  function pairs(a, max) {
    var out = [];
    (Array.isArray(a) ? a : []).forEach(function (p) {
      if (!Array.isArray(p) || typeof p[0] !== "string" || !p[0].trim() || out.length >= max) return;
      var x = p[1];
      out.push([clip(p[0], 80), typeof x === "number" && isFinite(x) ? x : clip(x)]);
    });
    return out;
  }
  function scClean(e) {
    if (!isObj(e) || typeof e.id !== "string" || !e.id || typeof e.slug !== "string" || !/^[a-z0-9-]{1,80}$/.test(e.slug)) return null;
    var name = cleanName(e.name);
    if (!name) return null;
    var v = {};
    keys(isObj(e.v) ? e.v : {}).slice(0, 80).forEach(function (k) {
      if (/^[\w-]{1,60}$/.test(k) && (typeof e.v[k] === "string" || typeof e.v[k] === "number")) v[k] = String(e.v[k]).slice(0, 200);
    });
    return { id: e.id.slice(0, 40), slug: e.slug, name: name, at: typeof e.at === "number" && isFinite(e.at) ? e.at : 0, v: v,
      summary: clip(e.summary, 200), facts: pairs(e.facts, 40), inputs: pairs(e.inputs, 60) };
  }
  // Every scenario in a store, newest first. Anything unreadable is left out rather than failing.
  my.scenarios = function (store) {
    var o = json((store || {})[my.SC_KEY], null), a = Array.isArray(o) ? o : isObj(o) && Array.isArray(o.list) ? o.list : [], seen = {};
    var out = a.map(scClean).filter(function (x) { if (!x || seen[x.id]) return false; seen[x.id] = 1; return true; });
    out.sort(function (p, q) { return q.at - p.at; });
    return out;
  };
  function scPut(list) {
    return list.length ? { put: (function () { var o = {}; o[my.SC_KEY] = JSON.stringify({ v: 1, list: list }); return o; })(), drop: [] } : { put: {}, drop: [my.SC_KEY] };
  }
  function scNameError(list, slug, name, id) {
    if (!name) return "Give the scenario a name.";
    var clash = list.filter(function (x) { return x.id !== id && x.slug === slug && x.name.toLowerCase() === name.toLowerCase(); })[0];
    return clash ? "You already have a scenario called " + clash.name + " for this calculator." : "";
  }
  // Save e ({slug, name, v, summary, facts, inputs}) as a new scenario: {error} or {list, put, drop, id}.
  my.addScenario = function (store, e, now) {
    var list = my.scenarios(store), n = cleanName(e && e.name);
    if (!e || typeof e.slug !== "string" || !/^[a-z0-9-]{1,80}$/.test(e.slug)) return { error: "That calculator can’t be saved as a scenario." };
    if (list.length >= my.SC_MAX) return { error: "You can keep up to " + my.SC_MAX + " scenarios. Delete one first." };
    var err = scNameError(list, e.slug, n);
    if (err) return { error: err };
    var id = "s" + Math.floor(now || Date.now()).toString(36) + Math.floor(Math.random() * 1296).toString(36);
    var x = scClean({ id: id, slug: e.slug, name: n, at: now || Date.now(), v: e.v, summary: e.summary, facts: e.facts, inputs: e.inputs });
    if (!x) return { error: "That calculator can’t be saved as a scenario." };
    list.unshift(x);
    var w = scPut(list);
    return { list: list, put: w.put, drop: w.drop, id: id };
  };
  my.renameScenario = function (store, id, name) {
    var list = my.scenarios(store), x = list.filter(function (s) { return s.id === id; })[0], n = cleanName(name);
    if (!x) return { error: "That scenario is no longer there." };
    var err = scNameError(list, x.slug, n, id);
    if (err) return { error: err };
    x.name = n;
    var w = scPut(list);
    return { list: list, put: w.put, drop: w.drop };
  };
  my.deleteScenario = function (store, id) {
    var list = my.scenarios(store).filter(function (s) { return s.id !== id; }), w = scPut(list);
    return { list: list, put: w.put, drop: w.drop };
  };
  // A saved calculation from my.saved() as a scenario entry: its values and its one-line result. (Calculators that keep
  // their numbers under older keys, like old-vs-new, have no result line saved, so only their numbers are kept.)
  my.FIELD_LABELS = { gross: "Gross salary", basic: "Basic pay", other: "Other income", enps: "Employer NPS", hra: "HRA received", rent: "Rent paid",
    c80: "Section 80C", nps1b: "NPS, 80CCD(1B)", d80: "Health insurance, 80D", home: "Home-loan interest", e80: "Education loan, 80E",
    g80: "Donations, 80G", oth: "Other deductions", pt: "Professional tax", age: "Age", emp: "Employer", city: "City", salary: "Salary",
    regime: "Regime", inc: "Income" };
  function label(k) { return my.FIELD_LABELS[k] || words(k.replace(/_/g, " ")); }
  my.scenarioFrom = function (s, name) {
    var v = {}, inputs = [];
    function take(o, flat) {
      keys(o).forEach(function (k) {
        var x = o[k];
        if (isObj(x) && !flat) return take(x, true);
        if (typeof x !== "string" && typeof x !== "number") return;
        if (!flat) v[k] = x;
        var t = String(x).trim();
        if (t !== "" && t !== "0" && /^[\w-]{1,60}$/.test(k)) inputs.push([label(k), t]);
      });
    }
    take(s.v || {}, false);
    return { slug: s.slug, name: name, v: v, summary: s.summary || "", facts: s.summary ? [["Result", s.summary]] : [], inputs: inputs };
  };

  // "₹1,50,000" for a number, the text itself otherwise, a dash for nothing.
  my.fmtFact = function (x) {
    if (x == null || x === "") return "—";
    if (typeof x === "number") return (x < 0 ? "−₹" : "₹") + Math.abs(Math.round(x)).toLocaleString("en-IN");
    return String(x);
  };
  function numOf(x) {
    if (typeof x === "number") return x;
    var m = /^[-−]?\s*₹?\s*([\d,]+(?:\.\d+)?)$/.exec(String(x == null ? "" : x).trim());
    if (!m) return null;
    return (/^[-−]/.test(String(x).trim()) ? -1 : 1) * parseFloat(m[1].replace(/,/g, ""));
  }
  var KEYFACT = /tax|regime|take-home|take home|in-hand|net |saving|refund|payable|liab/i;
  // Two scenarios side by side: {rows: [{label, a, b, delta, diff, key, kind}], sameTool}. kind is "result" or "input";
  // delta is B minus A in rupees when both are amounts. Results come first, the ones about tax and take-home on top.
  my.compare = function (a, b) {
    var rows = [];
    function build(kind, la, lb) {
      var ma = {}, mb = {}, order = [];
      la.forEach(function (p) { if (!(p[0] in ma)) { ma[p[0]] = p[1]; order.push(p[0]); } });
      lb.forEach(function (p) { if (!(p[0] in mb)) { mb[p[0]] = p[1]; if (!(p[0] in ma)) order.push(p[0]); } });
      order.forEach(function (l) {
        var x = ma[l], y = mb[l], nx = numOf(x), ny = numOf(y);
        var diff = (nx != null && ny != null) ? nx !== ny : String(x == null ? "" : x) !== String(y == null ? "" : y);
        var d = nx != null && ny != null && nx !== ny ? ny - nx : null;
        rows.push({ label: l, a: my.fmtFact(x), b: my.fmtFact(y), diff: diff,
          delta: d == null ? "" : (d > 0 ? "+" : "−") + "₹" + Math.abs(Math.round(d)).toLocaleString("en-IN"),
          key: kind === "result" && KEYFACT.test(l), kind: kind });
      });
    }
    build("result", a.facts || [], b.facts || []);
    rows.sort(function (p, q) { return (q.key ? 1 : 0) - (p.key ? 1 : 0); });
    var results = rows.splice(0, rows.length);
    build("input", a.inputs || [], b.inputs || []);
    return { rows: results.concat(rows), sameTool: a.slug === b.slug };
  };

  // ---------------------------------------------------------------- dates (India time unless told otherwise)

  function parts(t, off) {
    var d = new Date(t + off * 6e4);
    return { y: d.getUTCFullYear(), m: d.getUTCMonth(), d: d.getUTCDate(), h: d.getUTCHours(), mi: d.getUTCMinutes() };
  }
  function pad(n) { return ("0" + n).slice(-2); }
  function zone(t, off) { return off == null ? -new Date(t).getTimezoneOffset() : off; }
  my.dateWords = function (t, off) { var p = parts(t, off == null ? 330 : off); return p.d + " " + MONTHS[p.m] + " " + p.y; };
  // "today at 3:45 pm", "yesterday at 9:05 am", "on 3 December 2026", in the browser's time unless off (minutes
  // ahead of UTC) is given.
  my.when = function (at, now, off) {
    if (!at) return "";
    off = zone(at, off);
    var a = parts(at, off), n = parts(now == null ? Date.now() : now, off);
    var days = Math.round((Date.UTC(n.y, n.m, n.d) - Date.UTC(a.y, a.m, a.d)) / 864e5);
    var clock = (a.h % 12 || 12) + ":" + pad(a.mi) + " " + (a.h < 12 ? "am" : "pm");
    if (days === 0) return "today at " + clock;
    if (days === 1) return "yesterday at " + clock;
    return "on " + a.d + " " + MONTHS[a.m] + " " + a.y;
  };
  // 2026-12-08 15:45, for spreadsheets.
  my.stamp = function (at, off) {
    var p = parts(at, zone(at, off));
    return p.y + "-" + pad(p.m + 1) + "-" + pad(p.d) + " " + pad(p.h) + ":" + pad(p.mi);
  };
  // The tax year a moment falls in, by the date in India: 1 April to 31 March.
  my.taxYear = function (now) {
    var p = parts(now == null ? Date.now() : now, 330), s = p.m >= 3 ? p.y : p.y - 1;
    return s + "-" + pad((s + 1) % 100);
  };
  my.yearEnd = function (year) { return (parseInt(year, 10) + 1) + "-03-31"; };
  my.yearWords = function (year) { return "31 March " + (parseInt(year, 10) + 1); };
  // Days left to the end of a day in India, counted as the rest of the site counts them (TB.daysLeft).
  my.daysLeft = function (iso, now) {
    return TB.daysLeft(iso, now);
  };
  // Calendar months left in the tax year, this one included: 4 in December (December to March), 0 once it ends.
  my.monthsLeft = function (year, now) {
    var p = parts(now == null ? Date.now() : now, 330), end = parseInt(year, 10) + 1;
    return Math.max(0, Math.min(12, end * 12 + 2 - (p.y * 12 + p.m) + 1));
  };

  // ---------------------------------------------------------------- the savings tracker

  // The limits it tracks for tax year 2026-27 (TB.tax.L), with the break each one is about.
  my.ROWS = [
    { k: "c80", name: "80C (now section 123)", what: "PPF, ELSS, EPF and VPF, life insurance, children’s tuition fees, home-loan principal",
      limit: L.c80, brk: "section-80c" },
    { k: "nps", name: "NPS, 80CCD(1B) (now section 124)", what: "Your own NPS Tier I account, on top of 80C", limit: L.nps1b,
      brk: "nps-extra-50000" },
    { k: "d80", name: "Health insurance, 80D (now section 126)", what: "For you, your spouse and your children", limit: L.d80,
      senior: L.d80Senior, flag: "sr", flagText: "You or your spouse is 60 or older", brk: "health-insurance-80d" },
    { k: "d80p", name: "Your parents’ health insurance, 80D", what: "A separate limit for your parents", limit: L.d80,
      senior: L.d80Senior, flag: "psr", flagText: "A parent is 60 or older", brk: "parents-health-insurance-80d" },
    { k: "home", name: "Home-loan interest, 24(b) (now section 22)", what: "Interest on a loan for the home you live in",
      limit: L.home24b, brk: "home-loan-interest-24b" }
  ];
  my.MAXEXTRA = 10;
  function rupees(x) { x = +x; return isFinite(x) && x > 0 ? Math.round(x) : 0; }
  function row(def, val) {
    val = isObj(val) ? val : {};
    var plan = val.plan == null || val.plan === "" || !isFinite(+val.plan) ? null : Math.max(0, Math.round(+val.plan));
    var done = rupees(val.done), lim = def.limit || 0, tracked = plan != null || done > 0;
    var target = plan != null ? plan : done > 0 ? lim || done : 0;
    return {
      k: def.k, name: def.name, limit: lim, plan: plan, done: done, tracked: tracked, target: target,
      counts: lim ? Math.min(done, lim) : done,                       // what counts towards the deduction
      left: Math.max(0, (lim ? Math.min(target, lim) : target) - done), // what's left of the plan, within the limit
      over: lim && done > lim ? done - lim : 0,                        // done beyond the limit, which counts for nothing
      planOver: lim && plan != null && plan > lim ? plan - lim : 0,
      share: target > 0 ? Math.min(1, done / target) : done > 0 ? 1 : 0,
      extra: !!def.extra, def: def
    };
  }
  // One profile's year: {v: {key: {plan, done}}, sr, psr, extra: [{id, name, limit}], at}. Returns the rows with
  // their limits and what's left, and the totals over the rows in use (a plan typed or something done).
  my.track = function (entry, prof) {
    entry = isObj(entry) ? entry : {};
    // The 80D limit for you and your spouse is the senior one when the profile's age is 60 or more, unless it was set by hand.
    var srDef = isObj(prof) && TB.tax && TB.tax.parse && TB.tax.parse(prof.age) >= 60;
    var v = isObj(entry.v) ? entry.v : {};
    var rows = my.ROWS.map(function (d) {
      return row({ k: d.k, name: d.name, limit: d.flag && (entry[d.flag] != null ? entry[d.flag] : (d.flag === "sr" && srDef)) ? d.senior : d.limit, base: d }, v[d.k]);
    });
    (Array.isArray(entry.extra) ? entry.extra : []).forEach(function (x) {
      if (isObj(x) && typeof x.id === "string" && x.id) rows.push(row({ k: x.id, name: cleanName(x.name) || "Your own", limit: rupees(x.limit), extra: true }, v[x.id]));
    });
    var tot = { target: 0, done: 0, counts: 0, left: 0, n: 0 };
    rows.forEach(function (r) {
      if (!r.tracked) return;
      tot.n++; tot.target += r.target; tot.done += r.done; tot.counts += r.counts; tot.left += r.left;
    });
    tot.share = tot.target ? Math.min(1, tot.done / tot.target) : 0;
    return { rows: rows, tot: tot };
  };
  // About how much a month finishes the plan by 31 March, in round hundreds.
  my.perMonth = function (left, months) { return left > 0 && months > 0 ? Math.ceil(left / months / 100) * 100 : 0; };
  // What a row's line under its bar says.
  my.rowNote = function (r, months) {
    var inr = function (n) { return TB.inr(n, true); };
    if (!r.tracked) return { cls: "mu", text: "Type a plan, or what you’ve done so far." };
    var bits = [], cls = "";
    if (r.over) { bits.push(inr(r.over) + " over the " + inr(r.limit) + " limit: only " + inr(r.limit) + " counts."); cls = "bad"; }
    else if (r.planOver) bits.push("Your plan is above the " + inr(r.limit) + " limit: only " + inr(r.limit) + " counts.");
    if (r.target === 0) bits.unshift("Not in your plan.");
    else if (!r.left) { bits.unshift("Done: you’ve reached " + (r.plan != null ? "your plan." : "the limit.")); cls = cls || "ok"; }
    else if (months > 0) {
      var pm = my.perMonth(r.left, months);
      bits.unshift(inr(r.left) + " left" + (months > 1 ? ": about " + inr(pm) + " a month until March." : " this month."));
    } else bits.unshift(inr(r.left) + " short of your plan.");
    return { cls: cls, text: bits.join(" ") };
  };
  // What the five limits in the tracker take off old-regime tax on the salary in the profile, worked out by the
  // site's tax engine: for what's done (up to each limit) and for the whole plan. Rows people add are left out:
  // their rules vary (some donations count at 50%). null without a salary.
  my.taxCut = function (p, t) {
    if (!TB.tax || !TB.tax.compute || !isObj(p)) return null;
    var S = TB.tax.parse(p.salary);
    if (!S) return null;
    var o = { regime: "old", salary: S, age: TB.tax.parse(p.age) || 0, resident: p.res !== "nr" };
    var base = TB.tax.compute(o).total;
    function cut(which) {
      var ded = 0, home = 0;
      t.rows.forEach(function (r) {
        if (!r.tracked || r.extra) return;
        var x = which === "done" ? r.counts : r.limit ? Math.min(r.target, r.limit) : r.target;
        if (r.k === "home") home += x; else ded += x;
      });
      return Math.max(0, base - TB.tax.compute(assign({ dedOld: ded, hp: -home }, o)).total);
    }
    return { salary: S, base: base, done: cut("done"), plan: cut("plan") };
  };
  // The years the tracker has, newest first, with this year always there.
  my.trackerYears = function (tracker, current) {
    var ys = keys(tracker).filter(function (y) { return /^\d{4}-\d{2}$/.test(y); });
    if (ys.indexOf(current) < 0) ys.push(current);
    return ys.sort().reverse();
  };

  // ---------------------------------------------------------------- backups

  my.backup = function (store, now) {
    var k = {};
    keys(store).sort().forEach(function (x) { if (my.isOurs(x) && typeof store[x] === "string") k[x] = store[x]; });
    return { app: "TaxBachat", kind: "backup", version: 1, site: TB.site + "/", saved: new Date(now == null ? Date.now() : now).toISOString(),
      note: "Everything TaxBachat kept in one browser. Restore it on the My TaxBachat page: " + TB.site + "/my/", keys: k };
  };
  // A backup file's text to {keys, n, skipped} or {error}. Takes this page's files, or a plain {tb-...: ...} object.
  my.readBackup = function (text) {
    var o;
    try { o = JSON.parse(String(text).replace(/^﻿/, "")); } catch (e) { return { error: "That file isn’t a TaxBachat backup: it can’t be read as JSON." }; }
    if (!isObj(o)) return { error: "That file isn’t a TaxBachat backup." };
    var src = isObj(o.keys) ? o.keys : o, out = {}, n = 0, skipped = 0;
    keys(src).forEach(function (k) {
      var v = src[k];
      if (!my.isOurs(k) || v == null) { if (src !== o || !/^(app|kind|version|site|saved|note)$/.test(k)) skipped++; return; }
      out[k] = typeof v === "string" ? v : JSON.stringify(v);
      n++;
    });
    if (!n) return { error: "That file has no TaxBachat data in it." };
    return { keys: out, n: n, skipped: skipped, saved: typeof o.saved === "string" ? o.saved : "", newer: typeof o.version === "number" && o.version > 1 };
  };

  // What the store becomes after importing inc. "replace" is the file exactly. "merge" keeps everything here and
  // adds what only the file has: of two copies of a saved calculation or a tracker year the newer one stays;
  // lists are joined; profiles are matched by id, then by name, and a matched profile here keeps its figures and
  // gains any it lacks; anything else already here stays as it is.
  my.plan = function (cur, inc, mode) {
    var out = {};
    if (mode === "replace") { keys(inc).forEach(function (k) { if (my.isOurs(k)) out[k] = inc[k]; }); return out; }
    assign(out, cur);
    var calcs = false;
    keys(inc).forEach(function (k) {
      if (!my.isOurs(k) || /^tb-(profile|profiles|profile-active|tracker|t-index)$/.test(k)) return;
      var a = cur[k], b = inc[k];
      if (a == null) { out[k] = b; if (k.indexOf("tb-t-") === 0) calcs = true; return; }
      if (a === b) return;
      if (k === my.SC_KEY) {
        var sa = my.scenarios(cur), sb = my.scenarios(inc), have = {}, merged = sa.slice();
        sa.forEach(function (x) { have[x.id] = 1; });
        sb.forEach(function (x) { if (!have[x.id] && merged.length < my.SC_MAX) merged.push(x); });
        if (merged.length !== sa.length) { merged.sort(function (p, q) { return q.at - p.at; }); out[k] = scPut(merged).put[k]; }
        return;
      }
      if (k === my.AUDIT_KEY && TB.audit) {
        var mt = TB.audit.text(TB.audit.merge(TB.audit.parse(a), TB.audit.parse(b)));
        if (mt !== a) out[k] = mt;
        return;
      }
      if (k === "tb-list" || k === "tb-fav") { var u = union(strArr(a), strArr(b)); if (canon(u) !== canon(strArr(a))) out[k] = JSON.stringify(u); return; }
      if (k.indexOf("tb-t-") === 0) {
        var x = json(a, null), y = json(b, null);
        if (isObj(y) && (!isObj(x) || (+y.at || 0) > (+x.at || 0))) { out[k] = b; calcs = true; }
      }
    });
    // The index of saved calculations: both lists, newest first.
    var ia = strArr(cur["tb-t-index"]), ib = strArr(inc["tb-t-index"]);
    if (ib.some(function (s) { return ia.indexOf(s) < 0; }) || (calcs && cur["tb-t-index"] != null)) {
      var at = function (s) { var e = json(out["tb-t-" + s], null); return isObj(e) ? +e.at || 0 : 0; };
      var ix = union(ia, ib).map(function (s, i) { return [s, at(s), i]; });
      ix.sort(function (p, q) { return q[1] - p[1] || p[2] - q[2]; });
      out["tb-t-index"] = JSON.stringify(ix.map(function (p) { return p[0]; }));
    }
    // Profiles.
    var map = {};
    if (inc["tb-profile"] != null || inc["tb-profiles"] != null) {
      var A = my.migrate(cur), B = my.migrate(inc), list = copyState(A).list;
      var here = cur["tb-profiles"] != null || my.hasProfileData(A);
      B.list.forEach(function (b) {
        var m = list.filter(function (x) { return x.id === b.id; })[0] ||
          list.filter(function (x) { return x.name.toLowerCase() === b.name.toLowerCase(); })[0];
        if (m) {
          map[b.id] = m.id;
          keys(b.p).forEach(function (k) { if (m.p[k] == null || m.p[k] === "") m.p[k] = b.p[k]; });
        } else {
          var id = b.id;
          while (list.some(function (x) { return x.id === id; })) id += "x";
          map[b.id] = id;
          list.push({ id: id, name: b.name, p: assign({}, b.p) });
        }
      });
      var st = { list: list, active: here ? A.active : map[B.active] || A.active };
      if (A.write || canon(st) !== canon({ list: A.list, active: A.active })) assign(out, my.profileStore(st));
    }
    // The tracker: year by year and profile by profile, the newer entry stays.
    if (inc["tb-tracker"] != null) {
      var ta = json(cur["tb-tracker"], {}), tb = json(inc["tb-tracker"], {}), res = json(JSON.stringify(isObj(ta) ? ta : {}), {});
      keys(tb).forEach(function (y) {
        if (!isObj(tb[y])) return;
        if (!isObj(res[y])) res[y] = {};
        keys(tb[y]).forEach(function (pid) {
          var to = map[pid] || pid, e = tb[y][pid], have = res[y][to];
          if (isObj(e) && (!isObj(have) || (+e.at || 0) > (+have.at || 0))) res[y][to] = e;
        });
      });
      if (canon(res) !== canon(isObj(ta) ? ta : {})) out["tb-tracker"] = JSON.stringify(res);
    }
    return out;
  };

  my.diff = function (a, b) {
    var d = { added: [], changed: [], removed: [] };
    keys(b).forEach(function (k) { if (a[k] == null) d.added.push(k); else if (a[k] !== b[k]) d.changed.push(k); });
    keys(a).forEach(function (k) { if (b[k] == null && my.isOurs(k)) d.removed.push(k); });
    d.added.sort(); d.changed.sort(); d.removed.sort();
    return d;
  };

  // The preview of an import: one plain line per kind of thing that changes.
  my.describe = function (a, b, tools) {
    var d = my.diff(a, b), out = [];
    if (!d.added.length && !d.changed.length && !d.removed.length) return ["Nothing would change: this browser already has everything in the file."];
    var verbs = function (label, add, upd, rem) {
      var bits = [];
      if (add.length) bits.push("adds " + add);
      if (upd.length) bits.push("updates " + upd);
      if (rem.length) bits.push("removes " + rem);
      if (bits.length) out.push(label + ": " + bits.join("; ") + ".");
    };
    var counted = function (xs) { return xs.length ? xs.length + " (" + and(xs) + ")" : ""; };
    // Profiles
    var pa = my.migrate(a), pb = my.migrate(b), A = {}, B = {};
    var hasA = a["tb-profiles"] != null || my.hasProfileData(pa), hasB = b["tb-profiles"] != null || my.hasProfileData(pb);
    if (hasA) pa.list.forEach(function (x) { A[x.id] = x; });
    if (hasB) pb.list.forEach(function (x) { B[x.id] = x; });
    var pAdd = [], pUpd = [], pRem = [];
    keys(B).forEach(function (id) { if (!A[id]) pAdd.push(B[id].name); else if (canon(A[id]) !== canon(B[id])) pUpd.push(B[id].name); });
    keys(A).forEach(function (id) { if (!B[id]) pRem.push(A[id].name); });
    verbs("Profiles", and(pAdd), and(pUpd), and(pRem));
    // Saved calculations
    var sa = {}, sb = {}, cAdd = [], cUpd = [], cRem = [];
    my.saved(a, tools).forEach(function (s) { sa[s.key] = s; });
    my.saved(b, tools).forEach(function (s) { sb[s.key] = s; });
    keys(sb).forEach(function (k) { if (!sa[k]) cAdd.push(sb[k].name); else if (a[k] !== b[k]) cUpd.push(sb[k].name); });
    keys(sa).forEach(function (k) { if (!sb[k]) cRem.push(sa[k].name); });
    verbs("Saved calculations", counted(cAdd), counted(cUpd), counted(cRem));
    // Lists
    [["tb-fav", "Favourite calculators"], ["tb-list", "Saved tax breaks"]].forEach(function (x) {
      var la = strArr(a[x[0]]), lb = strArr(b[x[0]]);
      var add = lb.filter(function (s) { return la.indexOf(s) < 0; }).length, rem = la.filter(function (s) { return lb.indexOf(s) < 0; }).length;
      verbs(x[1], add ? String(add) : "", "", rem ? String(rem) : "");
    });
    // Tracker
    var ta = json(a["tb-tracker"], {}), tb = json(b["tb-tracker"], {}), yAdd = [], yUpd = [], yRem = [];
    if (!isObj(ta)) ta = {};
    if (!isObj(tb)) tb = {};
    keys(tb).forEach(function (y) { if (!ta[y]) yAdd.push(y); else if (canon(ta[y]) !== canon(tb[y])) yUpd.push(y); });
    keys(ta).forEach(function (y) { if (!tb[y]) yRem.push(y); });
    verbs("Savings tracker", and(yAdd.sort()), and(yUpd.sort()), and(yRem.sort()));
    // Break statuses (the tax audit)
    if (a[my.AUDIT_KEY] != null || b[my.AUDIT_KEY] != null) {
      var sa = TB.audit ? TB.audit.parse(a[my.AUDIT_KEY]).s : {}, sb = TB.audit ? TB.audit.parse(b[my.AUDIT_KEY]).s : {}, sAdd = 0, sUpd = 0, sRem = 0;
      keys(sb).forEach(function (k) { if (!sa[k]) sAdd++; else if (sa[k].s !== sb[k].s) sUpd++; });
      keys(sa).forEach(function (k) { if (!sb[k]) sRem++; });
      verbs("Break statuses in your tax audit", sAdd ? String(sAdd) : "", sUpd ? String(sUpd) : "", sRem ? String(sRem) : "");
    }
    // Everything else
    var known = function (k) { return /^tb-(profile|profiles|profile-active|tracker|t-.+|fav|list|scenarios|audit)$/.test(k) || my.PINNED[k]; };
    var oAdd = d.added.filter(function (k) { return !known(k); }).length, oUpd = d.changed.filter(function (k) { return !known(k); }).length,
      oRem = d.removed.filter(function (k) { return !known(k); }).length;
    verbs("Other settings, like your filters on the list of breaks", oAdd ? String(oAdd) : "", oUpd ? String(oUpd) : "", oRem ? String(oRem) : "");
    if (!out.length) out.push("Small changes to how the saved items are listed.");
    return out;
  };
  // What to write and remove to turn store a into b.
  my.changes = function (a, b) {
    var d = my.diff(a, b), put = {};
    d.added.concat(d.changed).forEach(function (k) { put[k] = b[k]; });
    return { put: put, drop: d.removed };
  };

  // ---------------------------------------------------------------- the tax audit
  // Each break is marked Applied, Not applicable or Interested (TB.audit, mylist.js, key tb-audit). The audit adds up
  // the open breaks that fit the profile and haven't been dealt with: what's left on the table, the 31 March ones first.
  // A break here is {slug, name, line, up (most it saves a year, at 31.2%), rate (the rate up was worked at, or null for
  // a fixed rebate), dl ("mar31"...), dlText, regime ("both"|"old"|"new"), who: [keys], ended}.
  my.AUDIT_KEY = "tb-audit";
  my.audit = {};
  var AU = my.audit;
  AU.NAMES = { a: "Applied", n: "Not applicable", i: "Interested", u: "Not yet decided" };
  AU.read = function (store) { return TB.audit.parse(store[my.AUDIT_KEY]); };
  function auChange(store, m) {
    var t = TB.audit.text(m);
    return t ? { put: { "tb-audit": t }, drop: [] } : { put: {}, drop: store[my.AUDIT_KEY] != null ? [my.AUDIT_KEY] : [] };
  }
  // The change to the store for marking slug (st "" clears it; the status it already has clears it too): {put, drop}.
  AU.mark = function (store, slug, st, now) { return auChange(store, TB.audit.mark(AU.read(store), slug, st, now)); };
  AU.setWho = function (store, who) {
    var m = AU.read(store);
    m.who = who && who.length ? who : null;
    return auChange(store, m);
  };
  // Who the profile's figures say you are: salaried with a salary, paying rent with rent or HRA, a home-loan borrower
  // with interest or principal, a senior citizen at 60 or more. The profile has no "who" field of its own.
  AU.infer = function (p) {
    var n = function (k) { return TB.tax && p ? TB.tax.parse(p[k]) || 0 : 0; }, w = [];
    if (n("salary") > 0) w.push("salaried");
    if (n("rent") > 0 || n("hra") > 0) w.push("tenant");
    if (n("home") > 0 || n("prin") > 0) w.push("home");
    if (n("age") >= 60) w.push("senior");
    if (p && p.res === "nr") w.push("nri");
    return w;
  };
  // Does a break fit? who: the keys that count as you (empty: all). regime: the profile's, if set.
  AU.fits = function (b, who, regime) {
    if (b.ended) return false;
    if (regime === "new" && b.regime === "old") return false;
    if (regime === "old" && b.regime === "new") return false;
    if (!who || !who.length || !b.who || !b.who.length) return true;
    return b.who.some(function (w) { return who.indexOf(w) >= 0; });
  };
  // What a break saves you a year. marg: {new: rate, old: rate} (a fraction, cess included), or null for no salary.
  // A break worked at 31.2% (the 30% slab and cess) scales to your slab: the amount it applies to (up / 0.312) times
  // your rate. A rebate, or a break with its own rate (like 12.5% on gains), keeps its figure.
  // Conditions a break's own text sets that the profile can answer: an 80C-style deduction does nothing in the new regime
  // (even when the break also has a tax-free side), the 87A rebate stops above its income limit, and the disability
  // breaks are for people who say so (the "disability" key in who). ti: the profile's taxable income by regime, or null.
  AU.blocked = function (b, who, regime, ti) {
    var s = String(b.sec || "").split(",")[0].replace(/\s+/g, "");
    if (regime === "new" && b.regime === "both" && /^(80C|80CCC|80CCD\(1\)|80CCD\(1B\)|80D)$/.test(s)) return true;
    if (b.who && b.who.indexOf("disability") >= 0 && who && who.length && who.indexOf("disability") < 0) return true;
    if (/^87A/.test(s) || /^rebate-87a/.test(b.slug || "")) {
      var r = regime || "new", t = ti && ti[r];
      if (t != null) {
        var lim = r === "old" ? TB.tax.L.rebateOld : TB.tax.rebateFor().upto;
        if (t > lim) return true;
      }
    }
    return false;
  };
  AU.saving = function (b, marg, regime, prof) {
    var up = +b.up || 0;
    // Employer NPS: the figure is worked on the 7.5 lakh ceiling, but it is also capped at 14% (10% in the old regime)
    // of basic pay. Use the profile's basic, or half the salary if only that is known.
    if (up && prof && b.slug === "employer-nps-contribution") {
      var pn = function (k) { return TB.tax && TB.tax.parse ? TB.tax.parse(prof[k]) || 0 : 0; };
      var bs = pn("basic") || Math.round(pn("salary") * 0.5);
      if (bs) up = Math.min(up, Math.round(Math.min(L.retireCap, bs * (regime === "old" ? L.enpsOld : L.enpsNew)) * TOP));
    }
    if (!up || !marg || b.rate == null || Math.abs(b.rate - TOP) > 1e-9) return up;
    var r = b.regime === "old" || b.regime === "new" ? b.regime : regime === "old" ? "old" : "new";
    var m = marg[r];
    return m == null ? up : Math.round(up / TOP * m);
  };
  // Breaks that share one limit (80C and its look-alikes 1.5 lakh, 80D, 80CCD(1B) 50,000, 24(b) 2 lakh, 112A 1.25 lakh):
  // the total counts the biggest of a group once, not each break's full limit.
  AU.limitGroup = function (b) {
    var s = String(b.sec || "").split(",")[0].replace(/\s+/g, "");
    if (s === "80C" || s === "80CCC" || s === "80CCD(1)") return "80c";
    if (s === "80CCD(1B)") return "80ccd1b";
    if (s === "80D") return "80d";
    if (s === "24(b)") return "24b";
    if (s === "112A") return "112a";
    return "";
  };
  // The audit. o: {breaks, store, profile, marg, who (to override the profile's)}
  // -> {counts: {a, n, i, u}, open, list: [{...break, st, saving, mar31, event}], total, mar31, event, who, regime, skipped}
  // Order: 31 March items first, then the biggest saving first, with breaks that depend on an event (a sale, retiring)
  // last. total is the most the rest can save a year and leaves the event ones out (their caps run to crores); event
  // adds them up on their own.
  AU.run = function (o) {
    var m = AU.read(o.store || {}), p = o.profile || {}, regime = p.regime === "new" || p.regime === "old" ? p.regime : "";
    var ti = null, sal0 = TB.tax && TB.tax.parse ? TB.tax.parse(p.salary) : 0;
    if (sal0) {
      var tb0 = { salary: sal0, age: TB.tax.parse(p.age) || 0, resident: p.res !== "nr" };
      try { ti = { "new": TB.tax.compute(assign({ regime: "new" }, tb0)).ti, old: TB.tax.compute(assign({ regime: "old" }, tb0)).ti }; } catch (e) { ti = null; }
    }
    var who = o.who || m.who || AU.infer(p), counts = { a: 0, n: 0, i: 0, u: 0 }, open = 0, list = [], skipped = 0;
    (o.breaks || []).forEach(function (b) {
      if (b.ended) return;
      open++;
      var e = m.s[b.slug], st = e ? e.s : "";
      counts[st || "u"]++;
      if (st === "a" || st === "n") return;
      if (!AU.fits(b, who, regime) || AU.blocked(b, who, regime, ti)) { skipped++; return; }
      var r = {};
      Object.keys(b).forEach(function (k) { r[k] = b[k]; });
      r.st = st || "u";
      r.saving = AU.saving(b, o.marg, regime, p);
      r.mar31 = b.dl === "mar31";
      r.event = b.dl === "event";   // only if a sale, retirement or other event happens: left out of the total
      list.push(r);
    });
    list.sort(function (x, y) {
      return (y.mar31 ? 1 : 0) - (x.mar31 ? 1 : 0) || (x.event ? 1 : 0) - (y.event ? 1 : 0) || y.saving - x.saving ||
        (x.name < y.name ? -1 : x.name > y.name ? 1 : 0);
    });
    var tot = 0, m31 = 0, ev = 0;
    var gt = {}, gm = {};
    list.forEach(function (r) {
      var g = r.event ? "" : AU.limitGroup(r);
      if (!g) { if (r.event) ev += r.saving; else tot += r.saving; if (r.mar31) m31 += r.saving; return; }
      gt[g] = Math.max(gt[g] || 0, r.saving);
      if (r.mar31) gm[g] = Math.max(gm[g] || 0, r.saving);
    });
    Object.keys(gt).forEach(function (g) { tot += gt[g]; });
    Object.keys(gm).forEach(function (g) { m31 += gm[g]; });
    // Nothing can save you more than the tax you pay: cap the totals at the tax on the profile's salary.
    var cap = null, capped = false;
    if (TB.tax && TB.tax.compute && TB.tax.parse && TB.tax.parse(p.salary)) {
      var base = { salary: TB.tax.parse(p.salary), age: TB.tax.parse(p.age) || 0, resident: p.res !== "nr" };
      var tN = TB.tax.compute(assign({ regime: "new" }, base)).total, tO = TB.tax.compute(assign({ regime: "old" }, base)).total;
      cap = regime === "new" ? tN : regime === "old" ? tO : Math.max(tN, tO);
      if (tot > cap) { tot = cap; capped = true; }
      if (m31 > cap) m31 = cap;
    }
    return { counts: counts, open: open, list: list, total: tot, mar31: m31, event: ev, who: who, regime: regime, skipped: skipped, taxCap: cap, capped: capped, tax: cap };
  };
  function inrText(n) { return TB.inr(n, true); }
  // The plan as spreadsheet rows.
  AU.rows = function (a, o) {
    o = o || {};
    var R = [["TaxBachat: my tax plan for " + (o.year || "2026-27"), o.date || ""],
      ["Information, not advice. Savings are estimates at your slab; check them with a chartered accountant."], [],
      ["Applied", a.counts.a, "Not applicable", a.counts.n, "Interested", a.counts.i, "Not yet decided", a.counts.u], [],
      ["Break", "Your status", "Do it by", "Estimated saving a year (₹)", "What it is", "Link"]];
    a.list.forEach(function (r) {
      R.push([r.name, AU.NAMES[r.st], r.event ? "If it happens: " + (r.dlText || "an event") : r.dlText || "Any time", r.saving || "Depends", r.line || "", TB.site + "/" + r.slug + "/"]);
    });
    if (!a.list.length) R.push(["Nothing left on the table"]);
    R.push(["Total still on the table (up to)", "", "", a.total], ["Of which by 31 March", "", "", a.mar31],
      ["Breaks that depend on a sale, retirement or other event (not in the total)", "", "", a.event]);
    return R;
  };
  // The plan as plain text to paste into a message to your CA.
  AU.text = function (a, o) {
    o = o || {};
    var L = ["My tax plan for " + (o.year || "2026-27") + ", from TaxBachat (information, not advice).", "",
      "Profile: " + (o.name || "Me") + (a.regime ? ", " + a.regime + " regime" : "") + ".",
      "Applied: " + a.counts.a + ". Not applicable: " + a.counts.n + ". Interested: " + a.counts.i + ". Not yet decided: " + a.counts.u + ".",
      "Still on the table: up to " + inrText(a.total) + " a year" + (a.capped ? " (up to your whole tax of " + inrText(a.tax) + ")" : "") + (a.mar31 ? ", of which " + inrText(a.mar31) + " by 31 March" : "") + "." +
        (a.event ? " Breaks that depend on a sale, retirement or other event come on top and are not counted." : ""), ""];
    a.list.forEach(function (r, n) {
      L.push((n + 1) + ". " + r.name + (r.dlText ? " (by " + r.dlText.replace(/^at /, "") + ")" : "") + ": " +
        (r.saving ? "up to " + inrText(r.saving) : "saving depends on you") + ". " + (r.st === "i" ? "I am interested." : "Not decided yet.") +
        " " + TB.site + "/" + r.slug + "/");
    });
    if (!a.list.length) L.push("Nothing left on the table.");
    L.push("", "Please tell me which of these fit me, what each is really worth on my numbers, and what to do before 31 March.");
    return L.join("\n");
  };

  // ---------------------------------------------------------------- the report

  // Spreadsheet rows: the tracker and the saved calculations. o: {now, year, name, track, saved, off}
  my.csvRows = function (o) {
    var R = [["TaxBachat: my report", my.dateWords(o.now, o.off)], [],
      ["Savings tracker", "Tax year " + o.year, "Profile: " + o.name],
      ["Limit", "Limit (₹)", "Planned (₹)", "Done so far (₹)", "Left to do (₹)"]];
    o.track.rows.forEach(function (r) {
      R.push([r.name, r.limit || "No limit", r.plan == null ? "" : r.plan, r.done, r.tracked ? r.left : ""]);
    });
    R.push(["Total", "", o.track.tot.target, o.track.tot.done, o.track.tot.left]);
    R.push([], ["Saved calculations"], ["Calculator", "Result", "Saved", "Link that opens it with your numbers"]);
    o.saved.forEach(function (s) {
      R.push([s.name, s.summary || "No result yet", s.at ? my.stamp(s.at, o.off) : "", s.gone ? "No longer on TaxBachat" : my.link(s.slug, s.v)]);
    });
    if (!o.saved.length) R.push(["Nothing saved yet"]);
    return R;
  };
  // CSV text for Excel: a byte-order mark so ₹ shows, quotes where needed, and text that starts like a formula
  // (=, +, -, @) made plain text.
  my.csvText = function (rows) {
    var q = function (c) {
      if (c == null) return "";
      if (typeof c === "number") return String(c);
      c = String(c);
      if (/^[=+\-@\t\r]/.test(c)) c = "'" + c;
      return /[",\n\r]/.test(c) ? '"' + c.replace(/"/g, '""') + '"' : c;
    };
    return "﻿" + rows.map(function (r) { return r.map(q).join(","); }).join("\r\n") + "\r\n";
  };
})();
