/* TaxBachat tools: the shared wiring for every calculator page built from _src/tools/.

   A tool's own script calls TB.tool({ calc: function (v) { ... return r; } }).

   v is what the form holds: numbers for amount fields (blank is 0, and v._given[id] says if it was typed),
   strings for text, date, select and segmented fields, true or false for checkboxes.

   r, the result (every key optional):
     empty    true while there is nothing to show yet; emptySub explains what to enter
     verdict  the headline, HTML; put the key figure in <em>
     sub      a line under it, HTML
     cmp      two or three boxes side by side: [{label, value, rows: [[k, v]], win, bar (0 to 1)}]
     rows     [[label, value]], a list of figures; numbers are shown as rupees
     table    {head: [...], rows: [[...]], foot: [...], cls} ; numbers are shown as rupees, pass strings for
              anything else ("7.1%", "2031"); a row can be {cls: "hi", cells: [...]} to stand out
     html     any other block, HTML (T.bars() makes a bar chart)
     hint     a note with an orange rule, HTML
     work     [[step, how, amount]] for "How we worked it out"; amount may be "" or a number
     notes    [HTML] small print
     next     HTML: next steps (links to what to do or read next), shown after the working and the small print
     n        {key: number} the figures tests check
     text     plain text for "Copy result" (made from the verdict and rows if absent)
     share    the WhatsApp message (made from the verdict if absent); the link is added
     csv      [[...]] rows for "Download CSV" and "Download Excel"
   Escape anything the user typed with TB.esc before putting it in HTML.

   Rows the user can add (UI.rep in Python): fields are named like amt_1, amt_2; T.list(v, "key") gives
   [{amt: ..., _i: 1}, ...] in the order shown. Saved values and shared links bring their rows back.

   Optional hooks: render(r, v, ctx) after the standard output is drawn; init(ctx) once at start;
   prepare(saved) before saved or shared values are filled in (to add rows they need). ctx.update() redraws. */
