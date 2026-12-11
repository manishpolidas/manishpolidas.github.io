/* Salary slip decoder: getting text out of a file, all on this device.
   TB.sd.pdfText(bytes, password)      PDF with text -> Promise<{text, pages}>  (pdf.js, the copy this site already vendors)
   TB.sd.loadOcr(onProgress)           loads Tesseract.js from our own vendor/tesseract folder, only when called
   TB.sd.ocr(source, onProgress)       image (File, Blob, canvas or data URL) -> Promise<text>
   TB.sd.ocrPdf(bytes, password, onProgress)   scanned PDF: draws up to 3 pages and reads each
   TB.sd.ocrStop()                     ends the worker
   Nothing is uploaded: workerPath, corePath and langPath all point at files served by this site. */
(function () {
  var TB = (window.TB = window.TB || {});
  var SD = (TB.sd = TB.sd || {});
  var SRC = (document.currentScript && document.currentScript.src) || "";
  var BASE = SRC ? SRC.replace(/t\/sd-ocr\.js.*$/, "") : "/taxbachat/assets/";
  SD.BASE = BASE;
  var abs = function (p) { return new URL(p, location.href).href; };

  /* ---------- PDF with text, and PDF pages as pictures ---------- */
  var lib = null;
  function loadPdfJs() {
    if (!lib) lib = import(BASE + "vendor/pdfjs/pdf.min.mjs").then(function (m) {
      m.GlobalWorkerOptions.workerSrc = BASE + "vendor/pdfjs/pdf.worker.min.mjs";
      return m;
    });
    return lib;
  }
  function openPdf(bytes, password) {
    return loadPdfJs().then(function (pdfjs) {
      return pdfjs.getDocument({ data: bytes, password: password || undefined, isEvalSupported: false, disableFontFace: true, verbosity: 0 }).promise;
    });
  }
  SD.pdfText = function (bytes, password) {
    return openPdf(bytes, password).then(function (doc) {
      var n = Math.min(doc.numPages, 10), out = [], chain = Promise.resolve();
      for (var p = 1; p <= n; p++) (function (p) {
        chain = chain.then(function () { return doc.getPage(p); }).then(function (pg) { return pg.getTextContent(); })
          .then(function (c) { out.push(TB.doc.linesFromItems(c.items || (c.content && c.content.items) || []).join("\n")); });
      })(p);
      return chain.then(function () { try { doc.destroy(); } catch (e) {} return { text: out.join("\n"), pages: n, total: doc.numPages }; });
    });
  };
  function pdfPages(bytes, password, max) {
    return openPdf(bytes, password).then(function (doc) {
      var n = Math.min(doc.numPages, max || 3), out = [], chain = Promise.resolve();
      for (var p = 1; p <= n; p++) (function (p) {
        chain = chain.then(function () { return doc.getPage(p); }).then(function (pg) {
          var vp = pg.getViewport({ scale: 2.2 }), cv = document.createElement("canvas");
          cv.width = Math.ceil(vp.width); cv.height = Math.ceil(vp.height);
          var ctx = cv.getContext("2d");
          ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, cv.width, cv.height);
          return pg.render({ canvasContext: ctx, canvas: cv, viewport: vp }).promise.then(function () { out.push(cv); });
        });
      })(p);
      return chain.then(function () { try { doc.destroy(); } catch (e) {} return out; });
    });
  }

  /* ---------- Tesseract.js, from our own files, only on request ---------- */
  var worker = null, loading = null, onProg = null, recCb = null;
  var ROOT = function () { return abs(BASE + "vendor/tesseract/"); };

  function loadScript(src) {
    return new Promise(function (ok, bad) {
      if (window.Tesseract) return ok();
      var s = document.createElement("script");
      s.src = src; s.async = true;
      s.onload = function () { window.Tesseract ? ok() : bad(new Error("The reader did not start.")); };
      s.onerror = function () { bad(new Error("The reader file did not load.")); };
      document.head.appendChild(s);
    });
  }

  SD.loadOcr = function (progress) {
    onProg = progress || null;
    if (worker) { if (onProg) onProg("ready", 1); return Promise.resolve(worker); }
    if (loading) return loading;
    var root = ROOT();
    var say = function (st, f) { if (onProg) onProg(st, f); };
    say("Loading the reader", 0.02);
    loading = loadScript(root + "tesseract.min.js").then(function () {
      say("Loading the reader", 0.1);
      var stage = { "loading tesseract core": [0.1, 0.45], "initializing tesseract": [0.45, 0.55], "loading language traineddata": [0.55, 0.9], "initializing api": [0.9, 1] };
      return window.Tesseract.createWorker("eng", 1, {
        workerPath: root + "worker.min.js",
        corePath: root + "core",
        langPath: root + "lang",
        workerBlobURL: false,
        cacheMethod: "none",
        logger: function (m) {
          var s = stage[m.status];
          if (s && onProg) onProg("Loading the reader", s[0] + (s[1] - s[0]) * (m.progress || 0));
          if (m.status === "recognizing text" && recCb) recCb(m.progress || 0);
        }
      });
    }).then(function (w) {
      worker = w; loading = null; say("ready", 1);
      return w;
    }, function (e) { loading = null; throw e; });
    return loading;
  };

  SD.MAXIMG = 20 * 1024 * 1024;
  SD.ocr = function (source, progress) {
    if (source && source.size > SD.MAXIMG) return Promise.reject(new Error("That picture is over 20 MB, which is too large to read here."));
    onProg = progress || onProg;
    recCb = function (f) { if (progress) progress("Reading the text", f); };
    return SD.loadOcr(onProg).then(function (w) {
      return w.recognize(source, { rotateAuto: false }, { text: true });
    }).then(function (r) { return (r && r.data && r.data.text) || ""; });
  };

  SD.ocrPdf = function (bytes, password, progress) {
    return pdfPages(bytes, password, 3).then(function (pages) {
      var out = [], chain = Promise.resolve();
      pages.forEach(function (cv, i) {
        chain = chain.then(function () { return SD.ocr(cv, function (st, f) { if (progress) progress("Reading page " + (i + 1) + " of " + pages.length, (i + (st === "Reading the text" ? f : 0)) / pages.length); }); })
          .then(function (t) { out.push(t); });
      });
      return chain.then(function () { return out.join("\n"); });
    });
  };

  SD.ocrStop = function () {
    var w = worker; worker = null; loading = null;
    if (w) try { return w.terminate(); } catch (e) {}
    return Promise.resolve();
  };
})();
