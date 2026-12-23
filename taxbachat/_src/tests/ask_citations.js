// Every Ask answer that cites an Income-tax Act, 1961 section also gives its number in the Income-tax Act, 2025.
//   node taxbachat/_src/tests/ask_citations.js [-v]      (no build needed: reads tools/assistant.py with python3)
// An old-Act citation is a section number with a capital letter in it (80C, 87A, 44ADA, 80CCD(1B), 10(13A), 194-IA),
// a 1961 number with brackets that no break uses as a 2025 number (24(b), 56(2)(x), 139(5): the breaks' old/new fields in
// data/*.py), or "section 54" / "section 64". For each distinct one in an answer, at least one mention must be paired
// with the new number, in any of the site's styles:
//   section 123 (old 80C)       80C, now 123       80C (now section 123)       section 77, the old 50B
//   sections 82 and 85 (old 54 and 54EC)       80C is section 123, 80D is 126
// Later mentions of the same section in that answer may be bare. Not citations: form names (Form 26AS, Forms 15G and
// 15H, and FORM_NAMES below wherever they appear), rule numbers ("Rule 2A") and foreign plans ("401(k)").
// A new number comes from the break's `new` field (the section finder, sections/) and is confirmed in the Gazette
// text of the 2025 Act before it is used. Fix a failure in tools/assistant.py; there is no allowlist for sections.
const path = require("path");
const { execFileSync } = require("child_process");

const SRC = path.join(__dirname, "..");
// Form and plan names that look like 1961 section numbers. Keep to names, never a section.
const FORM_NAMES = new Set(["15G", "15H", "26AS", "26QB", "26QC", "12BB", "16A", "10E", "10BA", "10BE", "10IEA", "24Q", "26Q", "27Q", "401(k)"]);
const TOK = "\\d{1,3}(?:[A-Z]{1,5}|-[A-Z]{1,4})?(?:\\([0-9a-zA-Z]{1,5}\\))*";
const SEP = "(?:\\s*,\\s*|\\s+and\\s+|\\s+or\\s+|\\s+to\\s+)";
const reTok = new RegExp("(?<![\\w₹.,/-])(" + TOK + ")(?![\\w%])", "g");
// "old 54, 54B and" / "the old " / "(old " just before the token
const reBefore = new RegExp("\\bold (?:section )?(?:" + TOK + SEP + ")*$");
// ", now 123", " (now section 85)", " and 80D, now sections", " is section 123", " is 126"
const reAfter = new RegExp("^(?:" + SEP + "(?:section )?" + TOK + ")*\\s*[,(;:]?\\s*(?:now\\b|is (?:now )?(?:section )?\\d)");
const reForm = new RegExp("\\b(?:Forms?|Rules?|Rule|ITR|Schedule|Sch\\.) (?:" + TOK + SEP + ")*$", "i");

const data = JSON.parse(execFileSync("python3", ["-c",
  "import json,sys,re; sys.path.insert(0,'.'); import importlib\n" +
  "import tools.assistant as A\n" +
  "O=set(); N=set()\n" +
  "for m in ['basics','business','extra','health_family','home_invest','more','salary','savings']:\n" +
  "    for b in importlib.import_module('data.'+m).B:\n" +
  "        O.update(x.strip() for x in re.split(r',\\s*', b.get('old') or ''))\n" +
  "        N.update(x.strip() for x in re.split(r',\\s*', b.get('new') or ''))\n" +
  "print(json.dumps(dict(qa=[dict(id=q['id'], a=q['a']) for q in A._QA], old=sorted(O-N))))"], { cwd: SRC, encoding: "utf8", maxBuffer: 64 << 20 }));
const OLD_BRACKET = new Set(data.old.filter((s) => /\(/.test(s) && /^\d/.test(s)));

function isOld(tok, before) {
  if (FORM_NAMES.has(tok) || reForm.test(before)) return false;
  const base = tok.replace(/\(.*$/, "");
  if (/[A-Z]/.test(tok.replace(/^\d+/, "").replace(/\((?:[ivx]+|[a-z])\)/g, ""))) return true;   // 80C, 10(13A), 194-IA
  if (OLD_BRACKET.has(tok)) return true;                                                       // 24(b), 56(2)(x)
  return /\bsections? $/i.test(before) && (base === "54" || base === "64") && tok === base;
}

const verbose = process.argv.includes("-v");
let fails = 0, cites = 0;
data.qa.forEach((q) => {
  const a = q.a, seen = new Map();   // token -> paired at least once
  for (const m of a.matchAll(reTok)) {
    const tok = m[1], before = a.slice(Math.max(0, m.index - 60), m.index), after = a.slice(m.index + tok.length, m.index + tok.length + 60);
    if (!isOld(tok, before)) continue;
    const paired = reBefore.test(before) || reAfter.test(after);
    seen.set(tok, (seen.get(tok) || false) || paired);
  }
  for (const [tok, ok] of seen) {
    cites++;
    if (!ok) { fails++; console.log("FAIL " + q.id + ": cites " + tok + " (1961 Act) without its 2025 number; write it as “section N (old " + tok + ")”"); }
    else if (verbose) console.log("  ok  " + q.id + ": " + tok);
  }
});
console.log(`ask citations: ${data.qa.length} answers, ${cites} old-Act sections cited, ${fails} without the 2025 number`);
process.exit(fails ? 1 : 0);