(function () {
  var TB = window.TB, D = document;
  var $ = function (id) { return D.getElementById(id); };
  var T = (TB.T = {});
  TB.calc = TB.calc || {};

  T.money = function (n) { return TB.inr(n, true); };
  T.short = function (n) { return TB.inr(n); };
  T.pct = function (x, d) {
    var p = x * 100, k = d == null ? (Math.abs(p - Math.round(p)) < 0.05 ? 0 : 1) : d;
    return p.toFixed(k).replace(/\.0+$/, "") + "%";
  };
  var NF2 = null;
  function nf2(x) {
    if (NF2 === null) { try { NF2 = new Intl.NumberFormat("en-IN", { maximumFractionDigits: 2 }); } catch (e) { NF2 = false; } }
    return NF2 ? NF2.format(x) : x.toLocaleString("en-IN", { maximumFractionDigits: 2 });
  }
  T.lakh = function (n) {
    var a = Math.abs(n), s = n <= -0.5 ? "−" : "";
    if (!isFinite(a) || a >= 1e21) return "too large to show";
    if (a >= 1e7) return s + "₹" + nf2(Math.round(a / 1e7 * 100) / 100) + " crore";
    if (a >= 1e5) return s + "₹" + nf2(Math.round(a / 1e5 * 100) / 100) + " lakh";
    return s + T.money(a);
  };
  // A negative under half a rupee rounds to ₹0, so it gets no minus ("−₹0").
  T.val = function (x) { return typeof x === "number" ? (x <= -0.5 ? "−" + T.money(-x) : T.money(x)) : x == null ? "" : String(x); };
  T.dl = function (rows) {
    return rows.filter(Boolean).map(function (r) { return "<dt>" + r[0] + "</dt><dd>" + T.val(r[1]) + "</dd>"; }).join("");
  };
  T.table = function (t) {
    var cell = function (tag) { return function (c) { var x = T.val(c); return "<" + tag + ">" + (tag === "th" && x === "" ? '<span class="vh">Item</span>' : x) + "</" + tag + ">"; }; };
    var h = t.head ? "<thead><tr>" + t.head.map(cell("th")).join("") + "</tr></thead>" : "";
    var b = "<tbody>" + t.rows.map(function (r) {
      var c = Array.isArray(r) ? r : r.cells;
      return "<tr" + (r.cls ? ' class="' + r.cls + '"' : "") + ">" + c.map(cell("td")).join("") + "</tr>";
    }).join("") + "</tbody>";
    var f = t.foot ? "<tfoot><tr>" + t.foot.map(cell("td")).join("") + "</tr></tfoot>" : "";
    return '<div class="tscroll"><table class="tt' + (t.cls ? " " + t.cls : "") + '">' + h + b + f + "</table></div>";
  };
  // A bar chart: rows of [label, value, share from 0 to 1, optional class "win" | "acc" | "mu"].
  T.bars = function (rows) {
    return '<div class="bars">' + rows.map(function (r) {
      var w = Math.max(0, Math.min(1, +r[2] || 0)) * 100;
      return '<div class="' + (r[3] || "") + '"><span>' + r[0] + '</span><i><s style="width:' + w.toFixed(1) + '%"></s></i><b>' +
        T.val(r[1]) + "</b></div>";
    }).join("") + "</div>";
  };
  T.strip = function (h) { var d = D.createElement("div"); d.innerHTML = h || ""; return d.textContent.replace(/\s+/g, " ").trim(); };
  T.csv = function (rows, name) {
    var q = function (c) {
      c = c == null ? "" : String(c);
      if (/^[=+\-@\t\r|]/.test(c) && !/^-?[\d,]*\.?\d+%?$/.test(c)) c = "'" + c;   // stop spreadsheets running typed text as a formula
      return /[",\n]/.test(c) ? '"' + c.replace(/"/g, '""') + '"' : c; };
    var text = "﻿" + rows.map(function (r) { return r.map(q).join(","); }).join("\r\n");
    var a = D.createElement("a");
    a.href = URL.createObjectURL(new Blob([text], { type: "text/csv" }));
    a.download = name || "taxbachat.csv";
    D.body.appendChild(a); a.click(); a.remove();
  };
  // ---- Excel export: TB.xlsx(sheets, filename) downloads a real .xlsx; TB.xlsx.build(sheets) returns its bytes.
  // sheets: [{name, rows}], rows: arrays of cells (string or number). Money strings such as "₹1,23,456" become
  // numbers. The first row is bold. A minimal OOXML package, zipped with STORE (no compression), no libraries.
  var X = (TB.xlsx = function (sheets, filename) {
    var bytes = X.build(sheets), a = D.createElement("a");
    a.href = URL.createObjectURL(new Blob([bytes], { type: X.mime }));
    a.download = filename || "taxbachat.xlsx";
    D.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 5000);
  });
  X.mime = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet";
  var enc = function (s) {
    if (window.TextEncoder) return new TextEncoder().encode(s);
    var u = unescape(encodeURIComponent(s)), b = new Uint8Array(u.length);
    for (var i = 0; i < u.length; i++) b[i] = u.charCodeAt(i);
    return b;
  };
  var crcT;
  X.crc32 = function (b) {
    if (!crcT) { crcT = []; for (var n = 0; n < 256; n++) { var c = n; for (var k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; crcT[n] = c >>> 0; } }
    var r = 0xFFFFFFFF;
    for (var i = 0; i < b.length; i++) r = crcT[(r ^ b[i]) & 255] ^ (r >>> 8);
    return (r ^ 0xFFFFFFFF) >>> 0;
  };
  X.esc = function (s) {
    return String(s).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F￾￿]/g, "").replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  };
  // Sheet names: at most 31 characters, none of [ ] : * ? / \, not empty, not starting or ending with ', and unique.
  X.sheetName = function (name, taken) {
    var s = String(name == null ? "" : name).replace(/[\[\]:*?\/\\]/g, " ").replace(/\s+/g, " ").trim().replace(/^'+|'+$/g, "").trim().slice(0, 31).trim();
    if (!s || s.toLowerCase() === "history") s = "Sheet";
    var base = s, k = 1;
    while (taken && taken.indexOf(s.toLowerCase()) >= 0) { k++; s = base.slice(0, 31 - String(k).length - 1) + " " + k; }
    if (taken) taken.push(s.toLowerCase());
    return s;
  };
  // "₹1,23,456" -> 123456, "-₹500" -> -500, "Rs 1,000.50" -> 1000.5; anything else stays text.
  X.num = function (c) {
    if (typeof c === "number") return isFinite(c) ? c : null;
    var m = /^\s*([-−–]?)\s*(?:₹|Rs\.?|INR)?\s*([-−–]?)\s*(\d{1,3}(?:,\d{2})*(?:,\d{3})|\d+)(\.\d+)?\s*$/.exec(String(c));
    if (!m || (m[1] && m[2])) return null;
    var d = m[3].replace(/,/g, "");
    if (d.length > 15 || (d.length > 1 && d.charAt(0) === "0")) return null;
    return (m[1] || m[2] ? -1 : 1) * Number(d + (m[4] || ""));
  };
  var col = function (i) { var s = ""; for (i++; i > 0; i = Math.floor((i - 1) / 26)) s = String.fromCharCode(65 + ((i - 1) % 26)) + s; return s; };
  var sheetXml = function (rows) {
    var w = [], out = [];
    rows.forEach(function (row, ri) {
      if (!row || !row.length) return;
      var cs = [];
      row.forEach(function (c, ci) {
        if (c == null || c === "") return;
        var ref = col(ci) + (ri + 1), n = X.num(c), st = ri === 0 ? ' s="1"' : "", len;
        if (n != null) { cs.push('<c r="' + ref + '"' + st + "><v>" + n + "</v></c>"); len = String(n).length + 2; }
        else { c = String(c); cs.push('<c r="' + ref + '"' + st + ' t="inlineStr"><is><t xml:space="preserve">' + X.esc(c) + "</t></is></c>"); len = Math.max.apply(null, c.split(/\r?\n/).map(function (l) { return l.length; })); }
        if (!(w[ci] >= len)) w[ci] = len;
      });
      if (cs.length) out.push('<row r="' + (ri + 1) + '">' + cs.join("") + "</row>");
    });
    var cols = "";
    w.forEach(function (n, i) { if (n != null) cols += '<col min="' + (i + 1) + '" max="' + (i + 1) + '" width="' + Math.max(8, Math.min(60, n + 2)) + '" customWidth="1"/>'; });
    return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">' +
      (cols ? "<cols>" + cols + "</cols>" : "") + "<sheetData>" + out.join("") + "</sheetData></worksheet>";
  };
  X.build = function (sheets) {
    if (!sheets || !sheets.length) sheets = [{ name: "Sheet1", rows: [] }];
    var H = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n', NS = "http://schemas.openxmlformats.org/", taken = [];
    var names = sheets.map(function (s) { return X.sheetName(s.name, taken); });
    var parts = [
      ["[Content_Types].xml", H + '<Types xmlns="' + NS + 'package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>' +
        sheets.map(function (s, i) { return '<Override PartName="/xl/worksheets/sheet' + (i + 1) + '.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'; }).join("") + "</Types>"],
      ["_rels/.rels", H + '<Relationships xmlns="' + NS + 'package/2006/relationships"><Relationship Id="rId1" Type="' + NS + 'officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>'],
      ["xl/workbook.xml", H + '<workbook xmlns="' + NS + 'spreadsheetml/2006/main" xmlns:r="' + NS + 'officeDocument/2006/relationships"><sheets>' +
        names.map(function (n, i) { return '<sheet name="' + X.esc(n) + '" sheetId="' + (i + 1) + '" r:id="rId' + (i + 1) + '"/>'; }).join("") + "</sheets></workbook>"],
      ["xl/_rels/workbook.xml.rels", H + '<Relationships xmlns="' + NS + 'package/2006/relationships">' +
        sheets.map(function (s, i) { return '<Relationship Id="rId' + (i + 1) + '" Type="' + NS + 'officeDocument/2006/relationships/worksheet" Target="worksheets/sheet' + (i + 1) + '.xml"/>'; }).join("") +
        '<Relationship Id="rId' + (sheets.length + 1) + '" Type="' + NS + 'officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>'],
      ["xl/styles.xml", H + '<styleSheet xmlns="' + NS + 'spreadsheetml/2006/main"><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>']
    ];
    sheets.forEach(function (s, i) { parts.push(["xl/worksheets/sheet" + (i + 1) + ".xml", sheetXml(s.rows || [])]); });
    var loc = [], cen = [], off = 0, u16 = function (n) { return [n & 255, (n >>> 8) & 255]; }, u32 = function (n) { return [n & 255, (n >>> 8) & 255, (n >>> 16) & 255, (n >>> 24) & 255]; };
    parts.forEach(function (p) {
      var nm = enc(p[0]), data = enc(p[1]), crc = X.crc32(data), sz = data.length;
      var common = [].concat(u16(20), u16(0x0800), u16(0), u16(0), u16(0x21), u32(crc), u32(sz), u32(sz), u16(nm.length), u16(0));
      var lh = new Uint8Array([].concat([0x50, 0x4B, 3, 4], common));
      loc.push(lh, nm, data);
      cen.push(new Uint8Array([].concat([0x50, 0x4B, 1, 2], u16(20), common, u16(0), u16(0), u16(0), u32(0), u32(off))), nm);
      off += lh.length + nm.length + sz;
    });
    var csz = 0; cen.forEach(function (c) { csz += c.length; });
    var end = new Uint8Array([].concat([0x50, 0x4B, 5, 6], u16(0), u16(0), u16(parts.length), u16(parts.length), u32(csz), u32(off), u16(0)));
    var all = loc.concat(cen, [end]), len = 0; all.forEach(function (c) { len += c.length; });
    var res = new Uint8Array(len), p = 0; all.forEach(function (c) { res.set(c, p); p += c.length; });
    return res;
  };
  // A report's rows (the same ones the CSV holds) as a one-sheet workbook: TB.T.xlsx(rows, "name.xlsx", "Sheet title").
  T.xlsx = function (rows, name, title) { X([{ name: title || "TaxBachat", rows: rows }], name || "taxbachat.xlsx"); };
  // Puts a "Download Excel" button next to a "Download CSV" button, and returns it.
  T.excelBtn = function (csvBtn, fn) {
    if (!csvBtn) return null;
    var old = csvBtn.parentNode.querySelector(".xlsxbtn");
    if (old) return old;
    var b = D.createElement("button");
    b.type = "button"; b.className = csvBtn.className + " xlsxbtn"; b.textContent = "Download Excel (.xlsx)"; b.hidden = csvBtn.hidden;
    b.addEventListener("click", function (e) { e.preventDefault(); fn(); });
    csvBtn.parentNode.insertBefore(b, csvBtn.nextSibling);
    return b;
  };
  // Writes one named scenario to tb-scenarios (the format my-core.js reads: {v: 1, list: [...]}).
  T.saveScenario = function (slug, name, data) {
    name = String(name || "").replace(/\s+/g, " ").trim().slice(0, 40);
    if (!name) return { error: "Give the scenario a name." };
    var o = null;
    try { o = JSON.parse(localStorage.getItem("tb-scenarios") || "null"); } catch (e) {}
    var list = Array.isArray(o) ? o : o && Array.isArray(o.list) ? o.list : [];
    if (list.length >= 30) return { error: "You can keep up to 30 scenarios. Delete one on the My TaxBachat page first." };
    var clash = list.filter(function (x) { return x && x.slug === slug && String(x.name).toLowerCase() === name.toLowerCase(); })[0];
    if (clash) return { error: "You already have a scenario called " + clash.name + " for this calculator." };
    var id = "s" + Date.now().toString(36) + Math.floor(Math.random() * 1296).toString(36);
    list.unshift({ id: id, slug: slug, name: name, at: Date.now(), v: data.v, summary: data.summary, facts: data.facts, inputs: data.inputs });
    try { localStorage.setItem("tb-scenarios", JSON.stringify({ v: 1, list: list })); }
    catch (e) { return { error: "This browser wouldn’t save that: its storage may be full or switched off." }; }
    return { ok: true, id: id, name: name };
  };

  T.data = function () { var el = $("tb-data"); return el ? JSON.parse(el.textContent) : null; };

  // Profile: facts many tools share (salary, age, rent...), kept in this browser. Fields marked data-p use it.
  var PK = "tb-profile";
  TB.profile = {
    get: function () { try { var o = JSON.parse(localStorage.getItem(PK) || "{}"); return o && typeof o === "object" && !Array.isArray(o) ? o : {}; } catch (e) { return {}; } },
    set: function (o) {
      var p = TB.profile.get();
      Object.keys(o).forEach(function (k) { if (o[k] === "" || o[k] == null) delete p[k]; else p[k] = o[k]; });
      try { localStorage.setItem(PK, JSON.stringify(p)); } catch (e) { if (TB.fullNotice) TB.fullNotice(e); }
      return p;
    }
  };
  T.favs = function () {
    try { var a = JSON.parse(localStorage.getItem("tb-fav") || "[]"); return Array.isArray(a) ? a.filter(function (s) { return typeof s === "string"; }) : []; } catch (e) { return []; }
  };
  T.setFavs = function (a) { try { localStorage.setItem("tb-fav", JSON.stringify(a)); return true; } catch (e) { if (TB.fullNotice) TB.fullNotice(e); return false; } };

  // Repeatable rows: <fieldset data-rep="key"> with a <template> whose ids end in _{i}.
  function repIds(fs) {
    var t = fs.querySelector("template").innerHTML, out = [];
    t.replace(/(?:id|data-seg)="([A-Za-z0-9-]+)_\{i\}"/g, function (m, a) { out.push(a); return m; });
    return out;
  }
  function addRow(fs, i) {
    var box = fs.querySelector(".reprows"), max = +fs.getAttribute("data-max") || 30;
    if (i == null) {
      i = 0;
      box.querySelectorAll(".reprow").forEach(function (r) { i = Math.max(i, +r.getAttribute("data-i")); });
      i += 1;
    }
    if (box.querySelectorAll(".reprow").length >= max || box.querySelector('.reprow[data-i="' + i + '"]')) return null;
    var d = D.createElement("div");
    d.className = "reprow";
    d.setAttribute("data-i", i);
    d.innerHTML = '<p class="repn"><b>' + (fs.getAttribute("data-label") || "Row") + " " + i + "</b>" +
      '<button type="button" class="lnk repdel">Remove</button></p>' +
      fs.querySelector("template").innerHTML.replace(/\{i\}/g, i);
    box.appendChild(d);
    paintRows(fs);
    return d;
  }
  function paintRows(fs) {
    var rows = fs.querySelectorAll(".reprow"), min = +fs.getAttribute("data-min") || 1;
    rows.forEach(function (r, k) {
      r.querySelector(".repn b").textContent = (fs.getAttribute("data-label") || "Row") + " " + (k + 1);
      r.querySelector(".repdel").hidden = rows.length <= min;
    });
    var add = fs.querySelector(".repadd");
    if (add) add.hidden = rows.length >= (+fs.getAttribute("data-max") || 30);
  }
  function repSetup(form, start) {
    form.querySelectorAll("[data-rep]").forEach(function (fs) {
      fs.querySelector(".reprows").innerHTML = "";
      var ids = repIds(fs), want = {}, min = +fs.getAttribute("data-min") || 1;
      Object.keys(start || {}).forEach(function (k) {
        ids.forEach(function (a) { if (k.indexOf(a + "_") === 0 && /^\d+$/.test(k.slice(a.length + 1))) want[+k.slice(a.length + 1)] = 1; });
      });
      var idx = Object.keys(want).map(Number).sort(function (a, b) { return a - b; });
      for (var i = 1; idx.length < min; i++) if (!want[i]) { want[i] = 1; idx = Object.keys(want).map(Number).sort(function (a, b) { return a - b; }); }
      idx.forEach(function (i) { addRow(fs, i); });
    });
  }
  // For tests: make the rows that a set of values needs (clears what the rows held).
  T.setRows = function (values) { var f = $("tf"); if (f) repSetup(f, values || {}); };
  T.list = function (v, key) {
    var fs = D.querySelector('[data-rep="' + key + '"]');
    if (!fs) return [];
    var ids = repIds(fs), out = [];
    fs.querySelectorAll(".reprow").forEach(function (r) {
      var i = r.getAttribute("data-i"), o = { _i: +i };
      ids.forEach(function (a) { o[a] = v[a + "_" + i]; });
      out.push(o);
    });
    return out;
  };

  function fields(form) {
    var out = [];
    form.querySelectorAll("input[id],select[id],textarea[id]").forEach(function (el) { out.push({ id: el.id, el: el, kind: kindOf(el) }); });
    form.querySelectorAll(".seg[data-seg]").forEach(function (el) { out.push({ id: el.getAttribute("data-seg"), el: el, kind: "seg" }); });
    return out;
  }
  function kindOf(el) {
    if (el.type === "checkbox") return "chk";
    if (el.tagName === "SELECT") return "sel";
    if (el.tagName === "TEXTAREA") return "text";
    if (el.type === "date") return "date";
    return el.getAttribute("data-kind") || "num";
  }
  function segVal(el) {
    var b = el.querySelector('button[aria-pressed="true"]') || el.querySelector("button");
    return b ? b.getAttribute("data-v") : "";
  }
  function setSeg(el, v) {
    var hit = false;
    el.querySelectorAll("button").forEach(function (b) { if (b.getAttribute("data-v") === String(v)) hit = true; });
    if (!hit) return;
    el.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-v") === String(v)); });
  }
  // Raw values as strings, for saving and links.
  function raw(f) {
    if (f.kind === "seg") return segVal(f.el);
    if (f.kind === "chk") return f.el.checked ? "1" : "0";
    return f.el.value;
  }
  function def(f) {
    if (f.kind === "seg") { var b = f.el.querySelector("[data-default]") || f.el.querySelector("button"); return b ? b.getAttribute("data-v") : ""; }
    if (f.kind === "chk") return f.el.defaultChecked ? "1" : "0";
    if (f.kind === "sel") { var o = f.el.querySelector("option[selected]") || f.el.options[0]; return o ? o.value : ""; }
    return f.el.defaultValue || "";
  }
  function put(f, v) {
    if (v == null) return;
    if (f.kind === "seg") setSeg(f.el, v);
    else if (f.kind === "chk") f.el.checked = v === true || v === "1" || v === "true";
    else if (f.kind === "num" && v !== "" && !isNaN(+v) && !f.el.hasAttribute("data-dec")) f.el.value = (+v).toLocaleString("en-IN");
    else f.el.value = v;
  }
  var BADMSG = "Not understood: type a number like 12,00,000 or 12 lakh";
  function hintEl(el) {
    var h = el.parentNode && el.parentNode.querySelector(".fhint");
    if (!h && el.parentNode) { h = D.createElement("small"); h.className = "fhint"; h.hidden = true; el.parentNode.appendChild(h); }
    return h;
  }
  function isRate(el) {
    var l = el.id && el.parentNode && el.parentNode.querySelector("label");
    return !!l && /%|\brate\b/i.test(l.textContent);
  }
  T.read = function (form) {
    var v = { _given: {} };
    fields(form).forEach(function (f) {
      var r = raw(f);
      if (f.kind === "num") {
        var info = {}, dec = f.el.hasAttribute("data-dec"), msg = "", x;
        x = TB.tax.parse(r, { dec: dec, neg: f.el.hasAttribute("data-neg"), info: info });
        if (info.bad) msg = BADMSG + (f.el.hasAttribute("data-neg") ? "" : ". Minus signs are not accepted here") + ".";
        else if (dec && isRate(f.el) && Math.abs(x) > 100) { x = x < 0 ? -100 : 100; msg = "A rate above 100% is not allowed here, so we used 100%."; }
        else if (info.capped) msg = "That is larger than we can work with, so we used 1,000 crore.";
        v[f.id] = x;
        v._given[f.id] = String(r).trim() !== "";
        var h = hintEl(f.el);
        if (h) { h.textContent = msg; h.hidden = !msg; f.el.setAttribute("aria-invalid", msg ? "true" : "false"); if (msg) { h.id = h.id || f.id + "-hint"; var db = (f.el.getAttribute("aria-describedby") || "").split(/\s+/).filter(Boolean); if (db.indexOf(h.id) < 0) f.el.setAttribute("aria-describedby", db.concat(h.id).join(" ")); } }
        if (TB.awPaint) TB.awPaint(f.el);   // round 60: the amount in words under the field (site.js)
      } else if (f.kind === "chk") v[f.id] = f.el.checked;
      else v[f.id] = r;
    });
    return v;
  };

  TB.tool = function (cfg) {
    var form = $("tf");
    if (!form) return;
    var slug = form.getAttribute("data-tool"), key = "tb-t-" + slug;
    var nl = $("tnoload"); if (nl) nl.remove();   // the script started, so the "didn't load" note is not needed
    var emptyText = ($("tv") || {}).innerHTML || "", emptyEn = ($("tv") || {}).textContent || "";
    var ctx = { slug: slug, form: form, last: null, v: null, update: function () { run(); } };
    TB.calc[slug] = cfg.calc;
    // cfg.followYear: the tool's own "year" select follows the header year picker (a shared link keeps its year).
    function followYear() {
      var sel = cfg.followYear && $("year"), y = TB.year && TB.year();
      if (sel && y && [].some.call(sel.options, function (o) { return o.value === y; })) sel.value = y;
    }
    document.addEventListener("tb-year", function () { followYear(); run(); });

    var yearUsed = !!cfg.followYear;   // does this tool's answer depend on the tax year? (set once its calculation reads TB.year)
    function run() {
      var v = T.read(form), r, yc = TB.yc || 0, tyc = TB.tyc || 0;
      try { r = cfg.calc(v) || { empty: true }; } catch (e) { console.error(e); r = { empty: true, emptySub: "Something went wrong with these numbers." }; }
      if ((TB.yc || 0) > yc) yearUsed = true;
      ctx.v = v; ctx.last = r;
      paint(r);
      {
        var h = D.querySelector("#tout h2"), ys = $("year");
        if (h && /^Tax year \d{4}-\d{2}$/.test(h.textContent)) {
          if (cfg.followYear && ys) h.textContent = "Tax year " + ys.value;
          else if (yearUsed && !ys && TB.year) h.textContent = "Tax year " + TB.year();
        }
        // ---- BEGIN budget-day: a heading already in the page's language must not keep this year over next year's answer
        var nxY = cfg.followYear && ys && TB.tax && TB.tax.NEXT && TB.tax.NEXT.year;
        if (h && nxY && (ys.value === nxY || h.textContent.indexOf(nxY) >= 0)) h.textContent = h.textContent.replace(/\d{4}-\d{2}/, ys.value);
        // ---- END budget-day
        // A tax figure worked on the picked year, under a heading that doesn't name it: say which year.
        var tyl = $("tyl"), showYr = h && !r.empty && (TB.tyc || 0) > tyc && TB.year && !/20\d\d-\d\d/.test(h.textContent);
        if (showYr && !tyl) { tyl = D.createElement("p"); tyl.id = "tyl"; tyl.className = "small"; h.parentNode.insertBefore(tyl, h.nextSibling); }
        if (tyl) { tyl.hidden = !showYr; if (showYr) tyl.textContent = "Tax year " + TB.year(); }
      }
      if (cfg.render) cfg.render(r, v, ctx);
      save(r);
    }

    function paint(r) {
      var vEl = $("tv"), sub = $("tsub"), on = !r.empty;
      if (vEl) vEl.innerHTML = on ? r.verdict || "" : emptyText;
      if (sub) sub.innerHTML = on ? r.sub || "" : r.emptySub || "";
      // With no answer the card is one short line (site.css hides the buttons and the small print by data-empty): what to
      // enter, when the tool says it ("sub" hides the general headline), or the headline alone when the two are the same.
      var card = $("tout");
      if (card) {
        if (on) card.removeAttribute("data-empty");
        else card.setAttribute("data-empty", !r.emptySub ? "" : T.strip(r.emptySub) === T.strip(emptyEn) ? "one" :
          /^(Enter|Add|Choose|Pick|Fill|Type|Tick|Select|Open|Search|Paste|Put|Start|Answer|Say|Give)\b/.test(T.strip(r.emptySub)) ? "sub" : "");
      }
      var slot = function (id, show, html) { var el = $(id); if (!el) return; el.hidden = !show; if (show) el.innerHTML = html; };
      slot("tcmp", on && r.cmp, on && r.cmp ? r.cmp.map(function (b) {
        return '<div class="' + (b.win ? "win" : "") + '"><small>' + b.label + "</small><b>" + T.val(b.value) + "</b>" +
          (b.bar != null ? '<div class="bar2"><i style="width:' + Math.max(0, Math.min(1, b.bar)) * 100 + '%"></i></div>' : "") +
          (b.rows ? "<dl>" + T.dl(b.rows) + "</dl>" : "") + "</div>";
      }).join("") : "");
      var c = $("tcmp"); if (c && r.cmp) c.className = "cmp2" + (r.cmp.length === 3 ? " three" : "");
      slot("trows", on && r.rows && r.rows.length, on && r.rows ? T.dl(r.rows) : "");
      slot("ttable", on && r.table, on && r.table ? T.table(r.table) : "");
      slot("tx", on && r.html, on ? r.html || "" : "");
      slot("thint", on && r.hint, on ? r.hint || "" : "");
      var w = $("tworkw");
      if (w) {
        w.hidden = !(on && r.work && r.work.length);
        if (!w.hidden) $("twork").innerHTML = r.work.map(function (s) {
          return "<li><b>" + s[0] + "</b>" + (s[1] ? "<span>" + s[1] + "</span>" : "") + (s[2] !== "" && s[2] != null ? "<em>" + T.val(s[2]) + "</em>" : "") + "</li>";
        }).join("");
      }
      slot("tnotes", on && r.notes && r.notes.length, on && r.notes ? r.notes.map(function (n) { return "<p>" + n + "</p>"; }).join("") : "");
      // ---- round 62 (result consistency): r.next, the result's own next steps, goes after the working and the small
      // print (headline, key figures, working, assumptions, next steps), in a slot made on first use. Cleared when not
      // shown, so a hidden one never hides "What next" below.
      // r.act: the one thing to do now, right under the headline (income tax: pay by, or file by), made on first use.
      var tact = $("tact");
      if (!tact && on && r.act && sub) {
        tact = D.createElement("div"); tact.id = "tact"; tact.className = "tact"; tact.hidden = true;
        sub.parentNode.insertBefore(tact, sub.nextSibling);
      }
      if (tact) { tact.hidden = !(on && r.act); tact.innerHTML = tact.hidden ? "" : r.act; }
      var tnx = $("tnx");
      if (!tnx && on && r.next && $("tnotes")) {
        tnx = D.createElement("div"); tnx.id = "tnx"; tnx.className = "tnx"; tnx.hidden = true;
        $("tnotes").parentNode.insertBefore(tnx, $("tnotes").nextSibling);
      }
      if (tnx) { tnx.hidden = !(on && r.next); tnx.innerHTML = tnx.hidden ? "" : r.next; }
      // ---- end round 62
      // "What next" links (build.py next_links): shown only with a result, and not when the result has its own next steps.
      var nx = $("tnext");
      if (nx) nx.hidden = !on || !!D.querySelector("#tout .nx:not(#tnext)");
      ["tcopy", "twa", "tlink", "tprint", "tscen"].forEach(function (id) { var b = $(id); if (b) b.disabled = !on; });
      var csv = $("tcsv"); if (csv) csv.hidden = !(on && r.csv);
      var xb = csv && csv.parentNode.querySelector(".xlsxbtn"); if (xb) xb.hidden = csv.hidden;
    }

    var timer, pending = null;
    function activePid() { try { var p = JSON.parse(localStorage.getItem("tb-profile-active") || "null"); return typeof p === "string" ? p : ""; } catch (e) { return ""; } }
    // Autosave keeps what this tab changed on top of what is stored, so a second tab's newer edits are not overwritten.
    var base = {}, linkMode = false, replaceAll = false;
    function isRepKey(k) { return pre.some(function (a) { return k.indexOf(a + "_") === 0; }); }
    function snap() {
      var o = {};
      fields(form).forEach(function (f) { if (!f.el.hasAttribute("data-nosave")) o[f.id] = raw(f); });
      return o;
    }
    function readRec() {
      try {
        var o = JSON.parse(localStorage.getItem(key) || "null");
        return o && typeof o === "object" && !Array.isArray(o) && o.v && typeof o.v === "object" && !Array.isArray(o.v) ? o : null;
      } catch (e) { return null; }
    }
    function dropIndex() {
      try {
        var ix = JSON.parse(localStorage.getItem("tb-t-index") || "[]");
        if (Array.isArray(ix) && ix.indexOf(slug) >= 0) localStorage.setItem("tb-t-index", JSON.stringify(ix.filter(function (s) { return s !== slug; })));
      } catch (e) {}
    }
    function flush() {
      if (!pending) return;
      var r = pending; pending = null; clearTimeout(timer);
      if (linkMode) return;   // figures from a shared link are not saved unless the visitor keeps them
      try {
        var vals = {}, changed = {};
        fields(form).forEach(function (f) {
          if (f.el.hasAttribute("data-nosave")) return;
          var x = raw(f); if (typeof x === "string" && x.length > 50000) x = def(f);
          vals[f.id] = x;
          if (base[f.id] !== x) changed[f.id] = x;
        });
        var cur = replaceAll ? null : readRec(), out = {}, any;
        if (cur) {
          Object.keys(cur.v).forEach(function (k) { var x = cur.v[k]; if ((x == null || typeof x !== "object") && !isRepKey(k)) out[k] = x; });
          Object.keys(changed).forEach(function (k) { out[k] = changed[k]; });
          Object.keys(vals).forEach(function (k) { if (isRepKey(k)) out[k] = vals[k]; });
        } else out = vals;
        any = fields(form).some(function (f) { return !f.el.hasAttribute("data-nosave") && out[f.id] != null && out[f.id] !== def(f); });
        replaceAll = false;
        if (!any) { if (cur) { localStorage.removeItem(key); dropIndex(); } base = vals; return; }
        localStorage.setItem(key, JSON.stringify({ v: out, at: Date.now(), name: D.querySelector("h1").textContent,
          summary: r.empty ? "" : T.strip(r.verdict), pid: activePid() }));
        var ix0 = []; try { ix0 = JSON.parse(localStorage.getItem("tb-t-index") || "[]"); } catch (e2) {}
        var ix = (Array.isArray(ix0) ? ix0 : []).filter(function (s) { return typeof s === "string" && s !== slug; });
        ix.unshift(slug);
        localStorage.setItem("tb-t-index", JSON.stringify(ix.slice(0, 60)));
        base = vals;
      } catch (e) { if (TB.fullNotice) TB.fullNotice(e); }
    }
    // Another tab saved, reset or deleted this calculator's figures: follow it, and do not write the old ones back.
    function reload(vals) {
      repSetup(form, vals || {});
      fields(form).forEach(function (f) {
        var x = vals && vals[f.id] != null && typeof vals[f.id] !== "object" ? vals[f.id] : null;
        if (x != null) put(f, x); else { put(f, def(f)); if (f.kind !== "seg" && f.kind !== "chk" && f.kind !== "sel") f.el.value = def(f); }
      });
      openFilled();   // round-99
      base = snap();
      run(); pending = null; clearTimeout(timer);
    }
    window.addEventListener("storage", function (e) {
      if (linkMode) return;
      try { if (e.storageArea && e.storageArea !== localStorage) return; } catch (x) { return; }
      if (e.key !== null && e.key !== key) return;
      var cur = readRec();
      if (!cur) { pending = null; clearTimeout(timer); reload(null); return; }   // removed (Reset or Delete everything elsewhere)
      if (pending) return;   // this tab has edits waiting: they are merged on top when they are saved
      reload(cur.v);
    });
    function save(r) {
      pending = r;
      clearTimeout(timer);
      timer = setTimeout(flush, 400);
    }
    document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") flush(); });
    addEventListener("pagehide", flush);

    function link() {
      var p = [];
      fields(form).forEach(function (f) {
        if (f.el.hasAttribute("data-noshare") || f.el.tagName === "TEXTAREA") return;   // personal free text (names, contacts, notes) is marked data-noshare and never goes into a link
        var x = raw(f);
        if (x !== def(f) || (f.id === "year" && f.kind === "sel") || f.el.hasAttribute("data-dated")) p.push(encodeURIComponent(f.id) + "=" + encodeURIComponent(f.kind === "num" ? String(TB.tax.parse(x, { dec: f.el.hasAttribute("data-dec"), neg: f.el.hasAttribute("data-neg") })) : x));
      });
      if (TB.year && yearUsed) p.push("ty=" + encodeURIComponent(TB.year()));
      // A translated calculator page (<html lang="hi">, built at hi/<slug>/; any language at <code>/<slug>/) links to
      // itself, not to the English page. Read from the page, not location, so a page opened offline or from a copy
      // still links to the site.
      var lp = TB.lang && TB.lang !== "en" ? TB.lang + "/" : "";
      return TB.site + "/" + lp + slug + "/" + (p.length ? "#?" + p.join("&") : "");
    }
    T.link = link;
    // For the language picker (site.js): this page's inputs as a query ("?a=1&b=2", or "").
    TB.pageQuery = function () { var u = link(), i = u.indexOf("?"); return i < 0 ? "" : u.slice(i); };
    function text(r) {
      var s = text0(r);
      return TB.msg ? TB.msg(s) : s;
    }
    function text0(r) {   // r.ty: the year a result was worked on, when it is not the picked one (round-103 bonus-tax-calculator)
      if (r.text) return r.text + "\n\n" + (yearUsed ? "Worked on tax year " + (r.ty || TB.year()) + ". " : "") + link();
      var L = [T.strip(r.verdict)];
      if (r.sub) L.push(T.strip(r.sub));
      (r.rows || []).filter(Boolean).forEach(function (x) { L.push(T.strip(x[0]) + ": " + T.strip(T.val(x[1]))); });
      L.push("", (yearUsed ? "Worked on tax year " + (r.ty || TB.year()) + ". " : "") + "From TaxBachat: " + link());
      return L.join("\n");
    }

    // Values: a shared link first, then what this browser saved, then the profile, then the defaults.
    var P = new URLSearchParams(location.search), F = fields(form), byId = Object.create(null), pre = [];
    F.forEach(function (f) { byId[f.id] = f; });
    form.querySelectorAll("[data-rep]").forEach(function (fs) { pre = pre.concat(repIds(fs)); });
    var known = function (k) {
      return byId[k] || pre.some(function (a) { return k.indexOf(a + "_") === 0 && /^\d+$/.test(k.slice(a.length + 1)); });
    };
    var shared = {}, hasShared = false;
    P.forEach(function (x, k) { if (known(k)) { shared[k] = x; hasShared = true; } });
    var saved = null;
    try { saved = JSON.parse(localStorage.getItem(key) || "null"); } catch (e) {}
    var sv = saved && typeof saved === "object" && !Array.isArray(saved) && saved.v && typeof saved.v === "object" && !Array.isArray(saved.v) ? saved.v : null;
    if (sv) { var clean0 = Object.create(null); Object.keys(sv).forEach(function (k) { var x = sv[k]; if (x == null || typeof x !== "object") clean0[k] = x; }); sv = clean0; }
    if (saved && typeof saved === "object" && !Array.isArray(saved)) { if (typeof saved.pid !== "string") saved = { v: sv, pid: "" }; else saved = { v: sv, pid: saved.pid }; } else saved = null;
    var start = hasShared ? shared : sv;
    repSetup(form, start || {});
    if (cfg.prepare) cfg.prepare(start || {}, ctx);
    F = fields(form); F.forEach(function (f) { byId[f.id] = f; });
    if (start) Object.keys(start).forEach(function (k) { if (byId[k]) put(byId[k], start[k]); });
    else {
      var pr = TB.profile.get();
      F.forEach(function (f) { var pk = f.el.getAttribute("data-p"); if (pk && pr[pk] != null && pr[pk] !== "") put(f, pr[pk]); });
    }
    var pf = !hasShared && saved && saved.pid && saved.pid !== activePid();
    if (pf) {   // the active profile changed since this was saved: the profile's figures win over the old ones
      var pr2 = TB.profile.get();
      F.forEach(function (f) { var pk = f.el.getAttribute("data-p"); if (pk && pr2[pk] != null && pr2[pk] !== "") put(f, pr2[pk]); });
    }
    var ty = P.get("ty");
    if (ty && TB.setYear && TB.years && TB.years.indexOf(ty) >= 0 && TB.year() !== ty) {
      TB.setYear(ty, true);   // a shared link keeps its year for this page view only; the visitor's own choice is not overwritten
      if (hasShared) Object.keys(shared).forEach(function (k) { if (byId[k]) put(byId[k], shared[k]); });   // the link's own values win over the year follow
    } else if (!hasShared) followYear();
    if (hasShared) history.replaceState(null, "", location.pathname + location.hash);
    if (hasShared) {   // link figures are shown, not saved: the visitor's own saved figures stay until they choose to keep these
      linkMode = true;
      var ln = D.createElement("p");
      ln.id = "tlinknote"; ln.className = "plate small"; ln.setAttribute("role", "status");
      ln.innerHTML = (P.get("sample") === "1" ? '<b>Sample numbers — replace with yours.</b> They are not saved' : 'These figures came from a link, so they are not saved')
        + ' and your own saved figures are untouched. <button type="button" class="lnk" id="tlinkkeep">Keep these</button>';
      form.parentNode.insertBefore(ln, form);
      ln.querySelector("button").addEventListener("click", function () {
        linkMode = false; replaceAll = true; ln.remove();
        pending = ctx.last || { empty: true }; flush();
        if (!readRec()) { var m = D.createElement("small"); m.textContent = "Couldn’t save them: this browser’s storage is off or full."; form.parentNode.insertBefore(m, form); setTimeout(function () { m.remove(); }, 4000); }
      });
    }
    // A fold that holds a figure opens, on arrival and when another tab's figures come in, so none is counted out of sight.
    function openFilled() {
      form.querySelectorAll("details").forEach(function (d) {
        if (d.querySelector("input,select,textarea,.seg") && fields(d).some(function (f) { var x = raw(f); return x !== def(f); })) d.open = true;
      });
    }
    openFilled();

    form.addEventListener("input", run);
    form.addEventListener("change", run);
    form.addEventListener("click", function (e) {
      var add = e.target.closest(".repadd"), del = e.target.closest(".repdel");
      if (add || del) {
        e.preventDefault();
        var fs = (add || del).closest("[data-rep]");
        if (add) { var row = addRow(fs); if (row) { var f1 = row.querySelector("input,select,textarea"); if (f1) f1.focus(); } }
        else { del.closest(".reprow").remove(); paintRows(fs); }
        run();
        return;
      }
      var b = e.target.closest(".seg button");
      if (!b || !form.contains(b)) return;
      e.preventDefault();
      setSeg(b.parentNode, b.getAttribute("data-v"));
      run();
    });
    form.addEventListener("focusout", function (e) {
      var el = e.target;
      if (el.tagName !== "INPUT" || kindOf(el) !== "num" || el.hasAttribute("data-dec") || !el.value.trim()) return;
      var n = TB.tax.parse(el.value, { neg: el.hasAttribute("data-neg") });
      if (n || /^[\s0₹,]*$/.test(el.value)) el.value = (n < 0 ? "-" : "") + Math.abs(n).toLocaleString("en-IN");
    });
    var reset = $("treset");
    if (reset) reset.addEventListener("click", function (e) {
      e.preventDefault();
      repSetup(form, {});
      fields(form).forEach(function (f) { put(f, def(f)); if (f.kind !== "seg" && f.kind !== "chk" && f.kind !== "sel") f.el.value = def(f); });
      try { localStorage.removeItem(key); } catch (x) {}
      dropIndex();
      var ln0 = $("tlinknote"); if (ln0) ln0.remove();
      linkMode = false; replaceAll = false;
      if (cfg.reset) cfg.reset(ctx);
      base = snap();
      run();
      pending = null; clearTimeout(timer);
    });
    var keep = $("tkeep");
    if (keep) {
      keep.hidden = !form.querySelector("[data-p]");
      keep.addEventListener("click", function (e) {
        e.preventDefault();
        var o = {};
        fields(form).forEach(function (f) { var pk = f.el.getAttribute("data-p"); if (pk) o[pk] = raw(f); });
        var got = TB.profile.set(o), ok = Object.keys(o).every(function (k) { return o[k] === "" || o[k] == null ? got[k] == null : String(got[k]) === String(o[k]); });
        try { ok = ok && Object.keys(o).every(function (k) { var q = JSON.parse(localStorage.getItem("tb-profile") || "{}"); return o[k] === "" || o[k] == null ? q[k] == null : String(q[k]) === String(o[k]); }); } catch (e) { ok = false; }
        var was = keep.textContent; keep.textContent = ok ? "Saved to your profile" : "Couldn’t save: this browser’s storage is off or full";
        setTimeout(function () { keep.textContent = was; }, 1600);
      });
    }
    // Named scenarios: save this calculation under a name ("Base plan", "With home loan") and compare two on the My
    // TaxBachat page. Stored in tb-scenarios; my-core.js reads it. The calculator's own autosave is not touched.
    var tacts = D.querySelector(".tacts");
    if (tacts && $("tlink") && !$("tscen")) {
      var sb = D.createElement("button");
      sb.type = "button"; sb.id = "tscen"; sb.className = "lnk"; sb.disabled = true; sb.textContent = "Save as scenario";
      $("tlink").parentNode.insertBefore(sb, $("tlink").nextSibling);
    }
    function labelOf(f) {
      var fe = f.el.closest && f.el.closest(".fld"), lab = fe && fe.querySelector("label");
      if (!lab) return f.id;
      var c = lab.cloneNode(true);
      c.querySelectorAll("small").forEach(function (s) { s.remove(); });
      return c.textContent.replace(/\s+/g, " ").trim() || f.id;
    }
    // What a scenario keeps: the raw values (to reopen it), the changed fields as shown, and the result's figures.
    T.scenarioData = function (c) {
      var r = c.last, vals = {}, inputs = [], facts = [];
      fields(form).forEach(function (f) {
        if (f.el.hasAttribute("data-nosave")) return;
        var x = raw(f); vals[f.id] = x;
        if (x === def(f) || x === "") return;
        var shown = x;
        if (f.kind === "seg") { var pb = f.el.querySelector('button[aria-pressed="true"]'); shown = pb ? pb.textContent.trim() : x; }
        else if (f.kind === "sel") { var op = f.el.options[f.el.selectedIndex]; shown = op ? op.textContent.trim() : x; }
        else if (f.kind === "chk") shown = x === "1" ? "Yes" : "No";
        else if (f.kind === "num" && !f.el.hasAttribute("data-dec")) shown = TB.tax.parse(x, { neg: f.el.hasAttribute("data-neg") }).toLocaleString("en-IN");
        inputs.push([labelOf(f), shown]);
      });
      if (r && !r.empty) {
        (r.cmp || []).forEach(function (b) { facts.push([T.strip(b.label), b.value]); });
        (r.rows || []).filter(Boolean).forEach(function (x) { facts.push([T.strip(x[0]), typeof x[1] === "number" ? x[1] : T.strip(x[1])]); });
      }
      return { v: vals, inputs: inputs, facts: facts, summary: r && !r.empty ? T.strip(r.verdict) : "" };
    };
    var scenBtn = $("tscen");
    if (scenBtn) scenBtn.addEventListener("click", function (e) {
      e.preventDefault();
      if (!ctx.last || ctx.last.empty) return;
      var old = D.getElementById("tscenf");
      if (old) { old.querySelector("input").focus(); return; }
      var f = D.createElement("form");
      f.id = "tscenf"; f.className = "eg-scen-form"; f.setAttribute("onsubmit", "return false");
      f.innerHTML = '<input type="text" maxlength="40" list="tscenl" aria-label="Scenario name" placeholder="Name it, like Base plan" autocomplete="off">' +
        '<datalist id="tscenl"><option value="Base plan"><option value="With home loan"><option value="After appraisal"></datalist>' +
        '<button type="submit" class="btn small">Save</button><button type="button" class="lnk" data-x>Cancel</button>' +
        '<p class="small" id="tscenm" role="status" style="flex-basis:100%;margin:0"></p>';
      tacts.parentNode.insertBefore(f, tacts.nextSibling);
      var inp = f.querySelector("input"), msg = f.querySelector("#tscenm");
      inp.focus();
      f.querySelector("[data-x]").addEventListener("click", function () { f.remove(); scenBtn.focus(); });
      f.addEventListener("submit", function (ev) {
        ev.preventDefault();
        var d = T.scenarioData(ctx), res = T.saveScenario(slug, inp.value, d);
        if (res.error) { msg.textContent = res.error; return; }
        msg.innerHTML = "Saved as “" + TB.esc(res.name) + "”. Compare scenarios on <a href=\"" + TB.base + "my/#my-scen\">My TaxBachat</a>.";
        inp.value = "";
      });
    });

    var on = function (id, fn) { var b = $(id); if (b) b.addEventListener("click", function (e) { e.preventDefault(); if (ctx.last && !ctx.last.empty) fn(b); }); };
    on("tcopy", function (b) { TB.copyText(text(ctx.last), b); });
    on("tlink", function (b) { TB.copyText(link(), b); });
    // The WhatsApp message goes out in the page's language too (TB.msg on a translated page, as "Copy result" does).
    on("twa", function () { var r = ctx.last, m = r.share || T.strip(r.verdict); TB.whatsapp((TB.msg ? TB.msg(m) : m) + " " + link()); });
    on("tprint", function () { window.print(); });
    on("tcsv", function () { if (ctx.last.csv) T.csv(ctx.last.csv, slug + ".csv"); });
    T.excelBtn($("tcsv"), function () { if (ctx.last && !ctx.last.empty && ctx.last.csv) T.xlsx(ctx.last.csv, slug + ".xlsx", slug); });
    var fav = $("tfav");
    if (fav) {
      var paintFav = function () { var x = T.favs().indexOf(slug) >= 0; fav.setAttribute("aria-pressed", x); fav.lastChild.textContent = x ? "In your favourites" : "Add to favourites"; };
      fav.addEventListener("click", function () {
        var a = T.favs(), i = a.indexOf(slug);
        if (i >= 0) a.splice(i, 1); else a.unshift(slug);
        T.setFavs(a); paintFav();
      });
      paintFav();
    }
    window.addEventListener("beforeprint", function () { var w = $("tworkw"); if (w && !w.hidden) w.open = true; });
    // Print summary: at print time, a short sheet goes in: the date printed, the inputs as label: value pairs (from the
    // form's labelled fields; empty, hidden and untouched fields in closed sections are left out) and a footer that says
    // this is information, not advice, and not an official computation or form. It is removed after printing.
    if ($("tprint")) $("tprint").hidden = false;   // the button needs the script, so it stays hidden without it
    function printRows() {
      var rows = [];
      fields(form).forEach(function (f) {
        var el = f.el, x = raw(f);
        if (f.kind === "text" || el.type === "hidden" || el.closest("[hidden]")) return;
        if (x === "" || x == null) return;
        var shut = el.closest("details:not([open])"), same = x === def(f);
        if (shut && same) return;                                  // an optional section nobody opened or changed
        if (!shut && !el.getClientRects().length && !(f.kind === "seg")) return;   // not shown on screen
        if (f.kind === "chk" && same && x === "0") return;          // unticked boxes left as they were
        var shown = x;
        if (f.kind === "seg") { var pb = el.querySelector('button[aria-pressed="true"]') || el.querySelector("button"); shown = pb ? pb.textContent.trim() : x; }
        else if (f.kind === "sel") { var op = el.options[el.selectedIndex]; shown = op ? op.textContent.trim() : x; }
        else if (f.kind === "chk") shown = TB.t(x === "1" ? "Yes" : "No");
        else if (f.kind === "num" && !el.hasAttribute("data-dec")) { var nv = TB.tax.parse(x, { neg: el.hasAttribute("data-neg") }); shown = isFinite(nv) ? nv.toLocaleString("en-IN") : x; }
        rows.push([labelOf(f), String(shown)]);
      });
      return rows;
    }
    window.addEventListener("beforeprint", function () {
      TB.printSummary({ form: form, out: $("tout"), year: TB.printYear(D.querySelector("#tout") || D.querySelector(".out")), rows: printRows() });
    });
    window.addEventListener("afterprint", TB.printDrop);
    if (cfg.init) cfg.init(ctx);
    base = snap();
    if (pf) { var pr3 = TB.profile.get(); F.forEach(function (f) { var pk = f.el.getAttribute("data-p"); if (pk && pr3[pk] != null && pr3[pk] !== "") delete base[f.id]; }); }   // profile figures that replaced old saved ones still need saving
    run();
    return ctx;
  };
})();
