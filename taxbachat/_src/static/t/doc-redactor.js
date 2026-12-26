/* Document redactor. Draws a chosen photo on a canvas, lets the reader drag solid black boxes over it, stamps a
   watermark "Only for <purpose>, <date>" and downloads a PNG encoded fresh from the canvas (so no EXIF from the photo).
   No network, no storage: every field is data-nosave, the photo stays in memory and is dropped with "Clear the photo".
   calc() is pure (watermark text, box count) so tests/doc_redactor.json can check it; the drawing is in setup(). */
(function () {
  var T = TB.T, MN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var MAXSIDE = 2400;   // longest side kept, in pixels: enough to read, small enough for a phone's memory

  function longDate(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || ""));
    var d = m ? new Date(+m[1], +m[2] - 1, +m[3]) : new Date();
    return d.getDate() + " " + MN[d.getMonth()] + " " + d.getFullYear();
  }
  function mark(v) {
    var p = String(v.purpose || "").replace(/\s+/g, " ").trim().slice(0, 80), d = longDate(v.wdate);
    return p ? "Only for " + p + ", " + d : "Copy shared on " + d;
  }

  function calc(v) {
    var wm = mark(v);
    if (String(v.img || "") !== "1") return { empty: true, wm: wm, emptySub: "Choose a photo or screenshot of the document, or try the made-up payslip." };
    var nb = Math.max(0, parseInt(v.nbox, 10) || 0), has = !!String(v.purpose || "").trim();
    var o = { n: { boxes: nb, purpose: has ? 1 : 0, tile: v.tile ? 1 : 0 }, wm: wm };
    o.verdict = nb ? "Ready: <em>" + nb + " box" + (nb === 1 ? "" : "es") + "</em> hidden" : "Nothing hidden yet";
    o.sub = nb ? "Check the picture above, then download the PNG and share only that." : "Drag across the picture to cover PAN, account numbers, salary figures or signatures.";
    o.rows = [["Watermark", TB.esc(wm)], ["Black boxes", String(nb)], ["Repeated across the page", v.tile ? "Yes" : "No"]];
    o.notes = ["The photo stays in this browser tab. Nothing is uploaded or saved; close the tab or use “Clear the photo” to drop it."];
    if (!has) o.notes.push("Add who it is for in “Only for”, so a leaked copy shows where it came from.");
    return o;
  }

  function setup(ctx) {
    var f = document.getElementById("tf"), q = function (c) { return f.querySelector(c); };
    var cv = q(".dr-cv"), g = cv.getContext("2d"), wrap = q(".dr-wrap"), bar = q(".dr-tools"), st = q(".dr-st");
    var inp = q(".dr-in"), save = q(".dr-save"), img = document.getElementById("img"), nbox = document.getElementById("nbox");
    var src = null, boxes = [], drag = null;

    function v() { return T.read(f); }
    function wmDraw(val) {
      var w = cv.width, h = cv.height, text = mark(val), fs = Math.max(14, Math.round(Math.min(w, h) / 22));
      g.save();
      g.font = "bold " + fs + "px sans-serif";
      if (val.tile) {
        g.fillStyle = "rgba(180,0,0,0.28)";
        g.translate(w / 2, h / 2); g.rotate(-Math.atan2(h, w));
        var tw = g.measureText(text).width + fs * 3, diag = Math.sqrt(w * w + h * h);
        for (var y = -diag / 2; y < diag / 2; y += fs * 4) for (var x = -diag / 2 - ((y / (fs * 4)) % 2 ? tw / 2 : 0); x < diag / 2; x += tw) g.fillText(text, x, y);
        g.setTransform(1, 0, 0, 1, 0, 0);
      }
      var bh = fs * 1.8;
      g.fillStyle = "rgba(255,255,255,0.85)"; g.fillRect(0, h - bh, w, bh);
      g.fillStyle = "#900"; g.textBaseline = "middle"; g.fillText(text, fs * 0.6, h - bh / 2, w - fs * 1.2);
      g.restore();
    }
    function draw(final) {
      if (!src) return;
      g.drawImage(src, 0, 0, cv.width, cv.height);
      g.fillStyle = "#000";
      boxes.forEach(function (b) { g.fillRect(b[0], b[1], b[2], b[3]); });
      if (drag && !final) { g.strokeStyle = "#e00"; g.lineWidth = Math.max(2, cv.width / 400); g.strokeRect(drag[0], drag[1], drag[2], drag[3]); }
      wmDraw(v());
    }
    function sync() { nbox.value = String(boxes.length); ctx.update(); draw(); }
    function load(el, w, h, name) {
      var k = Math.min(1, MAXSIDE / Math.max(w, h));
      cv.width = Math.max(1, Math.round(w * k)); cv.height = Math.max(1, Math.round(h * k));
      src = el; boxes = []; img.value = "1";
      wrap.hidden = false; bar.hidden = false; save.disabled = false;
      st.textContent = name ? "Opened " + name + " in this browser. Nothing was uploaded." : "A made-up payslip: try covering the PAN and the account number.";
      sync();
    }
    function pt(e) {
      var r = cv.getBoundingClientRect();
      return [(e.clientX - r.left) * cv.width / r.width, (e.clientY - r.top) * cv.height / r.height];
    }
    var start = null;
    cv.addEventListener("pointerdown", function (e) { if (!src) return; start = pt(e); drag = [start[0], start[1], 0, 0]; cv.setPointerCapture(e.pointerId); e.preventDefault(); });
    cv.addEventListener("pointermove", function (e) {
      if (!start) return;
      var p = pt(e);
      drag = [Math.min(start[0], p[0]), Math.min(start[1], p[1]), Math.abs(p[0] - start[0]), Math.abs(p[1] - start[1])];
      draw();
    });
    function end() {
      if (!start) return;
      if (drag && drag[2] > 3 && drag[3] > 3) boxes.push(drag);
      start = null; drag = null; sync();
    }
    cv.addEventListener("pointerup", end);
    cv.addEventListener("pointercancel", end);

    inp.addEventListener("change", function () {
      var file = inp.files && inp.files[0]; inp.value = "";
      if (!file) return;
      if (/pdf$/i.test(file.type) || /\.pdf$/i.test(file.name)) { st.textContent = "This page opens pictures only. Open the PDF, take a screenshot of the page you need, and choose that."; return; }
      var url = URL.createObjectURL(file), im = new Image();
      im.onload = function () { load(im, im.naturalWidth, im.naturalHeight, file.name); URL.revokeObjectURL(url); };
      im.onerror = function () { URL.revokeObjectURL(url); st.textContent = "This browser can’t open that picture. Try a JPEG or PNG, or a screenshot of it."; };
      im.src = url;
    });
    q(".dr-sample").addEventListener("click", function () {
      var s = document.createElement("canvas"); s.width = 900; s.height = 560;
      var c = s.getContext("2d");
      c.fillStyle = "#fff"; c.fillRect(0, 0, 900, 560); c.fillStyle = "#123"; c.font = "bold 30px sans-serif";
      c.fillText("SAMPLE PAYSLIP (made up)", 40, 60); c.font = "22px sans-serif";
      ["Employee: A. Example", "PAN: ABCDE1234F", "UAN: 100000000001", "Bank account: 0000 1111 2222 3333",
        "Gross pay this month: 1,10,000", "Tax deducted: 9,250", "Net pay: 98,450"].forEach(function (t, i) { c.fillText(t, 40, 120 + i * 56); });
      load(s, 900, 560, "");
    });
    q(".dr-undo").addEventListener("click", function () { boxes.pop(); sync(); });
    q(".dr-clr").addEventListener("click", function () { boxes = []; sync(); });
    q(".dr-reset").addEventListener("click", function () {
      src = null; boxes = []; img.value = ""; nbox.value = "0";
      cv.width = 10; cv.height = 10; wrap.hidden = true; bar.hidden = true; save.disabled = true;
      st.textContent = "Cleared. The photo is gone from this page.";
      ctx.update();
    });
    save.addEventListener("click", function () {
      if (!src) return;
      draw(true);
      cv.toBlob(function (b) {
        if (!b) { st.textContent = "This browser couldn’t make the PNG."; return; }
        var a = document.createElement("a"), d = String(v().wdate || "") || new Date().toISOString().slice(0, 10);
        a.href = URL.createObjectURL(b); a.download = "redacted-" + d + ".png";
        document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
        st.textContent = "Downloaded " + a.download + ". Share that file, not the original photo.";
        draw();
      }, "image/png");
    });
    // Watermark fields redraw the picture as they change.
    ["purpose", "wdate", "tile"].forEach(function (id) {
      var el = document.getElementById(id);
      if (el) { el.addEventListener("input", function () { draw(); }); el.addEventListener("change", function () { draw(); }); }
    });
  }

  TB.calc["document-redactor"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "document-redactor") {
    var bound = false;
    TB.tool({ calc: calc, render: function (r, v, ctx) { if (!bound) { bound = true; setup(ctx); } } });
  }
})();
