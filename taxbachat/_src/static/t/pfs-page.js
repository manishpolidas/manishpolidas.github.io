/* Proof file shrinker. Photos are drawn on a canvas (the redactor's pattern: scale to a longest side), re-saved as
   JPEG at the chosen quality (stepped down, then shrunk, to meet a target size) and joined into one PDF by pdf() below:
   a minimal PDF 1.4 writer, one A4 page a photo, the JPEG bytes embedded unchanged with /DCTDecode. No libraries,
   no network, no storage of the photos. calc() is pure: it reads the hidden "sizes" (orig:new;...) and "pdfb" fields,
   which setup() fills, so tests/proof_file_shrinker.json can check it. PDFs chosen as input are refused, not opened. */
(function () {
  var T = TB.T;
  var A4 = [595.28, 841.89], MARGIN = 18;

  function kb(b) { b = Math.max(0, +b || 0); return b < 1024 ? b + " bytes" : b < 1048576 ? Math.round(b / 102.4) / 10 + " KB" : Math.round(b / 104857.6) / 10 + " MB"; }
  function parse(s) {
    return String(s || "").split(";").map(function (p) { var a = p.split(":"); return [+a[0] || 0, +a[1] || 0]; })
      .filter(function (a) { return a[0] > 0 && a[1] > 0; });
  }

  // Where a w x h picture sits on an A4 page (landscape for a wide picture): [pageW, pageH, x, y, drawW, drawH] in points.
  function fit(w, h) {
    var P = w > h ? [A4[1], A4[0]] : A4, k = Math.min((P[0] - 2 * MARGIN) / w, (P[1] - 2 * MARGIN) / h);
    var dw = +(w * k).toFixed(2), dh = +(h * k).toFixed(2);
    return [P[0], P[1], +((P[0] - dw) / 2).toFixed(2), +((P[1] - dh) / 2).toFixed(2), dw, dh];
  }
  function bytes(s) { var u = new Uint8Array(s.length); for (var i = 0; i < s.length; i++) u[i] = s.charCodeAt(i) & 255; return u; }
  // pages: [{jpg: Uint8Array, w, h}] -> Uint8Array of a PDF.
  function pdf(pages) {
    var parts = [], off = [], len = 0, n = 2 + 3 * pages.length;
    function add(x) { var u = typeof x === "string" ? bytes(x) : x; parts.push(u); len += u.length; }
    function obj(i, body) { off[i] = len; add(i + " 0 obj\n"); [].concat(body).forEach(add); add("\nendobj\n"); }
    add("%PDF-1.4\n%\xE2\xE3\xCF\xD3\n");
    var kids = pages.map(function (p, i) { return (3 + 3 * i) + " 0 R"; }).join(" ");
    obj(1, "<< /Type /Catalog /Pages 2 0 R >>");
    obj(2, "<< /Type /Pages /Kids [" + kids + "] /Count " + pages.length + " >>");
    pages.forEach(function (p, i) {
      var b = 3 + 3 * i, f = fit(p.w, p.h), c = "q " + f[4] + " 0 0 " + f[5] + " " + f[2] + " " + f[3] + " cm /Im0 Do Q";
      obj(b, "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 " + f[0] + " " + f[1] + "] /Resources << /XObject << /Im0 " + (b + 1) +
        " 0 R >> >> /Contents " + (b + 2) + " 0 R >>");
      obj(b + 1, ["<< /Type /XObject /Subtype /Image /Width " + p.w + " /Height " + p.h + " /ColorSpace /DeviceRGB /BitsPerComponent 8" +
        " /Filter /DCTDecode /Length " + p.jpg.length + " >>\nstream\n", p.jpg, "\nendstream"]);
      obj(b + 2, "<< /Length " + c.length + " >>\nstream\n" + c + "\nendstream");
    });
    var x = len, xr = "xref\n0 " + (n + 1) + "\n0000000000 65535 f \n";
    for (var i = 1; i <= n; i++) xr += ("000000000" + off[i]).slice(-10) + " 00000 n \n";
    add(xr + "trailer\n<< /Size " + (n + 1) + " /Root 1 0 R >>\nstartxref\n" + x + "\n%%EOF\n");
    var out = new Uint8Array(len), at = 0;
    parts.forEach(function (u) { out.set(u, at); at += u.length; });
    return out;
  }

  function calc(v) {
    var L = parse(v.sizes), one = !!v.onepdf, tgt = Math.max(0, +v.target || 0) * 1024;
    if (!L.length) return { empty: true, emptySub: "Add photos or scans of your proofs, or try the made-up receipts." };
    var o = 0, s = 0;
    L.forEach(function (a) { o += a[0]; s += a[1]; });
    var fin = one && +v.pdfb > 0 ? +v.pdfb : s, cut = o > 0 ? Math.round((1 - fin / o) * 100) : 0;
    var r = { n: { pages: L.length, orig: o, out: fin, cut: cut, fits: tgt ? (fin <= tgt ? 1 : 0) : -1 } };
    r.verdict = (one ? "One PDF of <em>" : "<em>") + kb(fin) + "</em>" + (one ? "" : " in " + L.length + " JPEG" + (L.length === 1 ? "" : "s")) +
      (cut > 0 ? ", " + cut + "% smaller" : "");
    r.sub = tgt ? (fin <= tgt ? "Under your " + kb(tgt) + " limit. Open it and check every figure is readable before you upload."
      : "Still over your " + kb(tgt) + " limit. Try Black and white, a smaller longest side, or two uploads.")
      : "Open it and check every figure is readable before you upload.";
    r.rows = [["Pages", String(L.length)], ["Photos as added", kb(o)], [one ? "PDF" : "JPEGs", kb(fin)]];
    if (tgt) r.rows.push(["Your limit", kb(tgt)]);
    r.table = { head: ["Page", "As added", "Now"], rows: L.map(function (a, i) { return [String(i + 1), kb(a[0]), kb(a[1])]; }) };
    r.notes = ["The photos stay in this browser tab. Nothing is uploaded or saved; Clear or closing the tab drops them.",
      "PDFs you already have are not compressed here."];
    return r;
  }

  function setup(ctx) {
    var f = document.getElementById("tf"), q = function (c) { return f.querySelector(c); };
    var inp = q(".pfs-in"), st = q(".pfs-st"), th = q(".pfs-th"), go = q(".pfs-go"), save = q(".pfs-save"), clr = q(".pfs-clr");
    var sizes = document.getElementById("sizes"), pdfb = document.getElementById("pdfb"), qual = document.getElementById("qual"), qv = q(".pfs-qv");
    var srcs = [], outs = [], busy = false, made = null;

    function say(t) { st.textContent = t; }
    function stale() {
      outs = []; made = null; save.disabled = true; sizes.value = ""; pdfb.value = "0";
      go.disabled = !srcs.length; clr.hidden = !srcs.length; ctx.update();
    }
    function thumb(el, w, h) {
      var c = document.createElement("canvas"), k = 90 / h;
      c.width = Math.max(1, Math.round(w * k)); c.height = 90; c.getContext("2d").drawImage(el, 0, 0, c.width, c.height);
      th.appendChild(c);
    }
    function addSrc(el, w, h, size, name) { srcs.push({ el: el, w: w, h: h, size: size, name: name }); thumb(el, w, h); }
    function blob(cv, qq) { return new Promise(function (res) { cv.toBlob(function (b) { res(b); }, "image/jpeg", qq); }); }
    function draw(s, side, gray) {
      var k = Math.min(1, side / Math.max(s.w, s.h)), cv = document.createElement("canvas"), g = cv.getContext("2d");
      cv.width = Math.max(1, Math.round(s.w * k)); cv.height = Math.max(1, Math.round(s.h * k));
      g.fillStyle = "#fff"; g.fillRect(0, 0, cv.width, cv.height); g.drawImage(s.el, 0, 0, cv.width, cv.height);
      if (gray) {
        var d = g.getImageData(0, 0, cv.width, cv.height), p = d.data;
        for (var i = 0; i < p.length; i += 4) { var y = Math.round(p[i] * 0.299 + p[i + 1] * 0.587 + p[i + 2] * 0.114); p[i] = p[i + 1] = p[i + 2] = y; }
        g.putImageData(d, 0, 0);
      }
      return cv;
    }
    // One photo to a JPEG under budget (bytes; 0 = none): quality first, then the size, down to fixed floors.
    function shrink(s, side, qq, gray, budget) {
      var cv = draw(s, side, gray);
      return blob(cv, qq).then(function (b) {
        if (!budget || !b || b.size <= budget) return [b, cv];
        var lo = 0.3, hi = qq, best = null;
        function step(i) {
          if (i >= 5) return best ? Promise.resolve([best, cv]) : blob(cv, 0.3).then(function (b2) {
            if (b2.size <= budget || side <= 600) return [b2, cv];
            return shrink(s, Math.round(side * 0.8), qq, gray, budget);
          });
          var mid = (lo + hi) / 2;
          return blob(cv, mid).then(function (b3) { if (b3.size <= budget) { best = b3; lo = mid; } else hi = mid; return step(i + 1); });
        }
        return step(0);
      });
    }
    function make() {
      if (busy || !srcs.length) return;
      busy = true; go.disabled = true; say("Working on " + srcs.length + " photo" + (srcs.length === 1 ? "" : "s") + " in this browser…");
      var v = T.read(f), side = +v.side || 1600, qq = Math.min(95, Math.max(30, +v.qual || 70)) / 100;
      var tgt = Math.max(0, +v.target || 0) * 1024, budget = tgt ? Math.max(8192, Math.floor((tgt - 1024 - 400 * srcs.length) / srcs.length)) : 0;
      outs = [];
      var chain = Promise.resolve();
      srcs.forEach(function (s) {
        chain = chain.then(function () { return shrink(s, side, qq, !!v.gray, budget); })
          .then(function (r) { return r[0].arrayBuffer().then(function (ab) { outs.push({ jpg: new Uint8Array(ab), w: r[1].width, h: r[1].height, blob: r[0], from: s.size }); }); });
      });
      chain.then(function () {
        sizes.value = outs.map(function (o) { return o.from + ":" + o.blob.size; }).join(";");
        if (v.onepdf) { made = new Blob([pdf(outs)], { type: "application/pdf" }); pdfb.value = String(made.size); } else { made = null; pdfb.value = "0"; }
        say("Done. Nothing was uploaded. Check the sizes below, then download.");
        save.disabled = false;
      }).catch(function () { say("This browser couldn’t make the file. Try fewer or smaller photos."); })
        .then(function () { busy = false; go.disabled = !srcs.length; ctx.update(); });
    }
    function dl(b, name) {
      var a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = name;
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
    }

    inp.addEventListener("change", function () {
      var files = [].slice.call(inp.files || []); inp.value = "";
      var pdfs = files.filter(function (x) { return /pdf$/i.test(x.type) || /\.pdf$/i.test(x.name); }), imgs = files.filter(function (x) { return pdfs.indexOf(x) < 0; });
      var msg = pdfs.length ? "Skipped " + pdfs.length + " PDF" + (pdfs.length === 1 ? "" : "s") + ": PDFs you already have are not compressed here. Add a screenshot of the page instead. " : "";
      var left = imgs.length;
      if (!left) { say(msg || "No pictures chosen."); return; }
      imgs.forEach(function (file) {
        var url = URL.createObjectURL(file), im = new Image();
        im.onload = function () { addSrc(im, im.naturalWidth, im.naturalHeight, file.size, file.name); if (!--left) { say(msg + srcs.length + " photo" + (srcs.length === 1 ? "" : "s") + " ready. Nothing was uploaded."); stale(); } };
        im.onerror = function () { URL.revokeObjectURL(url); msg += "Couldn’t open " + file.name + ". "; if (!--left) { say(msg); stale(); } };
        im.src = url;
      });
    });
    q(".pfs-sample").addEventListener("click", function () {
      var jobs = [];
      [["RENT RECEIPT (made up)", "Received 25,000 for May 2026", "Landlord: A. Example"], ["LIFE INSURANCE PREMIUM (made up)", "Premium paid: 18,400", "Policy 000000"]].forEach(function (L) {
        var c = document.createElement("canvas"); c.width = 2400; c.height = 1600;
        var g = c.getContext("2d"); g.fillStyle = "#fbfaf4"; g.fillRect(0, 0, 2400, 1600);
        for (var i = 0; i < 4000; i++) { g.fillStyle = "rgba(0,0,0," + (Math.random() * 0.05) + ")"; g.fillRect(Math.random() * 2400, Math.random() * 1600, 3, 3); }
        g.fillStyle = "#123"; g.font = "bold 90px sans-serif"; g.fillText(L[0], 120, 240); g.font = "70px sans-serif";
        g.fillText(L[1], 120, 520); g.fillText(L[2], 120, 680);
        jobs.push(blob(c, 0.92).then(function (b) { addSrc(c, 2400, 1600, b ? b.size : 1, ""); }));
      });
      Promise.all(jobs).then(function () { say("Two made-up receipts added. Choose Make the file."); stale(); });
    });
    clr.addEventListener("click", function () { srcs = []; th.textContent = ""; say("Cleared. The photos are gone from this page."); stale(); });
    go.addEventListener("click", make);
    save.addEventListener("click", function () {
      var d = new Date().toISOString().slice(0, 10);
      if (made) { dl(made, "proofs-" + d + ".pdf"); say("Downloaded proofs-" + d + ".pdf. It was made on this device."); }
      else outs.forEach(function (o, i) { setTimeout(function () { dl(o.blob, "proof-" + d + "-" + (i + 1) + ".jpg"); }, i * 400); });
    });
    function upq() { qv.textContent = qual.value; }
    qual.addEventListener("input", upq); upq();
    ["qual", "side", "target", "gray", "onepdf"].forEach(function (id) {
      var el = document.getElementById(id);
      if (el) el.addEventListener("change", function () { if (outs.length) { say("Settings changed: choose Make the file again."); stale(); } });
    });
  }

  TB.calc["proof-file-shrinker"] = calc;
  TB.pfs = { pdf: pdf, fit: fit, kb: kb };
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "proof-file-shrinker") {
    var bound = false;
    TB.tool({ calc: calc, render: function (r, v, ctx) { if (!bound) { bound = true; setup(ctx); } } });
  }
})();
