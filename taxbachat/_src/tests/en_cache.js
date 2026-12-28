// Shared English readings for the language tests (lang_*.js). Each of them opens the same English page with the same
// inputs; when TB_EN_CACHE names a folder, the first test to read one saves it there and the others reuse it.
// The key holds the test's own reading code, so tests that read the page differently never share. Off by default.
// Empty the folder after every build.
const fs = require("fs"), path = require("path"), crypto = require("crypto");
module.exports = function (file) {
  const dir = process.env.TB_EN_CACHE;
  const code = (fs.readFileSync(file, "utf8").match(/res\[k\] = await p\.evaluate\([\s\S]*?\n {8}\}\);/) || [file])[0];
  const at = (slug, q) => path.join(dir, crypto.createHash("sha1").update(code + "\n" + slug + "\n" + q).digest("hex") + ".json");
  return {
    get(slug, q) { try { return dir ? JSON.parse(fs.readFileSync(at(slug, q), "utf8")) : null; } catch (e) { return null; } },
    // No page errors and a filled result only: a page that was still loading is read again.
    put(slug, q, v) { if (!dir || v.errs.length || !v.text.trim()) return; const f = at(slug, q); fs.writeFileSync(f + "." + process.pid, JSON.stringify(v)); fs.renameSync(f + "." + process.pid, f); },
  };
};
