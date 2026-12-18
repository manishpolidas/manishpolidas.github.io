"""Budget figures live in one place; copies typed out in code elsewhere are listed, with a reason, or the test fails.

    python3 taxbachat/_src/tests/config_literals.py           (run by tests/all.py; needs node, not a build)
    python3 taxbachat/_src/tests/config_literals.py --list    every hit, file:line, literal and figure, then the result
    python3 taxbachat/_src/tests/config_literals.py --draft   print a whitelist for the current tree (to merge by hand)

The single sources, read here rather than typed out again:
  - static/tax.js: TB.tax.L (standard deductions, 80C, 80CCD(1B), 80D, 80TTB, LTCG exemption, rebate limits), the
    new-regime slabs (TB.tax.slabsFor) and rebate (TB.tax.rebateFor) for config.TAX_YEAR, the special rates
    (TB.tax.SPECIAL: 12.5% LTCG, 20% STCG), and the old-regime rebate (the literal in baseTax(), the one figure
    tax.js does not export);
  - config.py: TOP_RATE (30% slab plus cess), the rate a break's saving assumes (build.py fills it in).
  - derived: the nil-tax salary in the new regime, rebate limit plus standard deduction (₹12.75 lakh).
The 1 February Budget can change any of these. The test scans tools/*.py (tools/_hi_ui.py included), data/*.py and
static/**/*.js (not static/tax.js, the source, or static/vendor) for numeric literals equal to one of them, in any
spelling (150000, 15e4, 1.5e5, 1_50_000; a rate as 0.125 or 12.5), skipping comments and numbers that are
prose ("12.5%", "1,50,000", "₹1.5 lakh": in strings, these are text a reader sees). Figures that are common for
other reasons (₹50,000, ₹60,000, ₹5 lakh, ₹20 lakh, 20% as 0.2 or 20) count only on a line whose words point at the
figure (CONTEXT).

Every hit must be in tests/config_literals_ok.json: {"file", "literal" (the value, e.g. "150000"), "figure", "count",
"reason"}, the count being the hits of that value in that file. More hits than listed fails (a new copy); fewer fails
too (lower the count, or drop the entry). A reason starting "FIXME" marks a copy that should read the source: it is
listed as a finding on every run but does not fail. Line numbers are not stored, so edits elsewhere in a file don't
break the list."""
import collections
import glob
import json
import os
import re
import subprocess
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [SRC]
import config as C  # noqa: E402

OK_FILE = os.path.join(SRC, "tests", "config_literals_ok.json")
NODE = r"""
global.window = { TB: {} }; require(process.argv[1]); var T = window.TB.tax, y = process.argv[2];
var slabs = T.slabsFor("new", 30, true, y), r = T.rebateFor(y), sp = {};
T.SPECIAL.forEach(function (s) { sp[s.key] = s.rate; });
console.log(JSON.stringify({ L: T.L, slabs: slabs, rebate: r, special: sp, year: T.YEAR }));
"""
# Ambiguous values: only a hit when the line also matches this (case-insensitive).
CONTEXT = {
    60000: r"rebat|87a|\b156\b|regime",
    50000: r"std|standard|80ccd|1b|nps|80d|senior|parent|medical|health|ttb|deduct|\bded",
    500000: r"rebat|87a|\bold\b|oldR|regime",
    2000000: r"slab|regime|rate",
    0.2: r"stcg|111a|short[- ]term",
    20: r"stcg|111a|short[- ]term",
}


