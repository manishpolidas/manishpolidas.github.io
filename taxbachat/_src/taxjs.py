"""The Budget figures, read from static/tax.js at build time, so Python never keeps its own copy.

static/tax.js is the one source of the slabs, the rebate and the limits a Budget can change (TB.tax.L, slabsFor,
rebateFor, SPECIAL). Python cannot import it, so this runs it once under node and hands the figures to tools/*.py
and data/*.py:

    import taxjs
    F = taxjs.F            # read on first use, once per build
    F.L["c80"]             # TB.tax.L, e.g. 150000
    F.rebate_upto          # rebateFor(config.TAX_YEAR).upto, 1200000: the new-regime rebate limit (taxable income)
    F.rebate_max           # rebateFor(config.TAX_YEAR).max, 60000
    F.nil_salary           # rebate_upto + L.stdNew, 1275000: the largest salary with nil tax in the new regime
    F.relief_end           # about the salary where marginal relief on the rebate runs out (1345588 for 2026-27)
    F.slabs                # new-regime slabs for config.TAX_YEAR: [(from, to or None, rate), ...]
    F.special["ltcg112a"]  # TB.tax.SPECIAL rates by key, e.g. 0.125
    F.top_rate             # top new-regime slab plus cess, 0.312: must equal config.TOP_RATE
    F.old_rebate           # old-regime rebate, 12500: TB.tax.L.rebateOldMax (on taxable income up to L.rebateOld)
    rupees(F.rebate_upto)  # '₹12 lakh': a figure as the pages write it
    cii()                  # [("2001-02", 100), ..., ("2026-27", 384)]: the Cost Inflation Index from static/t/cii.js

The build needs node already (tools/salary_pages.py runs the engine), and fails loudly here if it is missing or
tax.js does not run. Change tax.js at a Budget, rebuild, and every page that reads these follows.
"""
import json
import re
import shutil
import subprocess
from pathlib import Path

import config as C

SRC = Path(__file__).resolve().parent
TAX_JS = SRC / "static" / "tax.js"

NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const T = ctx.window.TB.tax, Y = process.env.YEAR, r = T.rebateFor(Y), L = T.L, sp = {};
T.SPECIAL.forEach(function (s) { sp[s.key] = s.rate; });
// The salary where marginal relief on the rebate runs out: the first with no rebate above the rebate limit.
const reb = function (s) { return T.compute({ salary: s, regime: "new", year: Y, age: 30 }).rebate; };
let lo = r.upto + L.stdNew, hi = lo + 1e6;
while (hi - lo > 1) { const m = Math.floor((lo + hi) / 2); if (reb(m) > 0) lo = m; else hi = m; }
console.log(JSON.stringify({ year: T.YEAR, L: L, rebate: r, special: sp, reliefEnd: hi,
  slabs: T.slabsFor("new", 30, true, Y).map(function (b) { return [b.from, b.to === Infinity ? null : b.to, b.rate]; }) }));
"""


class Figures:
    def __init__(self, d):
        if d["year"] != C.TAX_YEAR:
            raise RuntimeError(f"taxjs: static/tax.js YEAR {d['year']} is not config.TAX_YEAR {C.TAX_YEAR}")
        self.year = d["year"]
        self.L = d["L"]
        self.rebate_upto = d["rebate"]["upto"]
        self.rebate_max = d["rebate"]["max"]
        self.nil_salary = self.rebate_upto + self.L["stdNew"]
        self.relief_end = d["reliefEnd"]
        self.slabs = [tuple(s) for s in d["slabs"]]
        self.special = d["special"]
        # config.TOP_RATE (the rate a break's "up to" is worked at) is the top slab plus cess; my-core.js and
        # nri-acct.js work it out from tax.js the same way, so the two must agree.
        self.top_rate = round(self.slabs[-1][2] * (1 + self.L["cess"]), 6)
        if self.top_rate != C.TOP_RATE:
            raise RuntimeError(f"taxjs: config.TOP_RATE {C.TOP_RATE} is not the top slab plus cess in static/tax.js, "
                               f"{self.top_rate}: update config.TOP_RATE and the upto of the breaks in data/*.py")
        self.old_rebate = self.L["rebateOldMax"]


def read():
    node = shutil.which("node")
    if not node:
        raise RuntimeError("taxjs: node is required at build time (the Budget figures come from static/tax.js) but was not found")
    env = {"PATH": "", "TAX_JS": str(TAX_JS), "YEAR": C.TAX_YEAR}
    r = subprocess.run([node, "-e", NODE], env=env, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError("taxjs: node failed running static/tax.js:\n" + r.stderr)
    return Figures(json.loads(r.stdout))


CII_JS = SRC / "static" / "t" / "cii.js"
CII_NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: {} }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.CII_JS, "utf8"), ctx);
console.log(JSON.stringify({ cii: ctx.window.TB.CII, latest: ctx.window.TB.CII_LATEST }));
"""
_cii = None


