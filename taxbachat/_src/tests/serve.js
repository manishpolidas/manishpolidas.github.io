// Serves the repository root on a free port, so pages load at /taxbachat/... as they do on GitHub Pages.
const http = require("http"), fs = require("fs"), path = require("path");
require("./clock");   // pins the date when TB_TODAY is set
const ROOT = path.resolve(__dirname, "../../..");
const TYPES = {
  ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css",
  ".json": "application/json", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".md": "text/markdown; charset=utf-8",
  ".txt": "text/plain; charset=utf-8", ".xml": "application/xml", ".ics": "text/calendar", ".csv": "text/csv",
  ".png": "image/png", ".pdf": "application/pdf"
};
module.exports = function serve() {
  return new Promise((done) => {
    const srv = http.createServer((req, res) => {
      const p = decodeURIComponent(new URL(req.url, "http://x").pathname);
      let f = path.join(ROOT, p);
      if (!f.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
      if (p.endsWith("/")) f = path.join(f, "index.html");
      fs.readFile(f, (err, buf) => {
        if (err) { res.writeHead(404); return res.end("not found"); }
        res.writeHead(200, { "content-type": TYPES[path.extname(f)] || "application/octet-stream" });
        res.end(buf);
      });
    });
    srv.listen(0, "127.0.0.1", () => done({ srv, base: "http://127.0.0.1:" + srv.address().port + "/taxbachat/" }));
  });
};
