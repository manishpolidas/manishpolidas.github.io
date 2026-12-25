// Odd input in every numeric field of every Hindi calculator page: tests/i18n_fuzz.js --lang hi (the generic test
// every language uses), kept under this name. Known gaps: tests/hindi_fuzz_known.json (keys slug|field|value|check)
// or tests/i18n_known/hi.json (keys fuzz|slug|field|value|check).
//   node taxbachat/_src/tests/hindi_fuzz.js [slug ...] [--list]      (build first)
const { spawnSync } = require("child_process");
const r = spawnSync(process.execPath, [require.resolve("./i18n_fuzz.js"), "--lang", "hi", ...process.argv.slice(2)], { stdio: "inherit" });
process.exit(r.status == null ? 1 : r.status);