def cii():
    """The Cost Inflation Index from static/t/cii.js, the one copy the pages' scripts also load, as
    [("2001-02", 100), ..., (latest, index)], every year from 2001-02 with none missing. Read once per build."""
    global _cii
    if _cii is None:
        node = shutil.which("node")
        if not node:
            raise RuntimeError("taxjs: node is required at build time (the CII comes from static/t/cii.js) but was not found")
        r = subprocess.run([node, "-e", CII_NODE], env={"PATH": "", "CII_JS": str(CII_JS)},
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            raise RuntimeError("taxjs: node failed running static/t/cii.js:\n" + r.stderr)
        d = json.loads(r.stdout)
        years = sorted(int(y) for y in d["cii"])
        if years[0] != 2001 or years != list(range(2001, d["latest"] + 1)):
            raise RuntimeError(f"taxjs: static/t/cii.js should run 2001 to CII_LATEST {d['latest']} with no gaps: {years}")
        _cii = [(f"{y}-{str(y + 1)[2:]}", int(d["cii"][str(y)])) for y in years]
    return list(_cii)


def rupees(n):
    """A figure as prose: "₹12 lakh", "₹12.75 lakh", "₹60,000" (as build.py lakh() and inr() write them)."""
    if n >= 1e7:
        return f"₹{n / 1e7:g} crore"
    if n >= 1e5:
        return f"₹{n / 1e5:g} lakh"
    return f"₹{n:,}"


class _Lazy:
    """F: the figures, read on first attribute access (so importing this costs nothing until a figure is used)."""
    _f = None

    def __getattr__(self, k):
        if _Lazy._f is None:
            _Lazy._f = read()
        return getattr(_Lazy._f, k)


F = _Lazy()


# --- add-only block (R62 page_figures): every tax year tax.js holds, for the pages that compare years ---
YEARS_NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const T = ctx.window.TB.tax, out = {}, sl = function (a) { return a.map(function (b) { return [b.from, b.to === Infinity ? null : b.to, b.rate]; }); };
T.YEARS.forEach(function (y) { out[y] = { slabs: sl(T.slabsFor("new", 30, true, y)), std: T.stdFor(y), rebate: T.rebateFor(y) }; });
console.log(JSON.stringify({ years: out, old: { 0: sl(T.slabsFor("old", 30, true, T.YEAR)), 60: sl(T.slabsFor("old", 60, true, T.YEAR)),
  80: sl(T.slabsFor("old", 80, true, T.YEAR)) } }));
"""
_years = None


def years():
    """{"years": {"2023-24": {"slabs": [(from, to or None, rate), ...], "std": 50000, "rebate": {"upto", "max"}}, ...},
    "old": {"0"|"60"|"80": old-regime slabs by age}}: every tax year static/tax.js holds (oldest first), and the old
    regime, for the pages that set the years side by side (tools/tax_calendar.py, tools/core.py). Read once per build."""
    global _years
    if _years is None:
        node = shutil.which("node")
        if not node:
            raise RuntimeError("taxjs: node is required at build time (the slabs come from static/tax.js) but was not found")
        r = subprocess.run([node, "-e", YEARS_NODE], env={"PATH": "", "TAX_JS": str(TAX_JS)},
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            raise RuntimeError("taxjs: node failed running static/tax.js:\n" + r.stderr)
        d = json.loads(r.stdout)
        for y in d["years"].values():
            y["slabs"] = [tuple(s) for s in y["slabs"]]
        d["old"] = {k: [tuple(s) for s in v] for k, v in d["old"].items()}
        _years = d
    return _years
# --- end page_figures block ---


# ---- BEGIN budget-day: next year's figures, from the BUDGET block of static/tax.js (MAINTAINING.md, "Budget day")
NEXT_NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const T = ctx.window.TB.tax, B = T.BUDGET, Y = T.YEAR;
const fig = function (k) {
  const sl = function (r, a) { return T.slabsFor(r, a, true, k).map(function (b) { return [b.from, b.to === Infinity ? null : b.to, b.rate]; }); };
  return { slabs: sl("new", 30), old: { 0: sl("old", 30), 60: sl("old", 60), 80: sl("old", 80) }, std: T.stdFor(k), rebate: T.rebateFor(k), L: T.limitsFor(k) };
};
const last = function (a) { return Array.isArray(a) && a.length ? a[a.length - 1][0] === Infinity : null; };
console.log(JSON.stringify({ raw: B, keys: Object.keys(T.L), special: T.SPECIAL,
  open: { slabs: last(B.slabs), old: B.oldSlabs && typeof B.oldSlabs === "object" ? ["0", "60", "80"].map(function (a) { return last(B.oldSlabs[a]); }) : null },
  next: T.NEXT, now: fig(Y), then: T.NEXT ? fig("next") : null }));
"""
# TB.tax.L keys the three pages read for next year. Any other limit needs its page looked at (MAINTAINING.md).
NEXT_LIMITS = {"stdOld", "c80", "nps1b", "d80", "d80Senior", "home24b", "hpLoss", "ltcgExempt", "tta", "ttb", "rebateOld", "rebateOldMax"}
_next = 0


def next_problems(d):
    """What is wrong with the BUDGET block, as sentences; [] when it is empty, or filled and usable."""
    B, out = d["raw"], []
    facts = [k for k in B if k not in ("year", "status")]
    filled = [k for k in facts if B[k] not in (None, "")]
    if B["status"] == "":
        return [f"{', '.join(filled)} filled, but status is empty: set it to proposed or enacted"] if filled else []
    if B["status"] not in ("proposed", "enacted"):
        return [f"status is {B['status']!r}: use proposed or enacted"]
    a = int(C.TAX_YEAR[:4]) + 1
    if B["year"] != f"{a}-{(a + 1) % 100:02d}":
        out.append(f"year {B['year']} is not the year after {C.TAX_YEAR}")
    out += [f"{k} is empty: every figure is needed (\"same\" if it did not change)" for k in facts if k not in filled]
    if out:
        return out
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", str(B["date"])):
        out.append("date must be YYYY-MM-DD")
    if not re.match(r"https://([\w-]+\.)*gov\.in/", str(B["url"])):
        out.append("url must be an https page on a .gov.in site")
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    rate = lambda x: num(x) and 0 <= x < 1

    def bands(name, s, open_top):
        if not (isinstance(s, list) and s and all(isinstance(b, list) and len(b) == 2 and rate(b[1]) for b in s)):
            out.append(f"{name}: write [[end, rate], ...] with each rate a fraction below 1 (0.05, not 5)")
        elif not open_top or any(not num(b[0]) for b in s[:-1]) or [b[0] for b in s[:-1]] != sorted({b[0] for b in s[:-1]}):
            out.append(f"{name}: ends must rise, and the last must be Infinity")

    if B["slabs"] != "same":
        bands("slabs", B["slabs"], d["open"]["slabs"])
    if B["oldSlabs"] != "same":
        if not (isinstance(B["oldSlabs"], dict) and set(B["oldSlabs"]) == {"0", "60", "80"}):
            out.append('oldSlabs: give all three ages, { 0: ..., 60: ..., 80: ... }, or "same"')
        else:
            for age, top in zip(("0", "60", "80"), d["open"]["old"]):
                bands(f"oldSlabs {age}", B["oldSlabs"][age], top)
    for k in ("std", "rebateUpto", "rebateMax"):
        if B[k] != "same" and not (num(B[k]) and B[k] >= 0):
            out.append(f"{k}: a number of rupees, or \"same\"")
    if B["cess"] != "same" and not rate(B["cess"]):
        out.append("cess: a fraction (0.04, not 4), or \"same\"")
    S = B["surcharge"]
    if S != "same":
        ok = isinstance(S, dict) and set(S) == {"new", "old", "cap"} and rate(S["cap"]) and all(
            isinstance(S[r], list) and all(isinstance(x, list) and len(x) == 2 and num(x[0]) and rate(x[1]) for x in S[r])
            and [x[0] for x in S[r]] == sorted({x[0] for x in S[r]}) for r in ("new", "old"))
        if not ok:
            out.append('surcharge: { "new": [[income over, rate], ...], old: [...], cap: rate }, lines rising, or "same"')
    sp = {s["key"] for s in d["special"]}
    if B["special"] != "same" and not (isinstance(B["special"], dict) and set(B["special"]) <= sp and all(map(rate, B["special"].values()))):
        out.append(f"special: rates (fractions) by key, one of {', '.join(sorted(sp))}, or \"same\"")
    if B["limits"] != "same" and not (isinstance(B["limits"], dict) and set(B["limits"]) <= NEXT_LIMITS and all(map(num, B["limits"].values()))):
        out.append(f"limits: rupees by key, one of {', '.join(sorted(NEXT_LIMITS))}, or \"same\"")
    return out


def next_year():
    """None while the BUDGET block is empty; else {"raw": the block, "next": TB.tax.NEXT, "now", "then": figures of this
    and next year}. Stops the build when the block is half filled or mistyped. Read once per build."""
    global _next
    if _next == 0:
        node = shutil.which("node")
        if not node:
            raise RuntimeError("taxjs: node is required at build time but was not found")
        r = subprocess.run([node, "-e", NEXT_NODE], env={"PATH": "", "TAX_JS": str(TAX_JS)}, capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            raise RuntimeError("taxjs: node failed reading the BUDGET block of static/tax.js:\n" + r.stderr)
        d = json.loads(r.stdout)
        bad = next_problems(d)
        if bad:
            raise RuntimeError("static/tax.js BUDGET block:\n  - " + "\n  - ".join(bad))
        _next = d if d["next"] else None
        if _next:
            t = d["then"]
            tax = sum((min(hi or 1e18, t["rebate"]["upto"]) - lo) * r for lo, hi, r in t["slabs"] if lo < t["rebate"]["upto"])
            if t["rebate"]["max"] < tax:
                print(f"Warning: BUDGET block: rebateMax {t['rebate']['max']} is below the slab tax {tax:.0f} at rebateUpto: read both again")
    return _next
# ---- END budget-day
