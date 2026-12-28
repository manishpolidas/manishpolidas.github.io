"""Budget day: the build side of the BUDGET block in static/tax.js (MAINTAINING.md, "Budget day").

    python3 taxbachat/_src/tests/budget_day.py            the block's checks and the pages' HTML (run by tests/all.py; seconds)
    python3 taxbachat/_src/tests/budget_day.py --build    also a whole trial build with made-up figures (tests/budget_day_fill.txt)
                                                          in a temporary folder, deleted after; several minutes; by hand

The shipped source and pages are only read. The made-up figures never leave memory or the temporary folder."""
import importlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SRC))
import taxjs  # noqa: E402

BLOCK = re.compile(r"  var BUDGET = \{.*?\n  \};\n", re.S)
FILL = (SRC / "tests/budget_day_fill.txt").read_text("utf-8")
SHIPPED = (SRC / "static/tax.js").read_text("utf-8")
EMPTY = re.sub(r'(status|date|source|url): "[^"]*"', r'\1: ""', FILL)
EMPTY = re.sub(r"\b(slabs|std|rebateUpto|rebateMax|oldSlabs|surcharge|cess|special|limits): .*?(,?)\n", r"\1: null\2\n", EMPTY)
bad = []


def check(ok, msg):
    if not ok:
        bad.append(msg)


def read(block, d):
    """taxjs.next_year() on a tax.js holding this block: the dict, None, or the error text."""
    f = Path(d) / "tax.js"
    assert len(BLOCK.findall(SHIPPED)) == 1, "static/tax.js needs one BUDGET block"
    f.write_text(BLOCK.sub(lambda m: block, SHIPPED), "utf-8")
    taxjs.TAX_JS, taxjs._next = f, 0
    try:
        return taxjs.next_year()
    except RuntimeError as e:
        return str(e)


def forms(NY):
    base = f'<select id="year"><option value="2026-27" selected>2026-27</option><option value="2025-26">2025-26</option></select>'
    import build
    return base, NY.with_year(base), NY.section(build.UI)


def quick():
    keep = taxjs.TAX_JS, taxjs._next
    NY = importlib.import_module("tools._next_year")
    with tempfile.TemporaryDirectory() as d:
        check(read(EMPTY, d) is None, "an empty block must give None")
        base, f, s = forms(NY)
        check(f == base and s == [] and NY.strip_text("A. Rates for x.") == "", "an empty block must leave the form, sections and strip alone")
        n = read(FILL, d)
        check(isinstance(n, dict), f"the filled block is refused: {n}")
        if isinstance(n, dict):
            base, f, s = forms(NY)
            check('<option lang="en-IN" value="2027-28">2027-28 (proposed)</option><option value="2026-27" selected>' in f, "option or default: " + f)
            h = "".join(a + b for a, b in s)
            for want in ("Proposed, not law.", "1 February 2027", "7% ₹5 lakh to ₹10 lakh", "33% above ₹10 lakh", "₹90,000", "11% above ₹60 lakh", "<td>5%</td>", "<td>22%</td>"):
                check(want in h, f"section: no {want!r}")
            check("2027-28 rates are in these places only" in NY.strip_text("A. Rates for x."), "season strip wording")
        e = read(FILL.replace('"proposed"', '"enacted"'), d)
        check(isinstance(e, dict), f"enacted refused: {e}")
        if isinstance(e, dict):
            _, f, s = forms(NY)
            check("proposed" not in f.lower() + "".join(a + b for a, b in s).lower(), "enacted pages still say proposed")
        for a, b, say in (("cess: 0.05", "cess: null", "cess is empty"), ("cess: 0.05", "cess: 5", "cess: a fraction"), ('status: "proposed"', 'status: ""', "status is empty"),
                          ('status: "proposed"', 'status: "passed"', "use proposed or enacted"), ("[Infinity, 0.33]", "[20e5, 0.33]", "last must be Infinity"),
                          ("[10e5, 0.07]", "[10e5, 7]", "fraction below 1"), ('"2027-28"', '"2028-29"', "not the year after"), ("2027-02-01", "1 Feb", "YYYY-MM-DD"),
                          ("c80: 160000", "enpsNew: 0.2", "limits:"), ("stcg111a: 0.22", "stcg: 0.22", "special:"), ("std: 90000", 'std: "90,000"', "std: a number"),
                          ("https://www.indiabudget.gov.in/", "https://example.com/", ".gov.in")):
            assert a in FILL, a
            r = read(FILL.replace(a, b), d)
            check(isinstance(r, str) and say in r, f"{b!r} should stop the build ({say}); got {r if isinstance(r, str) else 'no error'}")
    taxjs.TAX_JS, taxjs._next = keep
    try:
        now = taxjs.next_year()   # the shipped block itself
    except RuntimeError as e:
        now = None
        bad.append(str(e))
    check(not now or now["raw"]["source"] != "Made-up Bill for tests", "static/tax.js holds the made-up test figures")
    return now


def trial():
    """The whole site built from a copy of _src holding the made-up figures, then the tests a Budget day needs."""
    with tempfile.TemporaryDirectory(prefix="tb-budget-") as d:
        src = Path(d) / "taxbachat" / "_src"
        shutil.copytree(SRC, src, ignore=shutil.ignore_patterns("__pycache__", ".last_run.txt"))
        (src / "static/tax.js").write_text(BLOCK.sub(lambda m: FILL, SHIPPED), "utf-8")
        shutil.copy2(SRC.parent.parent / "robots.txt", Path(d) / "robots.txt")  # validate.py reads it at the site root
        env = {k: v for k, v in os.environ.items() if k != "TB_OUT"}
        # The made-up check above must not run on the copy, so --build runs the browser test and the site checks only.
        for cmd in (["python3", "build.py"], ["node", "tests/budget_day.js"], ["python3", "validate.py"], ["python3", "tests/page_figures.py"],
                    ["python3", "tests/links.py"], ["python3", "tests/seo_new.py"], ["node", "tests/run.js", "slab"], ["node", "tests/run.js", "income_tax"],
                    ["node", "tests/run.js", "what_changed"], ["node", "tests/hindi.js"]):
            r = subprocess.run(cmd, cwd=src, env=env, capture_output=True, text=True)
            out = (r.stdout + r.stderr).strip().splitlines()
            print(("ok   " if r.returncode == 0 else "FAIL ") + " ".join(cmd) + ": " + (out[-1] if out else ""), flush=True)
            if r.returncode:
                bad.append("trial build: " + " ".join(cmd) + "\n    " + "\n    ".join(out[-25:]))
                if cmd[1] == "build.py":
                    return


now = quick()
if "--build" in sys.argv:
    trial()
print(f"budget_day.py: {'FAIL' if bad else 'ok'} (BUDGET block {now['next']['label'] + ' filled' if now else 'empty'})")
for b in bad:
    print("  " + b)
sys.exit(1 if bad else 0)