def figures():
    """value -> list of figure names, all read from the sources."""
    tax_js = os.path.join(SRC, "static", "tax.js")
    out = subprocess.run(["node", "-e", NODE, tax_js, C.TAX_YEAR], capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    L = d["L"]
    f = collections.defaultdict(list)

    def add(v, name):
        if v and name not in f[float(v)]:
            f[float(v)].append(name)
    for k in ["stdNew", "stdOld", "c80", "nps1b", "d80", "d80Senior", "ttb", "ltcgExempt", "rebateNew", "rebateOld"]:
        add(L[k], "TB.tax.L." + k)
    add(d["rebate"]["upto"], "rebateFor().upto (new-regime rebate limit)")
    add(d["rebate"]["max"], "rebateFor().max (new-regime rebate)")
    for s in d["slabs"][:-1]:
        add(s["to"], "new-regime slab edge")
    sp = d["special"]
    for k, label in [("ltcg112a", "LTCG rate 112A"), ("ltcg112", "LTCG rate 112"), ("stcg111a", "STCG rate 111A")]:
        add(sp[k], "SPECIAL." + k + " (" + label + ")")
        add(round(sp[k] * 100, 6), "SPECIAL." + k + " as a percent (" + label + ")")
    m = re.search(r"Math\.max\(0, tax - (\d+)\)", open(tax_js, encoding="utf-8").read())
    add(int(m.group(1)), "old-regime rebate (tax.js baseTax)")
    add(C.TOP_RATE, "config.TOP_RATE")
    add(d["rebate"]["upto"] + L["stdNew"], "nil-tax salary, new regime (rebateNew + stdNew)")
    if d["year"] != C.TAX_YEAR:
        sys.exit("tax.js YEAR %s is not config.TAX_YEAR %s" % (d["year"], C.TAX_YEAR))
    return f


def files():
    fs = glob.glob(os.path.join(SRC, "tools", "*.py")) + glob.glob(os.path.join(SRC, "data", "*.py"))
    fs += glob.glob(os.path.join(SRC, "static", "**", "*.js"), recursive=True)
    skip = (os.path.join(SRC, "static", "tax.js"), os.path.join(SRC, "static", "vendor") + os.sep)
    return sorted(p for p in fs if not p.startswith(skip) and p != skip[0])


# A number token: not part of a word, a dotted name, a hex colour, a slug ("nps-extra-50000"), a "1,50,000" or a
# "12.5%", and not next to a quote ("150000" in an example input or a select option: a value a reader types).
NUM = re.compile(r"(?<![\w.$#])(?<!\d,)(?<![a-z]-)(?<!['\"])(\d[\d_]*(?:\.\d+)?(?:[eE][+-]?\d+)?)(?![\w.]|,\d|\s*%|['\"])")
COMMENT = re.compile(r"\s*(//|#|\*|/\*|<!--)")


def code_part(line, py):
    """The line without a trailing comment (// in JS, # in Python), when the marker is outside any string."""
    mark = "#" if py else "//"
    i = line.find(mark)
    while i >= 0:
        before = line[:i]
        if before.count('"') % 2 == 0 and before.count("'") % 2 == 0 and before.count("`") % 2 == 0:
            return before
        i = line.find(mark, i + 1)
    return line


def norm(v):
    return ("%.6f" % v).rstrip("0").rstrip(".")


def scan(fig):
    hits = []
    for path in files():
        rel = os.path.relpath(path, SRC)
        with open(path, encoding="utf-8") as fh:
            for n, line in enumerate(fh, 1):
                if COMMENT.match(line):
                    continue
                for m in NUM.finditer(code_part(line, path.endswith(".py"))):
                    try:
                        v = float(m.group(1).replace("_", ""))
                    except ValueError:
                        continue
                    if v not in fig:
                        continue
                    ctx = CONTEXT.get(v)
                    if ctx and not re.search(ctx, line, re.I):
                        continue
                    hits.append((rel, n, m.group(1), norm(v), " / ".join(fig[v]), line.strip()))
    return hits


def main():
    fig = figures()
    hits = scan(fig)
    found = collections.Counter((h[0], h[3]) for h in hits)
    if "--draft" in sys.argv:
        out = []
        for (f, lit), c in sorted(found.items()):
            fg = next(h[4] for h in hits if h[0] == f and h[3] == lit)
            out.append({"file": f, "literal": lit, "figure": fg, "count": c, "reason": ""})
        print(json.dumps(out, indent=1, ensure_ascii=False))
        return
    with open(OK_FILE, encoding="utf-8") as fh:
        ok = json.load(fh)
    listed, bad = {}, []
    for e in ok:
        key = (e["file"], e["literal"])
        if key in listed:
            bad.append("duplicate whitelist entry %s %s" % key)
        if not e.get("reason", "").strip():
            bad.append("whitelist entry %s %s has no reason" % key)
        listed[key] = e
    if "--list" in sys.argv:
        for h in hits:
            print("%s:%d  %s  = %s  [%s]" % h[:5])
    by = collections.defaultdict(list)
    for h in hits:
        by[(h[0], h[3])].append(h)
    for key, c in sorted(found.items()):
        e = listed.get(key)
        if not e or c > e["count"]:
            bad.append("%s: %d hard-coded %s (%s), %d listed:" % (key[0], c, key[1], by[key][0][4],
                                                                 e["count"] if e else 0))
            bad += ["    %s:%d  %s   %s" % (h[0], h[1], h[2], h[5][:110]) for h in by[key]]
    for key, e in sorted(listed.items()):
        if found.get(key, 0) < e["count"]:
            bad.append("%s %s: listed %d, found %d; lower the count in config_literals_ok.json"
                       % (key[0], key[1], e["count"], found.get(key, 0)))
    fixme = [e for e in ok if e["reason"].upper().startswith("FIXME")]
    print("figures: " + ", ".join("%s=%s" % (norm(v), n[0]) for v, n in sorted(fig.items())))
    print("%d hits in %d file/value pairs; %d listed, %d marked FIXME (stale risk at the next Budget):"
          % (len(hits), len(found), len(ok), len(fixme)))
    for e in fixme:
        print("  FIXME %s  %s x%d  [%s]  %s" % (e["file"], e["literal"], e["count"], e["figure"], e["reason"][6:].strip()))
    if bad:
        print("\nFAIL config_literals:\n  " + "\n  ".join(bad))
        print("Read the figure from TB.tax.L / config.py, or add the copy to tests/config_literals_ok.json with a reason.")
        sys.exit(1)
    print("PASS config_literals")


if __name__ == "__main__":
    main()
