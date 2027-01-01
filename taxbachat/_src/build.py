#!/usr/bin/env python3
"""Build the TaxBachat site into the folder above this one (served at /taxbachat/).

    python3 build.py

Reads config.py and data/*.py, writes every HTML page, the Markdown and JSON
files for agents, and copies static/ into assets/. Everything in taxbachat/
except _src/ is generated, so edit the data or this file, never the output.
"""
import datetime
import hashlib
import html
import importlib
import json
import math
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote, urlencode

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ["TB_OUT"]).resolve() if os.environ.get("TB_OUT") else HERE.parent  # TB_OUT: tests build elsewhere
sys.path.insert(0, str(HERE))
import config as C  # noqa: E402
import icons  # noqa: E402
import seo  # noqa: E402
from tools import _hi_ui as HIU  # noqa: E402
from tools import filing_guide as FG  # noqa: E402
from tools import _next_year as NEXTY  # noqa: E402
from tools import i18n  # noqa: E402
from tools.i18n import site as I18N  # noqa: E402
from tools.i18n import picker as PICK  # noqa: E402
from tools import _botbar as BOTBAR  # noqa: E402
from validate import BREAK_MODULES  # noqa: E402

RESERVED = {"all", "deadlines", "topics", "for", "states", "my-list", "agent", "old-vs-new",
            "sections", "new-for-2026-27", "about", "assets", "salary-simulator", "calculators", "t", "vendor"}
REPO_ISSUES = "https://github.com/manishpolidas/manishpolidas.github.io/issues/new"


def E(s):
    return html.escape(str(s), quote=True)


# ---------------------------------------------------------------- numbers

def ind(n):
    """Indian digit grouping: 1,50,000."""
    n = int(round(n))
    s = str(abs(n))
    if len(s) > 3:
        s = re.sub(r"(\d)(?=(\d\d)+$)", r"\1,", s[:-3]) + "," + s[-3:]
    return ("-" if n < 0 else "") + s


def inr(n, long=False):
    if not long and n >= 1e7:
        return f"₹{round(n / 1e7, 2):g} crore"
    return "₹" + ind(n)


def lakh(n):
    if n >= 1e7:
        return f"₹{n / 1e7:g} crore"
    return f"₹{n / 1e5:g} lakh"


LO, HI = math.log10(300), math.log10(3e7)


def pos(v):
    return (math.log10(max(300, min(3e7, v))) - LO) / (HI - LO)


def natural(s):
    return [(0, int(t), "") if t.isdigit() else (1, 0, t.lower()) for t in re.split(r"(\d+)", s or "~") if t]


# ---------------------------------------------------------------- tax, as calc.js works it

NEW_SLABS = [(4e5, 0), (8e5, .05), (12e5, .1), (16e5, .15), (20e5, .2), (24e5, .25), (math.inf, .3)]


def old_slabs(age):
    if age >= 80:
        return [(5e5, 0), (10e5, .2), (math.inf, .3)]
    return [(3e5 if age >= 60 else 2.5e5, 0), (5e5, .05), (10e5, .2), (math.inf, .3)]


def slab_tax(inc, slabs):
    tax, prev = 0, 0
    for top, r in slabs:
        if inc > prev:
            tax += (min(inc, top) - prev) * r
        prev = top
    return tax


def base_tax(inc, regime, age=0):
    tax = slab_tax(inc, NEW_SLABS if regime == "new" else old_slabs(age))
    if regime == "new":
        tax = 0 if inc <= 12e5 else min(tax, inc - 12e5)
    elif inc <= 5e5:
        tax = max(0, tax - 12500)
    return tax


def s_rate(inc, regime):
    if inc > 5e7 and regime == "old":
        return .37
    if inc > 2e7:
        return .25
    if inc > 1e7:
        return .15
    if inc > 5e6:
        return .1
    return 0


def total_tax(inc, regime, age=0):
    inc = max(0, inc)
    t = base_tax(inc, regime, age) * (1 + s_rate(inc, regime))
    lines = [5e6, 1e7, 2e7] + ([5e7] if regime == "old" else [])
    over = [x for x in lines if inc > x]
    if over:
        th = over[-1]
        t = min(t, base_tax(th, regime, age) * (1 + s_rate(th, regime)) + (inc - th))
    return int(t * 1.04 + 0.5)


def breakeven(salary, age=0):
    """New-regime tax on a salary, and the old-regime deductions beyond the
    standard deduction at which the old regime costs no more (None: never)."""
    new_tax = total_tax(salary - 75000, "new", age)
    fixed = 50000
    if total_tax(salary - fixed, "old", age) <= new_tax:
        return new_tax, 0
    lo, hi = 0.0, float(salary)
    if total_tax(max(0, salary - fixed - hi), "old", age) > new_tax:
        return new_tax, None
    for _ in range(40):
        mid = (lo + hi) / 2
        if total_tax(max(0, salary - fixed - mid), "old", age) > new_tax:
            lo = mid
        else:
            hi = mid
    return new_tax, math.ceil(hi / 100 - 1e-6) * 100


BE_SALARIES = [8e5, 10e5, 12.75e5, 15e5, 20e5, 25e5, 30e5, 50e5]


def be_rows():
    out = []
    for s in BE_SALARIES:
        t, be = breakeven(s)
        out.append(f"<tr><td>{lakh(s)}</td><td class=\"n\">{inr(t) if t else 'Nil'}</td>"
                   f"<td><b>{inr(be) if be and t else '—'}</b></td></tr>")   # nil new-regime tax: the old can only tie
    return "".join(out)


# ---------------------------------------------------------------- data

def load():
    items = []
    for m in BREAK_MODULES:
        if (HERE / "data" / f"{m}.py").exists():
            items += importlib.import_module(f"data.{m}").B
    S = importlib.import_module("data.states").S if (HERE / "data" / "states.py").exists() else {}
    M = importlib.import_module("data.myths").M if (HERE / "data" / "myths.py").exists() else []
    return items, S, M


RAW, S, MYTHS = load()


def curly(x):
    """Typographic apostrophes in everything a reader sees."""
    if isinstance(x, str):
        return re.sub(r"(?<=\w)'|'(?=\w)", "’", x)
    if isinstance(x, list):
        return [curly(v) for v in x]
    if isinstance(x, tuple):
        return tuple(curly(v) for v in x)
    if isinstance(x, dict):
        return {k: (v if k in ("slug", "topic", "kind", "by", "regime", "dl", "who", "src", "old", "new") else curly(v))
                for k, v in x.items()}
    return x


RAW = [curly(b) for b in RAW]
MYTHS = [curly(m) for m in MYTHS]
S = {c: {"summary": curly(v.get("summary", "")), "rows": curly(v.get("rows", [])), "notes": curly(v.get("notes", {}))}
     for c, v in S.items()}
TOPIC_ORDER = {k: i for i, k in enumerate(C.TOPICS)}

for i, b in enumerate(RAW):
    assert b["slug"] not in RESERVED, f"slug {b['slug']} clashes with a page"
    b.setdefault("lede", "")
    b["lede"] = b["lede"] or b["line"]
    b.setdefault("rate", C.TOP_RATE)
    b.setdefault("newflag", False)
    b.setdefault("changed", "")
    b.setdefault("status", "open")
    b["i"] = i
    b["ended"] = b["status"] == "ended"
    b["o"] = -3 if b["ended"] else b["upto"] or (-1 if b["kind"] == "Tax-free later" else -2)
    b["url"] = C.BASE + b["slug"] + "/"
    b["abs"] = C.SITE + "/" + b["slug"] + "/"
    b["mdurl"] = C.SITE + "/" + b["slug"] + ".md"
    b["gst"] = b["old"].startswith(("CGST", "IGST", "SGST"))

# Worth most first; ties keep topic order, then file order (home.js sorts the same way).
BR = sorted(RAW, key=lambda b: (-b["o"], TOPIC_ORDER[b["topic"]], b["i"]))
BYSLUG = {b["slug"]: b for b in BR}
OPEN = [b for b in BR if not b["ended"]]
FIG = [b for b in OPEN if b["upto"]]
for k, b in enumerate(FIG, 1):
    b["rank"] = k


def law_tag(b):
    o, n = b["old"], b["new"]
    if not o:
        return f"Sec {n} (2025 Act)" if n else ""
    if b["gst"] or not o[0].isdigit():
        return o
    o = o.replace(", omitted", "")
    return f"Sec {o}" + ((f"; now {n}" if "," in o else f", now {n}") if n else "")


def cap(s):
    return s[:1].upper() + s[1:]


def join_and(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def sec(s):
    """'80C, 10(11)' -> 'sections 80C and 10(11)'; '17(2), Rule 3(7)' -> 'section 17(2) and Rule 3(7)'."""
    parts = [p.strip() for p in s.split(",") if p.strip() and p.strip() != "omitted"]
    if not parts:
        return s
    secs = [p for p in parts if p[0].isdigit()]
    rest = [p.replace("Sch. ", "Schedule ") for p in parts if not p[0].isdigit()]
    if not secs:
        return join_and(rest)
    head = "section " if len(secs) == 1 else "sections "
    if not rest:
        return head + join_and(secs)
    return join_and([head + ", ".join(secs)] + rest)


def law_kind(b):
    """'sec' for a section of the Income-tax Act; otherwise gst, finance, omitted or none."""
    o = b["old"]
    if b["gst"]:
        return "gst"
    if o.startswith("Finance Act"):
        return "finance"
    if not o and not b["new"]:
        return "none"
    if "omitted" in o:
        return "omitted"
    return "sec"


def law_sentence(b):
    k = law_kind(b)
    if k == "gst":
        return f"{b['old']}, in the GST law rather than the Income-tax Act."
    if k == "finance":
        return ("The Finance Act sets the old-regime slab rates each year, rather than a numbered section of the "
                "Income-tax Act.")
    if k == "none":
        return "It has no section of its own in the Income-tax Act."
    if k == "omitted":
        return (f"The tax came from {sec(b['old'])} of the Income-tax Act, 1961, which has been omitted, "
                f"so the Income-tax Act, 2025 does not carry it over.")
    rules = " and its rules" if "Rule" in b["old"] else ""
    out = f"Under the Income-tax Act, 1961{rules} it was {sec(b['old'])}." if b["old"] else ""
    if b["new"]:
        rules = " and its rules, which apply" if "Rule" in b["new"] else ", which applies"
        return (out + f" Under the Income-tax Act, 2025{rules} from 1 April 2026, it is {sec(b['new'])}.").strip()
    if b["ended"]:
        return out
    return out + (" The Income-tax Act, 2025, which applies from 1 April 2026, renumbered most sections;"
                  " its new number is not in this site's finder yet, so check the Act's mapping table.")


STATED_RATE = re.compile(r"\bat [\d.]+%")  # a basis like "on ₹1.25 lakh of gains at 12.5% plus cess" names its rate


def rate_words(r, basis=""):
    if r is None or STATED_RATE.search(basis):
        return ""
    slab = round(r / 1.04 * 100, 2)
    if abs(slab - 30) < 0.01:
        return "at the 30% slab plus 4% cess"
    if abs(slab - round(slab, 1)) < 0.01:
        return f"at {slab:g}% plus 4% cess"
    return f"at {r * 100:g}%"


def per(b):
    """One-off breaks (a sale, a job change, retirement) save once per event, not every year."""
    return "each time" if b.get("dl") == "event" else "a year"


def worth_line(b):
    if not b["upto"]:
        return ""
    rw = rate_words(b["rate"], b["basis"])
    return f"Up to {inr(b['upto'])} {per(b)} {b['basis']}" + (f", {rw}" if rw else "") + "."


def worth_math(b):
    """The sum behind the figure, and what the same amount saves at lower slabs; "" when it isn't a simple product."""
    r, u = b["rate"], b["upto"]
    if not u or not r:
        return ""
    amt = round(u / r)
    m = re.search(r"₹([\d,]+)", b["basis"] or "")
    if m and abs(int(m.group(1).replace(",", "")) * r - u) <= 1:
        amt = int(m.group(1).replace(",", ""))  # the sum uses the basis figure the page states (e.g. 14,999)
    if abs(amt * r - u) > 1:
        return ""
    if abs(r - 0.312) < 1e-9:
        return (f"The sum: {inr(amt)} × 31.2%, the 30% slab plus 4% cess = {inr(u)}. In the 20% slab it would be "
                f"{inr(round(amt * 0.208))}, and in the 5% slab {inr(round(amt * 0.052))}, or nothing if the rebate already "
                f"clears your tax.")
    if abs(r - 0.13) < 1e-9:
        return f"The sum: {inr(amt)} × 13%, the 12.5% rate plus 4% cess = {inr(u)}."
    return ""


GST_KIND = {"Exemption": "Relief under GST", "Rebate": "Credit or relief under GST", "Lower rate": "Lower rate of GST"}


def kind_tag(b):
    """How the kind reads; GST pages are not about tax-free income."""
    return GST_KIND.get(b["kind"], C.KIND_TAG[b["kind"]]) if b["gst"] else C.KIND_TAG[b["kind"]]


def dl_answer(b):
    d = b["dl"]
    D = C.DEADLINES.get(d)
    if b["gst"] and not d:
        return "None of its own. It applies to each registration and return under GST: see the GST due dates tool for filing dates."
    if b["gst"] and d == "mar31":
        return f"{D['long']}, the end of the financial year 2026-27, when turnover and eligibility are looked at. Check the exact test with your CA or the GST portal."
    if b["slug"] == "pay-msme-suppliers-within-45-days" and d == "mar31":
        return f"{D['long']}, the last day of tax year 2026-27. A bill from a micro or small supplier still unpaid after its due time on that day loses its deduction for the year."
    if not d:
        return "None of its own. You claim it in your return for 2026-27, due 31 July 2027 for most salaried people."
    if d == "itr":
        return ("Claim it in your return for tax year 2026-27, due 31 July 2027 "
                "(31 August 2027 with business income and no audit, 31 October 2027 with an audit).")
    if d == "itrbiz":
        return "Claim it in your return for tax year 2026-27, due 31 August 2027 with business or professional income and no audit (31 October 2027 with an audit)."
    if d == "event":
        return ("It has no calendar date: it comes with a sale, a job change or retirement. Where there is a time limit, "
                "the steps say how long you have.")
    extra = {"mar31": ", the last day of tax year 2026-27. What you pay or invest after it counts for next year",
             "dec15": ", the third advance tax instalment",
             "mar15": ", the last advance tax instalment",
             "dec31": ", the last day for a belated return for 2025-26"}.get(d, "")
    return f"{D['long']}{extra}."


class Raw(str):
    """Text that is already HTML: the guide's Q&A does not escape it."""


def dl_answer_html(b):
    """dl_answer() on the guide page: a dated answer is shown up to its day (India time), then the past-tense line."""
    t, D = dl_answer(b), C.DEADLINES.get(b["dl"])
    if not D or not D["iso"] or b["dl"] not in DL_PAST or not t.startswith(D["long"]):
        return t
    after = dl_passed(b["dl"])  # HTML
    if b["gst"] and b["dl"] == "mar31":
        after = (f"Tax year 2026-27 ended on {D['long']}, when turnover and eligibility were looked at; for 2027-28 the "
                 f"date is {next_year_words(D['iso'])}. Check the exact test with your CA or the GST portal.")
        after = E(after)
    return Raw(until_text(D["iso"], E(t), after))


def dl_short(b):
    d = b["dl"]
    if not d:
        return "Any time"
    D = C.DEADLINES[d]
    return D["label"] if d == "event" else "By " + D["label"]


def who_sentence(b):
    ps = [C.WHO[w][2] for w in b["who"]]
    s = ps[0] if len(ps) == 1 else ", ".join(ps[:-1]) + " and " + ps[-1]
    return s[0].upper() + s[1:] + "."


def answer_html(b):
    """answer() on the guide page: for a 2026 date (15 or 31 December) "is" turns to "was" the day after, India time."""
    t, D = answer(b), C.DEADLINES.get(b["dl"])
    now = f"the deadline is {D['long']}" if D else ""
    if b["dl"] not in ("dec15", "dec31") or now not in t:
        return E(t)
    return until_text(D["iso"], E(t), E(t.replace(now, f"the deadline was {D['long']}")))


def answer(b):
    if b["ended"]:
        return "This break has ended. It is listed so you know it no longer works."
    d = b["dl"]
    D = C.DEADLINES.get(d)
    if not d:
        when = "you can act on it any time in the year"
    elif d in ("itr", "itrbiz"):
        when = "you claim it in a return filed by " + D["long"]
    elif d == "event":
        when = "it comes with a sale, a job change or retirement"
    else:
        when = "the deadline is " + D["long"]
    if b["upto"]:
        worth = f"worth up to {inr(b['upto'])} {per(b)}"
    elif b["kind"] == "Tax-free later":
        worth = "it saves tax later rather than this year"
    else:
        worth = "what it is worth depends on your numbers"
    return f"For tax year 2026-27: {worth}, and {when}."


def related(b, n=6):
    def score(x):
        s = 0
        if x["topic"] == b["topic"]:
            s += 3
        s += len(set(x["who"]) & set(b["who"]))
        if b["old"] and x["old"].split(",")[0] == b["old"].split(",")[0]:
            s += 4
        if x["ended"]:
            s -= 5
        return s
    pool = [x for x in BR if x is not b]
    pool.sort(key=lambda x: (-score(x), -x["o"]))
    return pool[:n]


# ---- BEGIN round-61 home-property: guides shown first under "Related breaks" (guide slug -> guide slugs)
RELATED_FIRST = {
    "reinvest-after-compulsory-acquisition": ("compulsory-acquisition-of-farmland", "interest-on-enhanced-compensation"),
    "interest-on-enhanced-compensation": ("compulsory-acquisition-of-farmland", "mact-interest", "reinvest-after-compulsory-acquisition"),
    "home-used-for-your-own-business": ("business-expenses", "home-office-costs-for-freelancers"),
    "compulsory-acquisition-of-farmland": ("interest-on-enhanced-compensation", "reinvest-after-compulsory-acquisition"),
}
_related_scored = related


def related(b, n=6):
    first = [BYSLUG[s] for s in RELATED_FIRST.get(b["slug"], ()) if s in BYSLUG and s != b["slug"]]
    return (first + [x for x in _related_scored(b, n + len(first)) if x not in first])[:n]
# ---- END round-61 home-property


def amount_cell(b):
    """The right-hand column of a list row: <span class="upto ...">."""
    em = f"<em>{E(b['basis'])}</em>" if b["basis"] else ""
    if b["ended"]:
        return '<span class="upto"><b class="x">Ended</b></span>'
    if b["upto"]:
        return f'<span class="upto p"><b>{inr(b["upto"])}</b>{em}</span>'
    if b["kind"] == "Tax-free later":
        return f'<span class="upto"><b class="k">Tax-free later</b>{em}</span>'
    return f'<span class="upto"><b class="m">Depends</b>{em}</span>'


NOT_HERE = '<span class="m">Not here</span>'


def not_here(note):
    """A state note saying the break doesn't apply there."""
    return "nothing to claim" in note or bool(re.search(r"isn['’]t one of the listed areas", note))


def short_amount(b):
    if b["ended"]:
        return '<span class="m">Ended</span>'
    if b["upto"]:
        return f"<span>{inr(b['upto'])}</span>"
    return f'<span class="m">{"Tax-free later" if b["kind"] == "Tax-free later" else "Depends"}</span>'


def aliases(b):
    bits = [b["short"], b["old"], b["new"]]
    for part in re.split(r",\s*", b["old"]):
        if part and part[0].isdigit():
            bits += ["section " + part, "sec " + part, "u/s " + part]
    for part in re.split(r",\s*", b["new"]):
        if part and part[0].isdigit():
            bits.append("section " + part)
    return " ".join(x for x in bits if x)


def regime_tag(b):
    if b["gst"]:
        return ""
    return f'<span class="rg {b["regime"]}">{C.REGIMES[b["regime"]][0]}</span>'


def has_calc(slug):
    """True if a calculator is linked to this break: the button under its lede, its Related tools line, or a
    calculator that lists it (the home page's "Has a calculator" filter)."""
    global _CALC_SLUGS
    if _CALC_SLUGS is None:
        _CALC_SLUGS = set(GUIDE_CALC) | set(GUIDE_RELATED) | {r for t in TOOLS for r in t.get("related", [])}
    return slug in _CALC_SLUGS


_CALC_SLUGS = None


def row(b):
    d = {
        "slug": b["slug"], "c": b["topic"], "f": " ".join(b["who"]), "k": b["kind"], "h": b["by"],
        "r": b["regime"], "d": b["dl"], "b": b["upto"], "l": b["old"], "x": aliases(b),
    }
    attrs = " ".join(f'data-{k}="{E(v)}"' for k, v in d.items())
    if b["newflag"]:
        attrs += " data-n"
    if b["ended"]:
        attrs += ' data-s="ended"'
    if has_calc(b["slug"]):
        attrs += " data-cl"
    gauge = (f'<span class="g"><i style="--p:{pos(b["upto"]) * 100:.1f}%"></i></span>' if b["upto"]
             else '<span class="g d"></span>')
    tags = [f"<span>{kind_tag(b)}</span>", f"<span>{C.BY[b['by']][1]}</span>", regime_tag(b)]
    if b["dl"] and not b["ended"]:
        tags.append(f'<span class="dl">{E(dl_short(b))}</span>')
    if b["newflag"]:
        tags.append('<span class="new">Changed for 2026-27</span>')
    lt = law_tag(b)
    if lt:
        tags.append(f'<span class="lw">{E(lt)}</span>')
    cls = "it ended" if b["ended"] else "it"
    return (f'<div class="ir"><a class="{cls}" href="{b["url"]}" {attrs}>{gauge}<span>'
            f'<span class="nm">{E(b["name"])}</span><span class="ds">{E(b["line"])}</span>'
            f'<span class="tags">{"".join(tags)}</span></span>{amount_cell(b)}</a>'
            f'<button class="sv" data-s="{b["slug"]}">Save</button></div>')


def hl(items, sub=None):
    """A plain linked list of breaks: name, a line, and what it's worth."""
    out = []
    for b in items:
        line = sub(b) if sub else b["line"]
        cls = ' class="ended"' if b["ended"] else ""
        line = line if isinstance(line, Raw) else E(line)
        out.append(f'<a href="{b["url"]}"{cls}><b>{E(b["name"])}</b><i>{line}</i>{short_amount(b)}</a>')
    return f'<div class="hl">{"".join(out)}</div>'


def by_regime(items, sub=None):
    groups = [("both", "Works in both regimes"), ("new", "New regime only"), ("old", "Old regime only")]
    out = []
    for key, title in groups:
        g = [b for b in items if b["regime"] == key]
        if g:
            out.append(f'<section class="sp"><h2>{title}</h2>{hl(g, sub)}</section>')
    return "".join(out)


# ---------------------------------------------------------------- assets and page shell

ASSETS = {}


FONTS = {}  # font file name -> "name?v=hash", so a changed font gets a new URL like every other asset


def copy_assets():
    dst = OUT / "assets"
    dst.mkdir(parents=True, exist_ok=True)
    src = HERE / "static"
    (dst / "fonts").mkdir(exist_ok=True)
    for f in sorted((src / "fonts").iterdir()):
        shutil.copy2(f, dst / "fonts" / f.name)
        FONTS[f.name] = f"{f.name}?v={hashlib.md5(f.read_bytes()).hexdigest()[:8]}"
    # Files that load another asset by a fixed path get that asset's hash added to the path.
    lazy = {"t/dg-whatif.js": hashlib.md5((src / "t/dg-whatif.js").read_bytes()).hexdigest()[:8]}
    for f in sorted(src.rglob("*")):
        rel = f.relative_to(src).as_posix()
        if not f.is_file() or rel.startswith("fonts/") or rel == "i18n.css" or f.name.startswith("."):
            continue
        if rel == "hi.js":  # seo-perf PX10: the old Hindi-only runtime (2.7 MB with its table) is not published;
            continue        # tests/i18n_runtime.js puts it together from static/hi.js and assets/i18n/hi*.
        (dst / rel).parent.mkdir(parents=True, exist_ok=True)
        data = f.read_bytes()
        if rel == "site.css":
            t = data.decode("utf-8")
            t += "\n" + (src / "i18n.css").read_text("utf-8")  # script fonts, the language picker, rtl (tools/i18n/README.md)
            for n, v in FONTS.items():
                t = t.replace(f"url(fonts/{n})", f"url(fonts/{v})")
            data = t.encode("utf-8")
        elif rel[:-3] in I18N.codes() and rel.endswith(".js"):  # a language's table (static/hi.js: Hindi), one cached file
            data = data.replace(b"/*HI_DICT*/null", I18N.table(rel[:-3]).table_json().encode("utf-8"), 1)
            assert b"/*HI_DICT*/" not in data
        elif rel == "t/ask-index.js":  # Ask's break index, from tools/assistant.py (computed when load_extra ran)
            from tools import assistant
            assert assistant.INDEX_JSON, "Ask break index not built"
            data = data.replace(b"/*ASK_INDEX*/null", assistant.INDEX_JSON.encode("utf-8"), 1)
            assert b"/*ASK_INDEX*/" not in data
        elif rel in ("calc.js", "sim.js"):
            for k, h in lazy.items():
                data = data.replace(f'"{k}"'.encode(), f'"{k}?v={h}"'.encode())
        # ---- BEGIN seo-perf PX9: site.js loads assets/site-extra.js (the theme action, notices, offline/install
        # notes, the share card's drawing) on first use or when idle (TB.extra), by this name with its version added.
        elif rel == "site.js":
            xh = hashlib.md5((src / "site-extra.js").read_bytes()).hexdigest()[:8]
            assert data.count(b'"site-extra.js"') == 1, "site.js must name site-extra.js once"
            data = data.replace(b'"site-extra.js"', f'"site-extra.js?v={xh}"'.encode())
        # ---- END
        if rel in ("tools.js", "rbar.js"):  # every calculator loads both: the notes at the top stay in _src
            data = re.sub(rb"\A/\*.*?\*/\n", b"", data, count=1, flags=re.S)
        (dst / rel).write_bytes(data)
        ASSETS[rel] = f"{C.BASE}assets/{rel}?v={hashlib.md5(data).hexdigest()[:8]}"
    # Each language's tables for static/i18n.js (tools/i18n/site.py runtime_tables()): the common one,
    # assets/i18n/<code>.js, precached by sw.js; and one chunk per page module, assets/i18n/<code>/<key>.js, loaded only
    # on that page after the common one (and cached by sw.js when the page is opened).
    (dst / "i18n").mkdir(exist_ok=True)
    for code in I18N.codes():
        x = i18n.get(code)
        common, chunks = I18N.runtime_tables(code)
        data = (f'/* {x["name"]} common table for assets/i18n.js, from tools/i18n/{code} (built by build.py); a page\'s own '
                f'entries are in assets/i18n/{code}/<page>.js. */\n'
                f'window.TB_I18N={{"code":"{code}","dir":"{x["dir"]}","table":{I18N.runtime_json(common)}}};\n').encode("utf-8")
        (dst / "i18n" / f"{code}.js").write_bytes(data)
        ASSETS[f"i18n/{code}.js"] = f"{C.BASE}assets/i18n/{code}.js?v={hashlib.md5(data).hexdigest()[:8]}"
        (dst / "i18n" / code).mkdir(exist_ok=True)
        for key, part in sorted(chunks.items()):
            data = (f'/* {x["name"]}: the entries of one page ({key}) for assets/i18n.js, added to assets/i18n/{code}.js. */\n'
                    f'(function(t,x){{var k;for(k in x.e)t.e[k]=x.e[k];for(k in x.w)t.w[k]=x.w[k];t.p=t.p.concat(x.p).sort(function(a,b){{return a[2]-b[2];}});}})'
                    f'(window.TB_I18N.table,{I18N.runtime_json(part)});\n').encode("utf-8")
            (dst / "i18n" / code / f"{key}.js").write_bytes(data)
            ASSETS[f"i18n/{code}/{key}.js"] = f"{C.BASE}assets/i18n/{code}/{key}.js?v={hashlib.md5(data).hexdigest()[:8]}"
    (dst / "favicon.svg").write_text(FAVICON)
    for name, px, mask in (("icon-192.png", 192, False), ("icon-512.png", 512, False), ("icon-maskable-512.png", 512, True),
                           ("apple-touch-icon.png", 180, True)):  # seo-schema S9: iOS rounds the corners itself, so full bleed
        (dst / name).write_bytes(icons.png(px, mask))
    ASSETS["favicon.svg"] = f"{C.BASE}assets/favicon.svg?v={hashlib.md5(FAVICON.encode()).hexdigest()[:8]}"


MARK = ('<rect width="26" height="26" rx="5" fill="#000"/>'
        '<path d="M6.5 6.5h9.5M6.5 10.5h9.5M9.3 6.5c4.7 0 4.7 8 0 8H7l6.6 6" fill="none" stroke="#fff" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M19.6 11.5v8M17 17.4l2.6 2.6 2.6-2.6" fill="none" stroke="#FF4A00" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"/>')
LOGO = f'<svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true">{MARK}</svg>'
FAVICON = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 26 26">{MARK}</svg>'
WA = ('<svg class="wa" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 '
      '10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8'
      '-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6'
      '-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8'
      '-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3Z"/></svg>')
X_MARK = ('<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="9" fill="none" '
          'stroke="currentColor" stroke-width="1.4"/><path d="M6.5 6.5l7 7M13.5 6.5l-7 7" stroke="currentColor" '
          'stroke-width="1.4"/></svg>')


def menu_links():
    """The menu's groups of links, keeping only calculators and pages that this build has."""
    B = C.BASE

    def T(slug, label):
        return (B + slug + "/", label) if slug in TOOLBY else None

    def P(rel, label):
        return (B + rel, label) if rel in EXTRA_RELS else None

    groups = [
        ("Tax breaks", [(B, "All breaks, with filters"), (B + "all/", "A to Z"),
                        (B + "new-for-2026-27/", "What changed for 2026-27"), (B + "states/", "By state"),
                        (B + "sections/", "Old to new section finder")]),
        ("Calculators", [(B + "calculators/", "All calculators"), (B + "old-vs-new/", "Old vs new regime"),
                         (B + "salary-simulator/", "Salary tax-saving simulator"),
                         (B + "professional-tax-planning/", "Professional tax planning"),
                         T("income-tax-calculator", "Income tax calculator"),
                         T("in-hand-salary-calculator", "In-hand salary"), T("hra-calculator", "HRA exemption"),
                         # ---- BEGIN seo-links L1: the salary hub (English only: lang="en-IN" on language pages)
                         (B + "income-tax-on-salary/", "Income tax by salary", ' lang="en-IN"') if "income-tax-on-salary/" in EXTRA_RELS else None,
                         (B + "credit-card/", "Credit card: rewards and tax", ' lang="en-IN"') if "credit-card/" in EXTRA_RELS else None,  # credit card hub in the menu
                         # ---- END
                         T("capital-gains-statement-analyser", "Capital gains from a broker’s file")]),
        ("Plan and file", [P("calendar/", "Tax calendar"), (B + "deadlines/31-march/", "Before 31 March", MAR31_UNTIL),
                           (B + "tax-saving-plan/", "Tax saving", MAR31_FROM),
                           T("missing-tax-benefits", "Am I missing a tax benefit?"),
                           T("which-itr-form", "Which ITR form?"), T("form-16-reader", "Read my Form 16"),
                           T("notice-explainer", "I got a tax notice")]),
        ("Learn", [P("guides/", "Guides for your situation"), P("ask/", "Ask a question"),
                   P("changes/", "Changes in the law"), P("myths/", "Tax myths"), P("quiz/", "Tax quiz"),
                   P("tips/", "Month by month"), P("languages/", "In your language")]),
        ("Yours", [P("my/", "My TaxBachat"), (B + "my-list/", "My saved breaks"), (B + "agent/", "For your AI agent"),
                   (B + "about/", "How we check")]),
    ]
    return [(g, [x for x in xs if x]) for g, xs in groups]


_HEADER = []
MENU_ICON = ('<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true">'
             '<path d="M3 5.5h14M3 10h14M3 14.5h14"/></svg>')


def here_link(hd, rel, code, version_of):
    """ledger P5: marks the header's link for the page being built, or for the part of the site it is in."""
    en, inline = rel if version_of is None else version_of, hd.partition('<select class="yr"')
    key, how = BOTBAR.current(rel, code, version_of, TOOLBY)
    if f'href="{C.BASE}{en}"' in inline[0].partition('<nav')[2]:
        to, how = en, "true" if code else "page"
    elif key == "calc" or key == "saved":
        to = {"calc": "calculators/", "saved": "my/"}[key]
    else:
        return hd
    bar = inline[0].partition("<nav")
    return bar[0] + bar[1] + bar[2].replace(f'href="{C.BASE}{to}"', f'aria-current="{how}" href="{C.BASE}{to}"', 1) + inline[1] + inline[2]


def header():
    """The site bar: a few links (fewer on small screens), the menu with everything, and the theme switch."""
    if _HEADER:
        return _HEADER[0]
    B = C.BASE
    inline = [(B, "Breaks", "m1"), (B + "calculators/", "Calculators", "m3"), (B + "old-vs-new/", "Old vs new", "m2")]
    inline += [(B + rel, t, "m1") for rel, t in (("calendar/", "Calendar"), ("ask/", "Ask")) if rel in EXTRA_RELS]
    links = "".join(f'<a{f" class={chr(34)}{c}{chr(34)}" if c else ""} href="{h}">{t}</a>' for h, t, c in inline)
    mine = (f'<a class="mine m2" id="mine" href="{B}my/" data-always>Mine<b></b></a>' if "my/" in EXTRA_RELS
            else f'<a class="mine m2" id="mine" href="{B}my-list/" hidden>My list<b></b></a>')
    yr = lambda t: re.sub(r"(\d{4}-\d{2})", r'<span class="yr">\1</span>', E(t))
    cols = "".join(f'<div><b>{E(g)}</b>' + "".join(f'<a href="{x[0]}"{x[2] if len(x) > 2 else ""}>{yr(x[1])}</a>' for x in xs) + "</div>"
                   for g, xs in menu_links() if xs)
    _HEADER.append(
        f'<a class="skip" href="#main">Skip to content</a><header><div class="w"><div class="bar"><a class="logo" href="{B}" aria-label="{C.SITE_NAME}">{LOGO}<span class="ln">{C.SITE_NAME}</span></a>'
        f'<nav class="links" aria-label="Site">{links}{mine}'
        f'<select class="yr" id="tb-yr" aria-label="Tax year for the calculators" title="Tax year for the calculators">'
        f'<option value="2026-27">2026-27</option><option value="2025-26">2025-26</option>'
        f'<option value="2024-25">2024-25</option></select>'
        f'<button class="theme" id="theme" type="button" aria-label="Dark theme" aria-pressed="false"></button>'
        # ledger P5: the menu last (the language picker goes before the dark-mode button, page()); on phones site.js
        # moves the tax year into its first row
        f'<details class="menu"><summary>{MENU_ICON}<span class="mt">Menu</span></summary><div class="mp">'
        f'<div class="yrow" id="yrow" hidden><b>Tax year for the calculators</b></div>{cols}</div></details>'
        f'</nav></div></div></header>')
    return _HEADER[0]


# The filing-season strip under the header, every page, 1 April to 31 December 2027 (India time, site.js dated()):
# the calculators still hold 2026-27's rules, the year whose return is filed then. Built hidden, so without JS it
# never shows. Not built once config.NEXT_YEAR_RATES is True. Listed in STALE_TEXT.
SEASON_FROM, SEASON_UNTIL = "2027-04-01", "2027-12-31"
SEASON_TEXT = (f"Tax year 2026-27 has ended. These calculators use the 2026-27 rules — use them to file your 2026-27 return "
               f"(due {FG.DUE_NOBIZ}; {FG.DUE_BIZ_NOAUDIT} with business income without audit). "
               f"Rates for 2027-28 have not been added yet.")
I18N.add_season(SEASON_TEXT, FG.DUE_NOBIZ, FG.DUE_BIZ_NOAUDIT)  # each language's pages get the strip in its words


def season_strip():
    if getattr(C, "NEXT_YEAR_RATES", False):
        return ""
    # Budget day: once the BUDGET block of static/tax.js is filled, the last sentence would be wrong; say where the new
    # rates are instead (in English on every page, as this wording is not translated).
    nxt = NEXTY.strip_text(SEASON_TEXT)
    text = f'<p lang="en-IN">{E(nxt)}</p>' if nxt else f"<p>{E(SEASON_TEXT)}</p>"
    return (f'<div class="season" id="season" role="note" data-from="{SEASON_FROM}" data-until="{SEASON_UNTIL}" hidden>'
            f'<div class="w">{text}</div></div>')


def footer():
    used_t = {b["topic"] for b in BR}
    used_w = {w for b in BR for w in b["who"]}
    topics = "".join(f'<a href="{C.BASE}topics/{v[1]}/">{E(v[0])}</a>' for k, v in C.TOPICS.items() if k in used_t)
    who = "".join(f'<a href="{C.BASE}for/{v[1]}/">{E(v[0])}</a>' for k, v in C.WHO.items() if k in used_w)
    dls = "".join(f'<a href="{C.BASE}deadlines/{d["slug"]}/">{E(d["long"] if d["iso"] else d["label"])}</a>'
                  for d in C.DEADLINES.values())
    every = [
        ("all/", f"All {len(OPEN)} open breaks, A to Z"), ("", "The list, with filters"),
        ("salary-simulator/", "Salary tax-saving simulator"), ("old-vs-new/", "Old vs new regime calculator"),
        ("professional-tax-planning/", "Professional tax planning for salaried people"),
        ("sections/", "Old to new section finder"),
        ("new-for-2026-27/", "What changed for 2026-27"), ("states/", "Tax breaks by state"),
    ] + [(rel, t) for rel, t in (
        ("my/", "My TaxBachat"), ("ask/", "Ask TaxBachat"), ("calendar/", "Tax calendar"),
        ("changes/", "Changes in the law"), ("guides/", "Guides"), ("languages/", "In your language"),
        ("whats-new/", "What’s new on TaxBachat"),
        ("myths/", "Tax myths"), ("quiz/", "Tax quiz"), ("tips/", "Month by month"),
        ("glossary/", "Tax glossary"),
        ("i-just/", "I just… (life events)"),  # R60 F15 i-just: add-only
    ) if rel in EXTRA_RELS] + [
        ("my-list/", "My list"), ("agent/", "For your agent"), ("about/", "How we check"), ("privacy/", "Privacy"), ("offline/", "Works offline"),
        ("breaks.json", "The data (JSON)"), ("tools.json", "Calculators (JSON)"), ("llms.txt", "llms.txt"),
    ]
    ev = "".join(f'<a href="{C.BASE}{h}">{E(t)}</a>' for h, t in every)
    calc = f'<a href="{C.BASE}calculators/">All calculators</a>' + "".join(
        f'<a href="{group_url(g)}">{E(GROUPS[g][0])}</a>' for g in GROUPS
        if any(t["group"] == g or g in t.get("also", []) for t in TOOLS))
    # ---- BEGIN seo-links L1/L7: the salary hub, the deadline widget and the verification list, which no menu or
    # footer linked. English words, so lang="en-IN" (a language page keeps them as English on purpose).
    calc += "".join(f'<a lang="en-IN" href="{C.BASE}{h}">{E(t)}</a>' for h, t in (
        ("income-tax-on-salary/", "Income tax by salary"), ("credit-card/", "Credit card: rewards and tax"),
        ("deadline-widget/", "Deadline widget for your website"))
        if h in EXTRA_RELS)
    ev += "".join(f'<a lang="en-IN" href="{C.BASE}{h}">{E(t)}</a>' for h, t in (
        ("verification-status/", "What we are still checking"),) if h in EXTRA_RELS)
    # ---- END
    return (f'<footer><div class="w"><nav class="sitemap" aria-label="Every page">'
            f'<div><p class="fh">Topics</p>{topics}</div><div><p class="fh">Who it’s for</p>{who}</div>'
            f'<div><p class="fh">Calculators</p>{calc}</div>'
            f'<div><p class="fh">Deadlines</p>{dls}</div><div><p class="fh">Every page</p>{ev}</div></nav>'
            f'<p>Information, not advice. Figures are for tax year {C.TAX_YEAR} under the Income-tax Act, 2025 and the '
            f'Income-tax Rules, 2026, updated {C.UPDATED_WORDS}. Check with a chartered accountant before you act. '
            f'Not affiliated with the Income Tax Department or any government body.</p>'
            f'<p class="tb-priv">Runs in your browser. Nothing you type leaves this device. '
            f'<a href="{C.BASE}privacy/">Privacy</a></p></div></footer>')


# Runs before the page paints, so a saved dark or light choice never flashes the other theme.
THEME_JS = ('<script>try{var t=localStorage.getItem("tb-theme");if(t==="dark"||t==="light")'
            'document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>')


# ---- BEGIN seo-links helpers: links added to an English page only (its language versions are built from the body
# without them, so no English words land on a translated page). en_only(rel, before, html) puts html just before the
# last `before` in the page's body.
EN_ONLY_ADD = {}


def en_only(rel, before, html):
    EN_ONLY_ADD.setdefault(rel, []).append((before, html))


def _en_only_body(rel, body):
    for before, html in EN_ONLY_ADD.get(rel, ()):
        i = body.rfind(before)
        assert i >= 0, f"en_only: {rel} has no {before}"
        body = body[:i] + html + body[i:]
    return body


SALARY_STRIP = [700000, 1000000, 1200000, 1275000, 1500000, 2000000, 2500000, 5000000, 10000000]  # L1: common salaries
SALARY_STRIP_ON = ("income-tax-calculator/", "old-vs-new/", "in-hand-salary-calculator/", "income-tax-slab-calculator/")


def salary_strip():
    """L1: "Tax on a common salary": links to the salary pages of tools/salary_pages.py that this build has."""
    from tools.salary_pages import slug as sp_slug
    xs = [s for s in SALARY_STRIP if sp_slug(s) + "/" in EXTRA_RELS]
    if not xs or "income-tax-on-salary/" not in EXTRA_RELS:
        return ""
    links = "".join(f'<li><a href="{C.BASE}{sp_slug(s)}/">Income tax on {lakh(s)} salary</a></li>' for s in xs)
    return (f'<section class="sp salstrip"><h2>Tax on a common salary</h2><p>The sum worked slab by slab for one salary, '
            f'in both regimes, for tax year {C.TAX_YEAR}.</p><ul class="bullets">{links}'
            f'<li><a href="{C.BASE}income-tax-on-salary/">Income tax on every salary from ₹5 lakh to ₹1 crore</a></li></ul></section>')


# ---- BEGIN seo-links L6: state pages and the breaks they change, linked both ways.
# A state's own row of this kind changes this break (stamp duty on a home, road tax on an EV, professional tax).
STATE_ROW_BREAK = {"Stamp duty": "home-loan-principal-and-stamp-duty", "Road tax": "electric-vehicle-loan-interest-80eeb",
                   "Professional tax": "professional-tax-deduction"}
# Land borders, for "Neighbouring states" on each state page (the islands have none). Kept symmetric (asserted).
STATE_NEIGHBOURS = {
    "AP": "TG KA TN OR CT PY", "AR": "AS NL", "AS": "AR NL MN MZ TR ML WB", "BR": "UP JH WB", "CH": "PB HR",
    "CT": "MP UP JH OR AP TG MH", "DH": "GJ MH", "DL": "HR UP", "GA": "MH KA", "GJ": "RJ MP MH DH",
    "HR": "PB CH HP UP DL RJ", "HP": "JK LA PB HR UT UP", "JK": "LA HP PB", "JH": "BR UP CT OR WB",
    "KA": "GA MH TG AP TN KL", "KL": "KA TN PY", "LA": "JK HP", "MP": "RJ UP CT MH GJ", "MH": "GJ DH MP CT TG KA GA",
    "MN": "NL MZ AS", "ML": "AS", "MZ": "AS MN TR", "NL": "AR AS MN", "OR": "WB JH CT AP", "PY": "TN AP KL",
    "PB": "JK HP HR RJ CH", "RJ": "PB HR UP MP GJ", "SK": "WB", "TN": "KA KL AP PY", "TG": "MH CT AP KA", "TR": "AS MZ",
    "UP": "UT HP HR DL RJ MP CT JH BR", "UT": "HP UP", "WB": "SK AS BR JH OR", "AN": "", "LD": ""}
assert all(a in STATE_NEIGHBOURS[b].split() for a, v in STATE_NEIGHBOURS.items() for b in v.split()), "STATE_NEIGHBOURS not symmetric"
assert set(STATE_NEIGHBOURS) == set(C.STATES), "STATE_NEIGHBOURS must name every state"


def states_for_break(slug):
    """(code, name, what the state changes) for each state whose notes or own rows touch the break."""
    out = []
    for code, name in sorted(C.STATES.items(), key=lambda x: x[1]):
        st = S.get(code, {})
        line, row = st.get("notes", {}).get(slug), None
        if slug == "hra-exemption" and line and (line.startswith("No city") or not re.search(r"\b(?:is|are) (?:a |one of the eight )?50% HRA cit", line)):
            line = None  # HRA: only the states with a 50% city; every other state uses the 40% limit
        if not line:
            row = next((r for r in st.get("rows", []) if STATE_ROW_BREAK.get(r["kind"]) == slug), None)
            line = row and row["line"]
        if line:  # HTML: a row that ends on a day carries its own note from the day after
            out.append((code, name, E(line) + (ended_note(row, "span") if row else "")))
    return out


def _lc(name):
    return name[0].lower() + name[1:] if name[1:2].islower() else name


def break_states_html(b):
    xs = states_for_break(b["slug"])
    if not xs:
        return ""
    lead = {"hra-exemption": "The states with a city where the 50%-of-salary limit applies. Everywhere else the limit is 40%."
            }.get(b["slug"], f"The states and union territories with a note on {E(_lc(b['name']))}. Open one for its own rules.")
    if len(xs) <= 10:
        lst = '<div class="hl">' + "".join(f'<a href="{C.BASE}states/{state_slug(n)}/"><b>{E(n)}</b><i>{t}</i></a>' for _, n, t in xs) + "</div>"
    else:
        lst = "<p>" + ", ".join(f'<a href="{C.BASE}states/{state_slug(n)}/">{E(n)}</a>' for _, n, t in xs) + ".</p>"
    return (f'<section id="by-state"><h2>By state</h2><p>{lead}</p>{lst}'
            f'<p class="small"><a href="{C.BASE}states/">Tax breaks by state and union territory</a></p></section>')


def state_extra_html(code, name):
    """On a state's page: the breaks its own rows change, and its neighbours."""
    st = S.get(code, {})
    noted = set(st.get("notes", {}))
    bs = []
    for r in st.get("rows", []):
        sl = STATE_ROW_BREAK.get(r["kind"])
        if sl and sl in BYSLUG and sl not in noted and sl not in [x["slug"] for x in bs]:
            bs.append(BYSLUG[sl])
    out = ""
    if bs:
        out += (f'<section class="sp"><h2>All-India breaks that {E(name)}’s own rules change</h2><div class="hl">' + "".join(
            f'<a href="{x["url"]}"><b>{E(x["name"])}</b><i>{E(x["line"])}</i>{short_amount(x)}</a>' for x in bs) + "</div></section>")
    # seo-tech T6: the neighbours, side by side (state_compare_html). Their own summaries, repeated as cards on every
    # neighbour's page, made neighbouring pages near-duplicates.
    out += state_named_html(code, name)
    out += state_compare_html(code, name)
    return out
# ---- END


# ---- BEGIN seo-tech T6: what makes each state page its own, from data the site already holds and cites: the state's
# professional tax slabs (tools/pay.py PT, the in-hand salary calculator's table, with its checked/check-your-payslip
# status and the department it cites, data/states.py PT_SRC), a side-by-side with its neighbours, built from the same
# rows and notes, the sources each of its rows was checked against, and this site in the state's languages. No new
# figures or rules: every value below is read from those tables. tests/states_audit.py keeps the pages apart
# (pairwise 5-word-shingle similarity under 0.5).
# The site's language versions that a state's page links to (navigation only, no claim about the state).
STATE_LANGS = {"AP": "te", "AS": "as brx", "BR": "hi mai", "CH": "hi pa", "CT": "hi", "DH": "gu", "DL": "hi ur pa",
               "GA": "kok", "GJ": "gu", "HR": "hi", "HP": "hi", "JK": "ur ks doi hi", "JH": "hi sat", "KA": "kn",
               "KL": "ml", "MP": "hi", "MH": "mr", "MN": "mni", "OR": "or", "PY": "ta", "PB": "pa", "RJ": "hi",
               "SK": "ne", "TN": "ta", "TG": "te ur", "TR": "bn", "UP": "hi ur", "UT": "hi", "WB": "bn ne"}


def _pt_most(code):
    """Professional tax, most a year, as the in-hand salary calculator's table gives it."""
    from tools import pay
    if code in pay.PT:
        return inr(pay._top(pay.PT[code]), True)
    return "Nil" if code in pay.NO_PT else "Not in the calculator"


def _has_50_hra(code):
    line = S.get(code, {}).get("notes", {}).get("hra-exemption") or ""
    return bool(line) and not line.startswith("No city") and bool(
        re.search(r"\b(?:is|are) (?:a |one of the eight )?50% HRA cit", line))


def _pt_slab_year(p, row):
    """A slab's amount over a whole year, as static/t/pay-core.js P.pt counts it (12 months, two half-years, or the year)."""
    if p["k"] == "m":
        return row[1] * 11 + row[2] if len(row) > 2 and row[2] is not None else row[1] * 12
    return row[1] * 2 if p["k"] == "h" else row[1]


def state_pt_html(code, name):
    """The state's professional tax slabs, as tools/pay.py has them, with the calculator's status for them."""
    from tools import pay
    calc = tool_link("in-hand-salary-calculator", "in-hand salary calculator")
    src = getattr(importlib.import_module("data.states"), "PT_SRC", {}).get(code)
    cite = (f' Checked against the <a href="{E(src[1])}" rel="noopener">{E(src[0])}</a>'
            f' on {E(pay.VERIFIED)}.' if src and pay.PT.get(code, {}).get("ok") else "")
    if code in pay.PT:
        p = pay.PT[code]
        txt = pay.pt_slab_text(p, lambda n: inr(n, True)) + "."
        if p.get("w"):
            txt += f" Women earning up to {inr(p['w'], True)} a month pay nothing."
        status = ("The " + calc + " uses these slabs." + ("" if src else " They match the state’s published schedule as far as we could check.")
                  if p["ok"] else "The " + calc + " uses these slabs from published tables; check your payslip.")
        basis = {"m": "Monthly pay", "h": "Pay over six months", "a": "Yearly pay"}[p["k"]]
        spans, prev = [], 0
        for r in p["s"]:
            spans.append(f"above {inr(prev, True)}" if r[0] is None else f"up to {inr(r[0], True)}" if not prev
                         else f"{inr(prev + 1, True)} to {inr(r[0], True)}")
            prev = r[0] if r[0] is not None else prev
        worked = table_html([basis, f"{E(name)}: a year"],
                            [[E(sp), "Nil" if not _pt_slab_year(p, r) else inr(_pt_slab_year(p, r), True)]
                             for sp, r in zip(spans, p["s"])])
        body = (f'<p>{E(txt)}</p>{worked}<p>Most in a year: <b>{inr(pay._top(p), True)}</b>. {status}{cite}</p>')
    elif code in pay.NO_PT:
        why = pay.NO_PT[code]
        body = (f'<p>The {calc} takes no professional tax for {E(name)}'
                f'{" (" + E(why[0].lower() + why[1:]) + ")" if why else ""}.'
                f'{" Check your payslip." if code == "OR" else ""}</p>')
    else:
        note = pay.ASK_NOTE.get(code, "")
        body = (f'<p>The {calc} has no slab table for {E(name)}: type the figure from your payslip.'
                f'{" " + E(note) if note else ""}</p>')
    h = "Professional tax slabs in " if code in pay.PT else "Professional tax in "
    return f'<section class="sp" id="professional-tax"><h2>{h}{E(name)}</h2>{body}</section>'


def state_compare_html(code, name):
    """This state beside its neighbours, each cell saying how the neighbour differs: professional tax (most a year), the
    other items each lists, and whether it has a 50% HRA city."""
    nb = sorted((c for c in STATE_NEIGHBOURS[code].split() if c in C.STATES), key=lambda c: C.STATES[c])
    if not nb:
        return ""

    def items(c):
        return [r["name"] for r in S.get(c, {}).get("rows", []) if r["kind"] not in ("Professional tax", "No professional tax")]
    mine, my_pt, my_hra = items(code), _pt_most(code), _has_50_hra(code)

    def row(c):
        if c == code:
            return [f"<b>{E(name)}</b>", E(my_pt), E("; ".join(mine)) if mine else "None listed", "Yes" if my_hra else "No"]
        its, pt, hra = items(c), _pt_most(c), _has_50_hra(c)
        diff = [f"also {x}" for x in its if x not in mine] + [f"no {x[0].lower() + x[1:]}" for x in mine if x not in its]
        return [f'<a href="{C.BASE}states/{state_slug(C.STATES[c])}/">{E(C.STATES[c])}</a>',
                E(pt + (f", as in {name}" if pt == my_pt else "")),
                E("; ".join(diff).capitalize()) if diff else E(f"As in {name}"),
                ("Yes" if hra else "No") + (f", as in {E(name)}" if hra == my_hra else "")]
    return (f'<section class="sp" id="neighbours"><h2>{E(name)} and its neighbours</h2>'
            f'<p>Where each neighbour differs from {E(name)}, from the same lists as each state’s own page.</p>'
            + table_html(["State or union territory", "Professional tax, most a year", "Other items listed", "A 50% HRA city"],
                         [row(code)] + [row(c) for c in nb]) + "</section>")


def _strs(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from _strs(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            yield from _strs(v)


def state_named_html(code, name):
    """Other breaks whose own text names the state, beyond those its rows and notes already link."""
    st = S.get(code, {})
    have = set(st.get("notes", {})) | {STATE_ROW_BREAK.get(r["kind"]) for r in st.get("rows", [])}
    pat = re.compile(r"\b" + re.escape(name) + r"\b")
    bs = [b for b in BR if b["slug"] not in have and pat.search(" ".join(_strs(b)))]
    if not bs:
        return ""
    return (f'<section class="sp" id="named"><h2>Other breaks that name {E(name)}</h2><div class="hl">' + "".join(
        f'<a href="{b["url"]}"><b>{E(b["name"])}</b>{short_amount(b)}</a>' for b in bs) + "</div></section>")


def state_sources_html(code, name):
    """Where each of the state's own rows was checked, and the site in the state's languages."""
    out = ""
    items = []
    for r in S.get(code, {}).get("rows", []):
        refs = [x for x in (r.get("refs") or []) if isinstance(x, (list, tuple)) and len(x) == 2]
        if refs:
            items.append(f'<li>{E(r["name"])}: ' + ", ".join(f'<a href="{E(u)}" rel="noopener">{E(t)}</a>' for t, u in refs)
                         + (f', checked {E(r["checked"])}' if r.get("checked") else "") + "</li>")
    if items:
        out += f'<section class="sp" id="sources"><h2>Sources for {E(name)}’s rows</h2><ul>{"".join(items)}</ul></section>'
    langs = [c for c in STATE_LANGS.get(code, "").split() if c in I18N.codes()]
    if langs:
        out += ('<p class="small">This site in '
                + ", ".join(f'<a href="{C.BASE}{I18N.guide_rel(c)}" hreflang="{E(i18n.get(c)["tag"])}">{E(i18n.get(c)["name"])} '
                            f'(<span lang="{E(i18n.get(c)["tag"])}">{E(i18n.get(c)["native"])}</span>)</a>' for c in langs)
                + f'; <a href="{C.BASE}languages/">every language</a>.</p>')
    return out
# ---- END


# ---- BEGIN seo-links L7: pages that only a menu or nothing linked
def seo_more(*items):
    """A small line of links to built pages: items are (rel, text before, anchor, text after)."""
    xs = [f'{E(a)}<a href="{C.BASE}{rel}">{E(t)}</a>{E(z)}' for rel, a, t, z in items if rel in EXTRA_RELS or rel in OWN_FILES
          or rel == "new-for-2026-27/"]
    return f'<p class="small seo-more">{" ".join(xs)}</p>' if xs else ""


WIDGET_LINE = ("deadline-widget/", "Run a website or a blog? Show your readers the next tax date with the ",
               "deadline widget for your website", ".")
# ---- END


# ---- BEGIN seo-links T6: a topic page and the matching who-it's-for page list the same breaks, so each gets its own
# angle (the law on the topic page; the person's checklist on the who page) and links the other by its heading.
def _regime_count(items):
    live = [b for b in items if not b["ended"]]
    n, old = len(live), sum(1 for b in live if b["regime"] == "old")
    return n, (f"all {n} of these breaks" if old == n else f"{old} of these {n} breaks")


def topic_intro(key, items):
    if key != "give":
        return ""
    n, old = _regime_count(items)
    who = C.WHO.get("give")
    other = (f' If you are the one giving, <a href="{C.BASE}for/{who[1]}/">Tax breaks for {E(who[2])}</a> is a short checklist '
             f'for a donor.') if who and any("give" in b["who"] for b in BR) else ""
    return (f'<div class="prose"><p>The law on giving: which kinds of gift the Act rewards (to charities and relief funds, to '
            f'political parties, and to research and rural development), who may claim (individuals, and businesses that '
            f'give for research) and where each sits in the Income-tax Act, 2025. In {old} the deduction works only in the old '
            f'regime.{other}</p></div>')


def who_intro(key, items):
    if key != "give":
        return ""
    n, old = _regime_count(items)
    t = C.TOPICS.get("give")
    calc = (f' The <a href="{C.BASE}donation-deduction-calculator/">donations deduction calculator</a> works out what a gift '
            f'takes off your tax.') if "donation-deduction-calculator" in TOOLBY else ""
    other = (f' For how the law groups them, by section and by who may claim, see <a href="{C.BASE}topics/{t[1]}/">'
             f'{E(t[0])}: tax breaks in India, {C.TAX_YEAR}</a>.') if t else ""
    return (f'<div class="prose"><p>Before you give: ask for a receipt, keep '
            f'proof of how you paid, and choose the old regime for the year, since {old} work only there. '
            f'Each break below says what to keep and by when.{calc}{other}</p></div>')
# ---- END


def _seo_links_setup():
    for rel in SALARY_STRIP_ON:
        if rel == "old-vs-new/" or rel[:-1] in TOOLBY:
            en_only(rel, "</article>", salary_strip())
    for b in BR:  # L6: "By state" on the breaks a state changes (English only)
        h = break_states_html(b)
        if h:
            en_only(b["slug"] + "/", '<section id="related">', h)
# ---- END


def page(rel, title, desc, body, scripts=(), ld=None, lang="en-IN", head="", kind=None, modified=None, i18n_src=None):
    """Writes the page at rel. For an English page that a language has a version of (tools/i18n/site.py), its versions
    are built here too, and each published one (coverage at least the language's minimum) is written; all of them then
    carry the hreflang links and data-langs (the picker's list) of exactly the versions that were published."""
    code = next((c for c in I18N.codes() if rel == f"offline/{c}/"), None)  # a page in a language, not a version
    # ---- BEGIN seo-schema S4 checked date: a page that shows one "checked on" date carries it as its dateModified
    modified = modified or seo.checked_date(body)
    # ---- END
    # ---- BEGIN seo-multilingual L4: a language's own page at /<code>/ (tools/languages.py: its guide or home) is in it too
    code = code or next((c for c in I18N.codes() if lang == i18n.get(c)["tag"] and rel in (f"{c}/", I18N.guide_rel(c))), None)
    # ---- END seo-multilingual L4
    docs = [_render(rel, title, desc, body, scripts, ld, lang, head, kind, modified, code)]
    docs = [_render(rel, title, desc, _en_only_body(rel, body) if code is None else body, scripts, ld, lang, head, kind, modified, code)]  # seo-links: en_only
    if lang == "en-IN" and code is None:
        en = dict(title=title, desc=desc, body=body, scripts=scripts, head=head, kind=kind, modified=modified)
        en.update(i18n_src or {})  # seo-titles: what the language versions translate, when the English page differs
        for v in I18N.versions(rel, UI, en):
            if v.get("wrap"):  # a calculator page: wrapped as build_extra() wraps a tools/*.py page
                data = f'<script type="application/json" id="tb-data">{jdump(v["data"])}</script>' if v.get("data") is not None else ""
                v["body"] = f'<main class="w">{curly(v["body"])}</main>{data}'
            d = _render(v["rel"], v["title"], v["desc"], v["body"], v.get("scripts", ()), v.get("ld"), v["lang"],
                        v.get("head", ""), v.get("kind"), v.get("modified"), v["code"], version_of=rel)
            if d:
                docs.append(d)
    members = [(d["code"] or "en", d["rel"]) for d in docs]
    alts, langs = I18N.cluster(members) if len(docs) > 1 else ("", "")
    for d in docs:
        if langs:  # the language picker, before the dark-mode button in the header bar, which then makes room for it (has-lng, static/i18n.css)
            pick = PICK.html(I18N.picker_versions(members), d["code"] or "en")
            a, b, c = d["parts"]
            c = c.replace('<div class="bar">', '<div class="bar has-lng">', 1).replace('<button class="theme"', pick + '<button class="theme"', 1)
            d["parts"] = (a, b, c)
        # seo-multilingual L8: the picker's list goes in <head> as JSON (site.js reads #tb-langs), not as a data-langs
        # attribute on <html>, which pushed <meta charset> past the first 1024 bytes
        _emit(d, alts + (f'<script type="application/json" id="tb-langs">{I18N.langs_json(members)}</script>' if langs else ""), "")


def _render(rel, title, desc, body, scripts, ld, lang, head, kind, modified, code, version_of=None):
    """The page as three pieces (the hreflang links and data-langs go between them), or None for a language version
    whose coverage is below its language's minimum. code: the page's language when it is not English."""
    url = C.SITE + "/" + rel
    listed = (title, desc)  # as given, for llms.txt
    if code is None and lang == "en-IN":  # seo-titles OP-1: "FY 2026-27" on English pages
        title, desc = seo.year_title(rel, title, kind), seo.year_desc(desc, kind)
    title, desc = seo.fit_title(title), seo.fit_desc(desc)
    modified = modified or C.UPDATED
    # ---- BEGIN seo-schema S2/S4 the page's language and first-published date for its JSON-LD
    # the language guides (tools/languages.py) keep en-IN on <html> but pass their article's language as lang
    ld_lang = i18n.get(code)["tag"] if code else lang
    first_pub = PUBLISHED.get(rel, modified)
    # ---- END
    ld = seo.graph(url, title, desc, body, kind or seo.page_kind(rel), modified,
                   [ld] if isinstance(ld, dict) else list(ld or []),
                   lang=ld_lang, published=first_pub, hub=seo.is_hub(version_of or rel))
    pf = ["barlow-latin-400-normal.woff2", "barlow-latin-600-normal.woff2",
          "barlow-condensed-latin-600-normal.woff2" if ' calcp' in body else "barlow-latin-700-normal.woff2"]  # a calculator's heading is condensed
    # seo-perf PX1: ₹ is no longer in the latin-ext faces' unicode-range (static/site.css), so it is drawn by the
    # size-adjusted fallback (Fb) and no latin-ext file is fetched or preloaded for it.
    pre = "".join(f'<link rel="preload" href="{C.BASE}assets/fonts/{FONTS[f]}" as="font" type="font/woff2" crossorigin>' for f in pf)
    js = "".join(f'<script src="{ASSETS[s]}" defer></script>' for s in ("site.js",) + tuple(scripts))
    ldj = (f'<script type="application/ld+json">{jdump(ld)}</script>' if ld else "")
    body_m = re.sub(r"<main(?![^>]*\bid=)", '<main id="main" tabindex="-1"', body, count=1)
    hd, ft = here_link(header(), rel, code, version_of) + season_strip(), footer()
    # A page in a language (its versions of English pages, and offline/<code>/) is in that language throughout: the
    # header, menu and footer too, and <html lang> is the language's BCP 47 tag. So are the language guides and homes
    # of tools/languages.py at /<code>/ (page() gives them their code).
    hl, dr = "en-IN", ""
    if code:
        T, L = I18N.table(code), i18n.get(code)
        hd, ft = T.tr_html(hd), T.tr_html(ft)
        hl, dr = L["tag"], ' dir="rtl"' if L["dir"] == "rtl" else ""
    inner = hd + body_m + ft
    if code and version_of is not None:
        inner, _, published = I18N.check(code, rel, version_of, inner, title, desc)
        if not published:
            return None
    elif code:
        inner = I18N.mark(code, inner)
    # ---- BEGIN ledger P5: the phone's bottom bar
    inner += BOTBAR.html(rel, code, version_of, TOOLBY)
    # ---- END ledger P5
    sm = code or next((c for c in I18N.codes() if i18n.get(c)["tag"] == lang), "en")
    PUBLISHED_SEEN[rel] = first_pub  # ---- seo-schema S4: only pages that are written
    return dict(rel=rel, url=url, code=code, sitemap=sm, modified=modified, title=title, desc=desc, listed=listed,
                version=version_of, parts=(
        f'<!DOCTYPE html><html lang="{hl}"{dr} data-base="{C.BASE}" data-site="{C.SITE}" data-rateq="{C.RATE_QTR['end']}|{C.RATE_QTR['label']}"',
        f'><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{E(url)}">'
        f'<meta property="og:type" content="website"><meta property="og:site_name" content="{C.SITE_NAME}">'
        f'<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">'
        f'<meta property="og:url" content="{E(url)}"><meta property="og:locale" content="{lang.split("-")[0]}_IN">'
        f'{SHARE_META}{THEME_META}{THEME_JS}'
        f'<link rel="icon" href="{ASSETS["favicon.svg"]}" type="image/svg+xml">'
        f'<link rel="manifest" href="{C.BASE}manifest.webmanifest"><link rel="apple-touch-icon" sizes="180x180" href="{C.BASE}assets/apple-touch-icon.png">{pre}'
        f'<link rel="stylesheet" href="{ASSETS["site.css"]}">',
        f'{head}{ldj}</head>'
        f'<body>{inner}{js}</body></html>\n'))


# ---- BEGIN seo-schema S3/S9 share image, theme colours, first-published dates
# One share image for every page (static/og-default.png, drawn by `python3 icons.py og`), absolute as crawlers need it.
SHARE_META = (f'<meta property="og:image" content="{seo.OG_IMAGE}"><meta property="og:image:type" content="image/png">'
              f'<meta property="og:image:width" content="{seo.OG_W}"><meta property="og:image:height" content="{seo.OG_H}">'
              f'<meta property="og:image:alt" content="{E(seo.OG_ALT)}"><meta name="twitter:card" content="summary_large_image">')
# The browser bar before site.js runs: the light or dark page background by the system setting; site.js paintMeta()
# then sets both to the mode in use.
THEME_META = ('<meta name="theme-color" content="#F5F0E6" media="(prefers-color-scheme: light)">'
              '<meta name="theme-color" content="#14120F" media="(prefers-color-scheme: dark)">')
PUBLISHED_FILE = HERE / "data" / "published.json"
# rel -> the date a page was first built: seeded once from each page's dateModified, new pages get their first build's
# date; dateModified stays the page's checked date (seo.graph() keeps datePublished at or before it).
PUBLISHED = json.loads(PUBLISHED_FILE.read_text(encoding="utf-8")) if PUBLISHED_FILE.exists() else {}
PUBLISHED_SEEN = {}


def save_published():
    """Adds this build's new pages to data/published.json; existing dates never change, pages no longer built stay."""
    new = {k: v for k, v in PUBLISHED_SEEN.items() if k not in PUBLISHED}
    if new or not PUBLISHED_FILE.exists():
        allp = dict(sorted({**PUBLISHED, **new}.items()))
        PUBLISHED_FILE.write_text("{\n" + ",\n".join(f" {json.dumps(k)}: {json.dumps(v)}" for k, v in allp.items())
                                  + "\n}\n", encoding="utf-8")
        PUBLISHED.update(new)
# ---- END


def _emit(d, alts, langs):
    rel = d["rel"]
    a, b, c = d["parts"]
    write(rel + ("index.html" if rel == "" or rel.endswith("/") else ""), a + langs + b + alts + c)
    if d["code"] and d["version"] is not None:
        LANG_PAGES.append((d["code"], rel, *d["listed"]))
    if not rel.startswith("embed/") and not rel.startswith("offline/"):  # embeddable widgets are noindex and stay out of the sitemap
        SITEMAP.append((d["url"], d["modified"]))
        SITEMAP_LANG[d["url"]] = d["sitemap"]
        PAGE_INFO[d["url"]] = (d["title"], d["desc"])


LANG_PAGES = []  # (code, rel, title, description) of every published language version of an English page
SITEMAP_LANG = {}  # url -> the language whose sitemap lists it (sitemap-<code>.xml)


SITEMAP = []
PAGE_INFO = {}  # url -> (title, description) of every page in the sitemap; llms.txt lists those it has no other line for


def write(rel, text):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def jdump(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


def date_words(iso):
    """2026-12-08 -> 8 December 2026."""
    return f"{int(iso[8:])} {MONTHS[int(iso[5:7]) - 1]} {iso[:4]}"


def nw(text):
    """Escape a heading and keep its last two words on one line."""
    t = E(text)
    i = t.rfind(" ")
    return t if i < 0 or len(t) - i > 12 else t[:i] + "&nbsp;" + t[i + 1:]


def crumb(*parts):
    bits = [f'<a href="{C.BASE}">{C.SITE_NAME}</a>']
    for href, label in parts:
        bits.append("<span>/</span>")
        bits.append(f'<a href="{href}">{E(label)}</a>' if href else f"<span>{E(label)}</span>")
    return f'<nav class="crumb" aria-label="Breadcrumb">{"".join(bits)}</nav>'


def ask_links(prompt):
    return (f'<a class="btn ghost small" target="_blank" rel="noopener" href="https://claude.ai/new?q={quote(prompt)}">Open in Claude</a>'
            f'<a class="btn ghost small" target="_blank" rel="noopener" href="https://chatgpt.com/?q={quote(prompt)}">Open in ChatGPT</a>')


# ---------------------------------------------------------------- prompts and Markdown

def home_prompt():
    return (f"Read {C.SITE}/breaks.md, the list of every income-tax break in India for tax year 2026-27. "
            "I'll attach last year's ITR, my Form 16 (now Form 130) and my AIS; if they aren't attached, ask me for them, "
            "or for the figures you need, before you start. First tell me whether the old or the new regime is cheaper for me. "
            "Then tell me which breaks apply to me, what each is worth on my numbers and which have a deadline, and when "
            "(many end on 31 March 2027, the last day of the tax year). "
            "For each one that fits, open its page (the .md link on its line) and use its steps, what you need and what to watch "
            "out for to tell me exactly what to do and by when. Never count two that share a limit twice (80C's ₹1.5 lakh covers "
            "many), and say what you would need to know to be sure.")


def do_prompt(b):
    return (f"Help me use this tax break for tax year 2026-27 in India: {b['name']}. Its rules are at {b['mdurl']}. "
            "I'll attach last year's ITR, my Form 16 (now Form 130) and my AIS; if they aren't attached, ask me for the figures "
            "you need. Tell me whether it applies to me and in which regime, and what it's worth on my numbers. Then take me "
            "through each step, write anything I need to send to my employer, bank or CA, and tell me what to keep as proof. "
            "Say what you would need to know to be sure.")


def md_line(b):
    worth = f" Up to {inr(b['upto'])} {per(b)} {b['basis']}." if b["upto"] else ""
    dl = (" Timing: at a sale, a job change or retirement." if b["dl"] == "event"
          else f" Deadline: {C.DEADLINES[b['dl']]['label']}." if b["dl"] else "")
    ended = " (Ended.)" if b["ended"] else ""
    return (f"- **{b['name']}** ({law_tag(b) or 'no section of its own'}{'' if b['gst'] else '; ' + C.REGIMES[b['regime']][0]}): {b['line']}{worth}{dl}{ended} "
            f"{b['mdurl']}")


def break_md(b):
    L = [f"# {b['name']}", "", b["lede"], ""]
    L.append(f"- Worth: {(worth_line(b) + (' ' + worth_math(b) if worth_math(b) else '')) or ('Depends on your numbers' + (', ' + b['basis'] if b['basis'] else '') + '.')}")
    L.append(f"- Deadline: {dl_answer(b)}")
    if not b["gst"]:
        L.append(f"- Regime: {C.REGIMES[b['regime']][1]}.")
    L.append(f"- Kind: {kind_tag(b)}. Done by: {C.BY[b['by']][0]}.")
    L.append(f"- For: {who_sentence(b)}")
    L.append(f"- Law: {law_sentence(b)}")
    name, url = C.SOURCES[b["src"]]
    L.append(f"- Check it at: {name}, {url}")
    if b["newflag"]:
        L.append(f"- Changed for 2026-27: {b['changed']}")
    if b["ended"]:
        L.append("- Status: ended.")
    if b.get("refs"):
        L.append("- Sources: " + "; ".join(f"{n}, {u}" for n, u in b["refs"]) + f" (checked {b['checked']})")
    L += ["", "## How to do it", ""]
    L += [f"{i}. **{t}**: {d}" for i, (t, d) in enumerate(b["steps"], 1)]
    L += ["", "## What you need", ""] + [f"- {x}" for x in b["need"]]
    L += ["", "## Watch out for", ""] + [f"- {x}" for x in b["watch"]]
    L += ["", f"Page: {b['abs']}. Tax year 2026-27, updated {C.UPDATED_WORDS}. Information, not advice."]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- home page

def state_payload():
    out = {}
    for code, name in C.STATES.items():
        st = S.get(code, {})
        out[code] = {
            "n": name, "slug": state_slug(name),
            "rows": [{"name": r["name"], "line": r["line"], "kind": r["kind"], "dl": r.get("dl", "")}
                     for r in st.get("rows", [])],
            "notes": {k: v for k, v in st.get("notes", {}).items() if k in BYSLUG},
        }
    return out


def state_slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


# ---- BEGIN ledger P2: the home page's search band, six icon cards and the common tax breaks
# Shown first on the home page: breaks most people can use, most common first (not the biggest amounts). Name, regime
# and figure come from each break's own data; this list only picks and orders them.
TOP_BREAKS = ("section-80c", "health-insurance-80d", "home-loan-interest-24b", "nps-extra-50000", "hra-exemption",
              "standard-deduction", "rebate-87a-new-regime", "employer-nps-contribution", "parents-health-insurance-80d",
              "ltcg-exemption-on-shares")
# Line drawings for the icon cards here and on each language's own page (tools/languages.py), by calculators group.
CARD_ICONS = {
    "salary": '<rect x="2.5" y="6" width="19" height="12" rx="1.5"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5v5M18 9.5v5"/>',
    "filing": '<path d="M6 2.5h8.5L19 7v14.5H6z"/><path d="M14 2.5V7.5h5M9.5 14l2 2 3.8-4"/>',
    "invest": '<path d="M3.5 3.5v17h17"/><path d="m7 15 4-4.5 3 3 5.5-6.5M15.5 7h4v4"/>',
    "money": '<path d="m3 11.5 9-8 9 8M5.5 9.5v11h13v-11"/><path d="M10 20.5v-6h4v6"/>',
    "business": '<rect x="2.5" y="7.5" width="19" height="12.5" rx="1.5"/><path d="M8.5 7.5v-3h7v3M2.5 13h19M12 11.5v3"/>',
    "family": '<circle cx="8.5" cy="7.5" r="3"/><circle cx="17" cy="10" r="2.3"/><path d="M2.5 20v-2.5a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4V20M17.5 15.2h.8a3.2 3.2 0 0 1 3.2 3.2V20"/>',
}
FIND_ICON = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
             '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>')


def icon_card(group, href, name, line=""):
    """One icon card. name and line are HTML."""
    return (f'<a href="{href}"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{CARD_ICONS[group]}</svg><b>{name}</b>'
            + (f'<span>{line}</span>' if line else "") + '</a>')


def home_cards():
    six = (("salary", "Salary", "Pay, HRA, in-hand"), ("filing", "Tax filing", "Returns and notices"),
           ("invest", "Investments", "Shares, funds, gains"), ("money", "Home loan", "EMI, interest, rent"),
           ("business", "Business", "Freelance and GST"), ("family", "Family", "Seniors, retirement"))
    return ('<nav class="hcards" aria-label="Calculators by subject">'
            + "".join(icon_card(g, f"{C.BASE}calculators/{GROUPS[g][1]}/", E(n), E(d)) for g, n, d in six) + '</nav>')


def top_breaks():
    li = ""
    for slug in TOP_BREAKS:
        b = BYSLUG[slug]
        assert not b["ended"], f"TOP_BREAKS: {slug} has ended"
        amt = f'<i>up to</i><strong>{inr(b["upto"])}</strong>' if b["upto"] else f'<em>{E(re.sub("<[^>]*>", "", short_amount(b)))}</em>'
        li += (f'<li><a href="{b["url"]}"><span><b>{E(b["name"])}</b><i>{E(C.REGIMES[b["regime"]][0])}</i></span>'
               f'<span class="ta">{amt}</span></a></li>')
    return (f'<section class="top10" aria-labelledby="top10h"><h2 id="top10h">Top {len(TOP_BREAKS)} tax breaks</h2>'
            f'<p class="sub">The common ones, with the most each can save in a year at the 30% slab plus cess.</p><ol>{li}</ol></section>')
# ---- END ledger P2


def build_home():
    n_open = len(OPEN)
    counts = {k: sum(1 for b in OPEN if b["dl"] == k) for k in C.DEADLINES}
    changed = sum(1 for b in OPEN if b["newflag"])
    pts = [[b["slug"], b["short"], b["upto"]] for b in FIG]
    pick = next((s for s in ("section-80c", "80c", "80c-deductions", "ppf", "employer-nps-contribution") if s in BYSLUG
                 and BYSLUG[s]["upto"]), pts[len(pts) // 3][0] if pts else "")
    data = {"pts": pts, "pick": pick, "states": state_payload(),
            "deadlines": {k: v["label"] for k, v in C.DEADLINES.items()},
            "base": C.BASE, "tools": sorted(t["slug"] for t in TOOLS)}
    # "Coming up in the next 30 days" (home.js soon()): the tax calendar's rows, GST left out, less the one the
    # 31 December card already shows. home.js keeps those within 30 days of today (India time).
    from tools import tax_calendar as TCAL
    pick_do = {"mar31-80c": 1, "itr12-ty2627": 2, "forms-before-itr": 1}  # first sentence is not the thing to do
    def soon_row(x):
        k, slug, text = x["link"] or ("page", "calendar", "Tax calendar")
        href = BYSLUG[slug]["url"] if k == "break" else f"{C.BASE}{slug}/"
        do = re.split(r"(?<=\.)\s+", x["what"])[pick_do.get(x["id"], 0)]
        do = do if len(do) <= 140 else do.split(": ")[0].rstrip(".") + "."
        day = lambda t: re.sub(r"\btoday\b", "that day", t.replace("before today", "by then"))  # rows read on the day
        return [x["iso"], day(x["title"]), day(do) if 20 <= len(do) <= 140 else "", href, text, 1 if x["approx"] else 0]
    data["soon"] = [soon_row(x) for x in TCAL.items() if x["kind"] != "gst" and x["iso"] >= TCAL.TODAY
                    and not (x["iso"] == C.DEADLINES["dec31"]["iso"] and (x["link"] or (0, ""))[1] == "belated-return-2025-26")]
    soon = (f'<section class="soon" id="soon" hidden aria-labelledby="soonh"><div class="sec"><h2 id="soonh">Coming up in '
            f'the next 30 days</h2><span><a href="{C.BASE}calendar/">Full tax calendar</a></span></div><ol id="soonl"></ol></section>')

    rail = [f'<button class="today" data-when=""><em>Today</em><b>{n_open}</b><span>open breaks</span></button>']
    for k, d in C.DEADLINES.items():
        days = f'<i data-days="{d["iso"]}"></i>' if d["iso"] and k != "itr" else ""
        gone = f'<i data-from="{day_after(d["iso"])}" hidden>, passed</i>' if k in ("dec15", "dec31") else ""
        rail.append(f'<button data-when="{k}" aria-pressed="false"><em>{E(d["label"])}</em><b>{counts[k]}</b>'
                    f'<span>{E(d["rail"])}{days}{gone}</span></button>')

    states = "".join(f'<option value="{c}">{E(n)}</option>' for c, n in sorted(C.STATES.items(), key=lambda x: x[1]))
    used_w = {w for b in OPEN for w in b["who"]}
    keys = "".join(f'<button class="key" data-who="{k}" aria-pressed="false"><i></i>{E(v[0])}</button>'
                   for k, v in C.WHO.items() if k in used_w)

    def grp(title, f, opts):
        bs = "".join(f'<button class="opt{" on" if not v else ""}" data-f="{f}" data-v="{v}">{E(lbl)}</button>'
                     for v, lbl in opts)
        return f'<div class="grp"><b>{title}</b><div>{bs}</div></div>'
    panel = (
        grp("Kind", "k", [("", "Any")] + list(C.KINDS.items()))
        + grp("Done by", "h", [("", "Any")] + [(k, l) for k, l in (("Y", "You"), ("E", "Employer"), ("C", "CA"), ("L", "Lawyer"))
                                          if any(b["by"] == k for b in OPEN)])
        + grp("When", "w", [("", "Any")] + [(k, ("By " + d["label"]) if d["iso"] else d["label"])
                                          for k, d in C.DEADLINES.items()] + [("any", "Any time")])
        + grp("Worth up to", "v", [("", "Any"), ("big", "₹1 lakh+"), ("mid", "₹10,000 to ₹1 lakh"),
                                   ("small", "Under ₹10,000"), ("dep", "Depends")])
        + '<div class="grp"><b>Show</b><div><button class="tog" data-t="n" aria-pressed="false"><s></s>Changed for 2026-27</button>'
          '<button class="tog" data-t="o" aria-pressed="false"><s></s>Hide ended</button>'
          '<button class="tog" data-t="c" aria-pressed="false"><s></s>Has a calculator<i class="tc"></i></button>'
          '<button class="tog" data-t="m" aria-pressed="false"><s></s>Saved only<i class="tc"></i></button></div></div>'
    )
    tcount = {k: sum(1 for b in OPEN if b["topic"] == k) for k in C.TOPICS}
    topics = f'<button class="on" data-cat="all">All<sup>{n_open}</sup></button>' + "".join(
        f'<button data-cat="{k}">{E(v[0])}<sup>{tcount[k]}</sup></button>' for k, v in C.TOPICS.items() if tcount[k])

    myths = ""
    if MYTHS:
        def my(m):
            src = f"<i>{E(m['law'])}</i>"
            # BEGIN round-60 business-structure: a myth may link to the calculator that works it out (m["tool"]).
            if m.get("tool"):
                src += f' <a class="lnk" href="{C.BASE}{m["tool"]}/">Compare the tax</a>'
            # END round-60 business-structure
            return f'<div class="my">{X_MARK}<div><b>{E(m["claim"])}</b><span>{E(m["truth"])}</span>{src}</div></div>'
        first, rest = MYTHS[:6], MYTHS[6:]
        more = f'<details><summary>Show all {len(MYTHS)}</summary>{"".join(my(m) for m in rest)}</details>' if rest else ""
        myths = (f'<section class="myths" id="myths"><div class="sec"><h2>Sold as tax-saving, but it doesn’t work</h2>'
                 f'<span>{len(MYTHS)} claims</span></div><p class="sub">What gets pitched on WhatsApp, Instagram and by '
                 f'agents, and what the law actually says.</p><div class="plate sheet">{"".join(my(m) for m in first)}'
                 f'{more}</div></section>')

    faq = [
        ("What counts as a tax break?",
         "Anything a person or a small business in India can choose that lowers income tax, delays it, or avoids interest and "
         "penalties: a deduction, tax-free income, a rebate, a lower rate, or a deadline that matters. A few GST choices for "
         "freelancers and small businesses are here too."),
        ("Old regime or new: which does this cover?",
         "Both. Every row says whether it works in the new regime, the default, or only in the old one. Most deductions need "
         "the old regime. The calculator shows which regime is cheaper on your salary."),
        ("What does “up to” mean?",
         "The most it can save in one year at the 30% slab plus 4% cess, before surcharge, unless the row names another rate. "
         "The line under the figure says what it is worked on."),
        ("Why no total?",
         "Many share a limit or rule each other out. 80C alone covers PPF, ELSS, EPF, life cover, tuition and home-loan "
         "principal under one ₹1.5 lakh cap, so adding them up would be false. Your own total needs your return."),
        ("Why does each break show two section numbers?",
         "The Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026 and renumbered almost everything. Rows show the "
         "old number everyone knows and the new one where it has been checked. Search works with either, and the section "
         "finder maps them."),
        ("Do I need an account?",
         "No. Everything is free to read. Your list stays in this browser; My list gives you a link to open it on your phone "
         "or to send to family or your CA, and you can share it on WhatsApp."),
        ("Who checks it?",
         "Every row names its section and an official place to check it. It is information, not advice: for your own "
         "return, ask a chartered accountant."),
    ]
    faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)

    full_list = (  # ledger P2: folded under "See all", open for a link or saved filters that point into it (home.js)
        f'<div class="stick"><div class="fx" id="fx"><div class="w"><div class="row">'
        f'<label class="q"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
        f'aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>'
        f'<input id="q" type="search" placeholder="Search: 80C, HRA, NPS, section 54, ELSS" aria-label="Search the breaks"></label>'
        f'<select id="rg" aria-label="Your regime"><option value="">Any regime</option>'
        f'<option value="new">New regime</option><option value="old">Old regime</option></select>'
        f'<select id="st" aria-label="Your state"><option value="">All India</option>{states}</select>'
        f'<select id="sort" aria-label="Sort"><option value="worth">Worth most first</option>'
        f'<option value="soon">Soonest deadline</option><option value="az">A to Z</option>'
        f'<option value="sec">By section</option></select>'
        f'<button class="more" id="more" aria-expanded="false">More filters <b id="nf"></b></button></div></div></div>'
        f'<div class="w" id="list"><div class="who"><b>Who you are</b>{keys}</div>'
        f'<div class="panel" id="panel">{panel}</div><div class="topics" id="topics">{topics}</div>'
        f'<div class="res" id="res"><span id="rtext"><b>{n_open}</b> of {n_open} breaks, worth most first.</span>'
        f'<span class="acts"><button class="lnk" id="clear" hidden>Clear filters</button>'
        f'<button class="lnk" data-copy="list">Copy this list for my agent</button>'
        f'<a class="lnk" id="mylk" href="{C.BASE}my-list/">My saved breaks (<b>0</b>)</a></span></div>'
        f'<div class="plate sheet" id="rows"><div id="stsec" hidden></div><div class="head"><span>On the scale</span>'
        f'<span>Break</span><span>Most it saves</span></div><div id="fed">{"".join(row(b) for b in BR)}</div></div>'
        f'<p class="none" id="nothing" hidden>Nothing matches. Try fewer filters, a section like 80C, or a plainer word.</p>'
        f'<p class="tags" style="margin-top:16px">Figures are for tax year {C.TAX_YEAR} under the Income-tax Act, 2025, at the '
        f'30% slab plus 4% cess unless the row says otherwise, before surcharge. Information, not advice.</p></div></div>'
    )
    prompt = home_prompt()
    body = (
        # ---- BEGIN ledger P2: search, deadline line, cards, common breaks, then the full list folded in <details>
        f'<main><section class="hband dark" id="find"><div class="w"><form class="hf" action="{C.BASE}calculators/" method="get" role="search">'
        f'<label for="hq">What do you want to work out?</label><div class="hfb">{FIND_ICON}'
        f'<input id="hq" name="q" type="search" placeholder="Try HRA, 80C, gratuity, GST" autocomplete="off" enterkeyhint="search">'
        f'</div></form>'
        f'<div id="hres" class="hres" hidden></div><p id="hsay" class="vh" role="status"></p>'
        f'<h1>Every way to save income tax in India, <span>{C.FY_LABEL}</span></h1>'
        f'<p>{n_open} tax breaks and <a href="{C.BASE}calculators/">{len(hub_entries())} free calculators</a> for tax year {C.TAX_YEAR}.</p></div></section>'
        f'<div class="w">{deadline_card(short=True)}{home_cards()}{top_breaks()}</div>'
        f'<details class="all220" id="all220"><summary><span class="btn"><span class="so">See all {n_open}</span>'
        f'<span class="sc">Hide the full list</span></span></summary>{full_list}</details>'
        f'<div class="w"><section class="hplan"><h2 class="h2p">Plan your own tax saving</h2>'
        f'<p class="lede">All {n_open} ways to pay less income tax in India for tax year {C.TAX_YEAR}, each with what it can '
        f'save, its deadline, whether it works in the new regime and the law it comes from. Pick your state for its own, '
        f'and use the <a href="{C.BASE}calculators/">{len(hub_entries())} free calculators</a> to work out your own figures. '
        f'<span{MAR31_UNTIL}>{counts["mar31"]} have to be done by 31 March.</span>'
        f'<span{MAR31_FROM}>Tax year 2026-27 ended on 31 March 2027. The same steps apply for 2027-28, by 31 March 2028.</span></p>'
        f'<p class="hctas"><a class="btn small" href="{C.BASE}tax-saving-plan/">Plan my tax saving</a>'
        f'<a class="btn small" href="{C.BASE}march-tax-saver/"{MAR31_UNTIL}>How much room is left before 31 March</a>'
        f'<a class="btn small" href="{C.BASE}tax-saving-plan/"{MAR31_FROM}>Plan next year’s tax saving</a></p>'
        f'<p class="go2"><a href="{C.BASE}salary-simulator/">Salaried? See the most you can save on your salary</a>'
        f' <span aria-hidden="true">&middot;</span> <a href="{C.BASE}professional-tax-planning/">Plan the whole year in depth</a>'
        + (f' <span aria-hidden="true">&middot;</span> <a href="{C.BASE}i-just/">Something changed? What to do about tax</a>'
           if "i-just/" in EXTRA_RELS else "")  # R60 F15 i-just: add-only
        + f'</p>'
        f'<section id="hcont" hidden><div class="sec"><h2>Pick up where you left off</h2>'
        f'<span><a href="{C.BASE}my/">All your saved calculators</a></span></div>'
        f'<div class="tcards" id="hcontl"></div></section>'
        f'{soon}'
        # ---- END ledger P2
        f'<div class="plate scale"><header><b>What each can save in a year, at the 30% slab plus cess</b>'
        f'<span id="rcount">{len(FIG)} breaks with a figure.</span></header>'
        f'<div class="ruler"><svg id="rsvg" role="img" aria-label="Every break with a figure, on one rupee scale"></svg></div></div>'
        f'<div class="rail" role="group" aria-label="Deadlines">{"".join(rail)}</div></section></div>'
        f'<div class="w"><section class="vs" id="regime"><div class="sec"><h2>Old regime or new?</h2>'
        f'<span><a href="{C.BASE}old-vs-new/">Work it out on your salary</a></span></div><div class="grid"><div>'
        f'<p class="sub">The new regime is the default, with lower rates and no tax up to ₹12 lakh of taxable income. Most '
        f'deductions on this list only work in the old regime, so the old one wins only once your deductions pass a '
        f'break-even point, and that point moves with your salary.</p>'
        f'<p class="sub">Salaried people choose each year, in the return. With business income you get to leave the new '
        f'regime once and come back once, so choose with care.</p>'
        f'<div class="acts2"><a class="btn" href="{C.BASE}old-vs-new/">Compare on my salary</a>'
        f'<a class="btn ghost" href="{C.BASE}salary-simulator/">See the most I can save</a>'
        f'<a class="btn ghost" href="{C.BASE}professional-tax-planning/">Plan in depth</a></div></div>'
        f'<table class="be"><thead><tr><th>Salary</th><th>Tax, new regime</th><th>Old regime wins once deductions pass</th>'
        f'</tr></thead><tbody>{be_rows()}</tbody></table></div>'
        f'<p class="small">Salary for one person under 60, with the standard deduction in each regime; deductions are those '
        f'beyond it, such as 80C, 80D, NPS, HRA and home-loan interest. Includes 4% cess.</p></section>{salary_strip()}{myths}</div>'
        f'<section class="band dark" id="agent" style="margin-top:56px"><div class="w"><h2 class="big">Hand it to your agent</h2>'
        f'<p class="muted" style="max-width:640px;margin:0;font-size:18px">Paste this into Claude, ChatGPT or whatever you use, '
        f'with last year’s ITR attached. The filters you picked above come with it.</p>'
        f'<div class="code" id="promptBox" style="max-width:760px;margin-top:24px">{E(prompt)}</div>'
        f'<div class="acts2" style="margin-top:14px"><button class="btn" data-copy="prompt">Copy the prompt</button>'
        f'<a class="btn ghost" id="openC" target="_blank" rel="noopener" href="https://claude.ai/new?q={quote(prompt)}">Open in Claude</a>'
        f'<a class="btn ghost" id="openG" target="_blank" rel="noopener" href="https://chatgpt.com/?q={quote(prompt)}">Open in ChatGPT</a>'
        f'<button class="btn ghost" data-copy="list">Copy this list as Markdown</button></div>'
        f'<p class="muted" style="margin:12px 0 0;font-size:14.5px">Claude opens with the prompt filled in; ChatGPT sends it, then '
        f'asks for your documents. Each break that fits comes with its steps.</p>'
        f'<p class="muted" style="margin:18px 0 0">The whole list as Markdown and JSON, for an agent that reads links: '
        f'<a href="{C.BASE}agent/">every file</a>.</p></div></section>'
        f'<section class="band"><div class="w faq"><h2 class="big" style="font-size:32px">Questions</h2>{faq_html}</div></section></main>'
        f'<script type="application/json" id="tb-data">{jdump(data)}</script>'
    )
    ld = {"@context": "https://schema.org", "@type": "WebSite", "name": C.SITE_NAME, "url": C.SITE + "/",
          "description": f"Every income-tax break in India for tax year {C.TAX_YEAR}.", "inLanguage": "en-IN"}
    # ---- BEGIN seo-eeat OP-8: the home page links the about page (how figures are checked), English home only
    en_only("", '</p></div></div></details><div class="w"><section class="hplan">',
            f' <a href="{C.BASE}about/">How we check these figures</a>.')
    # ---- END
    page("", f"Save income tax: all {n_open} tax breaks, {C.FY_LABEL} | {C.SITE_NAME}",  # seo-titles OP-11
         f"All {n_open} ways to pay less income tax in India for {C.TAX_YEAR}: what each saves, its deadline, old or new "
         f"regime, and its section in the 1961 and 2025 Acts. {changed} changed this year.",
         body, scripts=("home.js", "mylist.js"), ld=ld)


# ---------------------------------------------------------------- a break's own page

def dial(b):
    if b["ended"]:
        return '<div class="dial"><small>Status</small><b class="word">Ended</b><p>It no longer works for 2026-27.</p></div>'
    if not b["upto"]:
        word = "Tax-free later" if b["kind"] == "Tax-free later" else "Depends"
        sub = E(b["basis"]) if b["basis"] else "on your own numbers."
        return f'<div class="dial"><small>Most it saves</small><b class="word">{word}</b><p>{sub}</p></div>'
    ticks = "".join(f"M{pos(x['upto']) * 600:.1f} 26v10" for x in FIG if x is not b)
    x = pos(b["upto"]) * 600
    rw = rate_words(b["rate"], b["basis"])
    labels = "".join(f'<span style="left:{pos(v) * 100:.2f}%">{t}</span>'
                     for v, t in ((1e3, "₹1,000"), (1e4, "₹10k"), (1e5, "₹1 lakh"), (1e6, "₹10 lakh"), (1e7, "₹1 crore")))
    return (f'<div class="dial"><small>Most it saves, {per(b)}</small><b>{inr(b["upto"])}</b>'
            f'<p>{E(b["basis"])}{", " + rw if rw else ""}, before surcharge. Number {b["rank"]} of the {len(FIG)} with a figure.</p>'
            f'<svg viewBox="0 0 600 42" preserveAspectRatio="none" aria-hidden="true"><path d="M0 36h600" stroke="#000" '
            f'stroke-width="1.4"/><path d="{ticks}" stroke="#585D65" stroke-width="1" opacity=".55"/>'
            f'<path d="M{x:.1f} 6V40" stroke="#FF4A00" stroke-width="3"/><path d="M{x - 6:.1f} 0h12l-6 8z" fill="#FF4A00"/></svg>'
            f'<div class="dl2">{labels}</div></div>')


def facts(b):
    src_name, src_url = C.SOURCES[b["src"]]
    f = [("Kind", E(kind_tag(b))), ("Done by", E(C.BY[b["by"]][0])),
         ("Deadline", E(dl_short(b) if b["dl"] else "None of its own"))]
    if not b["gst"]:
        f.append(("Regime", E(C.REGIMES[b["regime"]][1])))
    f.append(("For", E(", ".join(C.WHO[w][0] for w in b["who"]))))
    k = law_kind(b)
    if k == "gst":
        f.append(("The law", E(b["old"])))
    elif k == "finance":
        f.append(("The law", "Slab rates in the Finance Act"))
    elif k == "none":
        f.append(("The law", "No section of its own"))
    else:
        f.append(("Income-tax Act, 1961", E(cap(sec(b["old"])) + (", now omitted" if k == "omitted" else ""))
                  if b["old"] else "—"))
        f.append(("Income-tax Act, 2025", E(cap(sec(b["new"]))) if b["new"]
                  else "Not carried over" if k == "omitted" else "—" if b["ended"] else "Being checked"))
    f.append(("Check it at", f'<a href="{E(src_url)}" rel="noopener">{E(src_name)}</a>'))
    if len(f) % 2:
        f.append(("Last checked", E(date_words(b["checked"]))) if b.get("checked") else ("Updated", E(C.UPDATED_WORDS)))
    return '<dl class="facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in f) + "</dl>"  # seo-titles OP-5


def ask_box(b):
    if b["by"] == "E":
        qs = [("Is it in our salary structure, and can I opt in?", "Some perks need the company to offer them first."),
              ("When is the proof window, and what proof do you need?", "Usually January to March; miss it and you claim it in your return instead."),
              ("Will it show on my Form 130?", "That is the old Form 16; your return should match it.")]
        title, intro = "Asking HR or payroll?", "Three questions to ask before the year ends:"
    elif b["by"] in ("C", "L"):
        qs = [("What is the fee, all in, in rupees?", "For this and for filing your return, with GST on the fee."),
              ("What do you need from me, and by when?", "So nothing is late for the deadline above."),
              ("Who answers if a notice comes?", "Ask whether replying to an income-tax notice is included, and what it costs if not.")]
        who = "a CA" if b["by"] == "C" else "a lawyer"
        title, intro = f"Doing it with {who}?", "Three questions to ask anyone you talk to:"
    else:
        return ""
    lis = "".join(f"<li><b>{E(q)}</b><span>{E(a)}</span></li>" for q, a in qs)
    extra = ('<p class="small">You can check that a CA is a member on the ICAI website, icai.org.</p>'
             if b["by"] == "C" else "")
    return (f'<details class="find" id="find"><summary>{title}</summary><div class="fb"><p>{intro}</p>'
            f'<ol class="ask">{lis}</ol>{extra}</div></details>')


def refs_html(b):
    if not b.get("refs"):
        return ""
    li = "".join(f'<li><a href="{E(u)}" rel="noopener">{E(n)}</a></li>' for n, u in b["refs"])
    return (f'<section id="sources"><h2>Sources</h2><ul class="bullets">{li}</ul>'
            f'<p class="small">Last checked against these on {date_words(b["checked"])}.</p></section>')


_CALC_FOR = None


def calcs_for(b, n=3):
    """Calculators that list this break as one they touch, fewest-breaks-first so the closest match comes first."""
    global _CALC_FOR
    if _CALC_FOR is None:
        _CALC_FOR = {}
        for t in sorted(TOOLS, key=lambda t: (len(t.get("related", [])), t["order"], t["name"])):
            for r in t.get("related", []):
                _CALC_FOR.setdefault(r, []).append(t)
    return _CALC_FOR.get(b["slug"], [])[:n]


# A guide's own calculator, for the button under its lede. Only obvious one-to-one pairs: the calculator works out the
# very figure the guide is about. Everything else keeps the "Work out your own figure" list further down the page.
GUIDE_CALC = {
    "hra-exemption": ("hra-calculator", "HRA exemption"),
    "hra-and-home-loan-together": ("hra-calculator", "HRA alongside a home loan"),
    "pay-rent-to-your-parents": ("rent-to-parents-calculator", "saving from rent paid to parents"),
    "gratuity": ("gratuity-calculator", "tax-free gratuity"),
    "leave-encashment": ("leave-encashment-calculator", "tax-free leave encashment"),
    "home-loan-interest-24b": ("home-loan-tax-calculator", "home-loan tax saving"),
    "section-80c": ("tax-saving-plan", "80C tax-saving plan"),
    "health-insurance-80d": ("health-insurance-80d-calculator", "80D deduction"),
    "parents-health-insurance-80d": ("health-insurance-80d-calculator", "80D deduction for parents"),
    "education-loan-interest-80e": ("education-loan-80e-calculator", "80E deduction"),
    "electric-vehicle-loan-interest-80eeb": ("ev-tax-benefit-calculator", "EV loan tax saving"),
    "disabled-dependant-80dd": ("disability-deduction-calculator", "80DD deduction"),
    "own-disability-80u": ("disability-deduction-calculator", "80U deduction"),
    "ppf": ("ppf-calculator", "PPF maturity"),
    "nsc": ("nsc-calculator", "NSC interest"),
    "elss": ("elss-calculator", "ELSS saving"),
    "tax-saver-fd": ("tax-saver-fd-calculator", "tax-saver FD return"),
    "sukanya-samriddhi": ("sukanya-samriddhi-calculator", "Sukanya Samriddhi maturity"),
    "senior-citizens-savings-scheme": ("scss-calculator", "SCSS interest"),
    "nps-extra-50000": ("nps-calculator", "NPS deduction"),
    "employer-nps-contribution": ("employer-nps-calculator", "employer NPS saving"),
    "nps-vatsalya": ("nps-vatsalya-calculator", "NPS Vatsalya saving"),
    "advance-tax": ("advance-tax-calculator", "advance tax instalments"),
    "relief-for-salary-arrears": ("salary-arrears-relief-calculator", "arrears relief"),
    "marginal-relief-12-lakh": ("marginal-relief-calculator", "marginal relief"),
    "updated-return": ("updated-return-calculator", "updated-return tax"),
    "epf-withdrawal-after-five-years": ("epf-withdrawal-tax-calculator", "EPF withdrawal tax"),
    "life-insurance-maturity": ("life-insurance-maturity-tax-calculator", "tax on the maturity amount"),
    "family-pension-deduction": ("family-pension-tax-calculator", "family pension tax"),
    "car-from-your-employer": ("company-car-perquisite-calculator", "company car perquisite"),
    "gifts-from-relatives": ("gift-tax-calculator", "tax on gifts"),
    "presumptive-tax-for-small-business": ("presumptive-tax-calculator", "presumptive income"),
    "presumptive-tax-for-professionals": ("presumptive-tax-calculator", "presumptive income"),
    "gst-composition-scheme": ("gst-composition-calculator", "composition-scheme GST"),
    "gst-input-tax-credit": ("gst-itc-calculator", "input tax credit"),
    "tax-loss-harvesting": ("tax-loss-harvesting-calculator", "tax-loss harvesting saving"),
    "buyback-taxed-as-capital-gains": ("buyback-tax-calculator", "buyback tax"),
    "minor-child-income-1500": ("child-income-clubbing-calculator", "child income clubbing"),
    "huf-as-a-separate-taxpayer": ("huf-tax-calculator", "HUF tax"),
    "rnor-status-on-return": ("rnor-calculator", "RNOR status"),
    "lower-tds-when-an-nri-sells-property": ("nri-property-tds-calculator", "TDS on an NRI property sale"),
    "dtaa-relief-and-foreign-tax-credit": ("foreign-tax-credit-calculator", "foreign tax credit"),
    "esop-tax-deferral-at-startups": ("esop-tax-calculator", "ESOP tax"),
    "sovereign-gold-bonds-at-maturity": ("gold-tax-calculator", "gold bond tax"),
    "tcs-on-foreign-remittances": ("tcs-calculator", "TCS on a remittance"),
    "nre-and-fcnr-interest": ("nre-nro-calculator", "NRE and NRO interest tax"),
    "ulip-maturity": ("life-insurance-maturity-tax-calculator", "ULIP maturity tax"),
    "belated-return-2025-26": ("late-filing-fee-calculator", "late filing fee"),
    "revised-return-2025-26": ("revised-return-checker", "correction route"),
    "choose-the-cheaper-regime": ("income-tax-calculator", "tax under both regimes"),
    "standard-deduction": ("income-tax-calculator", "tax after the standard deduction"),
    "carry-forward-losses": ("loss-carry-forward-register", "carried-forward losses"),
    "check-ais-and-form-26as": ("ais-matcher", "AIS and Form 26AS gaps"),
    "claim-a-tds-refund": ("refund-estimator", "TDS refund"),
    "employer-pf-contribution": ("epf-calculator", "EPF balance"),
    "epf-and-vpf": ("epf-calculator", "EPF and VPF balance"),
    "gifts-to-adult-children": ("gift-tax-calculator", "tax on gifts to children"),
    "inherited-property": ("property-capital-gains-calculator", "gain on inherited property"),
    "property-bought-before-2001": ("property-capital-gains-calculator", "gain on property bought before 2001"),
    "long-term-holding-periods": ("capital-gain-type-finder", "holding period"),
    "meal-vouchers": ("employer-perks-tax-checker", "tax on meal vouchers"),
    "gifts-from-your-employer": ("employer-perks-tax-checker", "tax on gifts from your employer"),
    "interest-free-loans-from-your-employer": ("employer-perks-tax-checker", "perquisite on an employer loan"),
    "restructure-your-ctc": ("salary-structure-optimiser", "best salary structure"),
    "presumptive-tax-for-goods-vehicles": ("presumptive-tax-calculator", "presumptive income"),
    "specified-diseases-80ddb": ("disability-deduction-calculator", "80DDB deduction"),
    "foreign-tax-credit-on-rsus": ("foreign-tax-credit-calculator", "foreign tax credit on RSUs"),
    "hold-esop-shares-for-long-term-rates": ("esop-tax-calculator", "tax on selling ESOP shares"),
    "gst-registration-threshold": ("gst-registration-checker", "GST registration need"),
    "export-services-under-lut": ("gst-export-checker", "export status under GST"),
    "pay-msme-suppliers-within-45-days": ("msme-payment-tracker", "MSME payment deadlines"),
    "cash-payment-limits": ("cash-rules-checker", "cash limit check"),
    "partner-salary-and-interest-from-a-firm": ("partner-remuneration-calculator", "partners’ pay and interest a firm can deduct"),
    "rent-without-hra-80gg": ("hra-calculator", "80GG deduction"),
    "additional-depreciation-on-new-machinery": ("business-capex-tax-calculator", "tax saved by additional depreciation"),
    "capital-spending-of-specified-businesses": ("business-capex-tax-calculator", "tax saved by the section 46 write-off"),
    "donations-80g": ("donation-deduction-calculator", "80G deduction"),
    "relief-funds-80g": ("donation-deduction-calculator", "deduction for relief fund donations"),
    "political-donations-80ggc": ("donation-deduction-calculator", "80GGC deduction"),
    "research-and-rural-development-80gga": ("donation-deduction-calculator", "80GGA deduction"),
    "remote-area-allowance": ("special-allowances-calculator", "tax-free remote area allowance"),
    "armed-forces-field-and-high-altitude-allowances": ("special-allowances-calculator", "tax-free field and high-altitude allowances"),
    "running-allowance-for-transport-staff": ("special-allowances-calculator", "tax-free running allowance"),
    "underground-allowance-for-miners": ("special-allowances-calculator", "tax-free underground allowance"),
    "helper-allowance": ("special-allowances-calculator", "tax-free helper allowance"),
    "academic-and-research-allowance": ("special-allowances-calculator", "tax-free research allowance"),
    "agricultural-income": ("agricultural-income-tax-calculator", "tax with your farm income"),
    "leave-travel-allowance": ("salary-allowances-tax-free-calculator", "tax-free LTA"),
    "childrens-education-allowance": ("salary-allowances-tax-free-calculator", "tax-free education allowance"),
    "hostel-allowance": ("salary-allowances-tax-free-calculator", "tax-free hostel allowance"),
    "transport-allowance-for-employees-with-a-disability": ("salary-allowances-tax-free-calculator", "tax-free transport allowance"),
    "uniform-allowance": ("salary-allowances-tax-free-calculator", "tax-free uniform allowance"),
    "travel-and-daily-allowances-for-work": ("salary-allowances-tax-free-calculator", "tax-free travel and daily allowances"),
    # BEGIN round-60 property-gap
    "sell-within-10-percent-of-circle-rate": ("property-deal-value-gap-checker", "circle-rate margin"),
    # END round-60 property-gap
}
# ---- BEGIN round-60 NRI block (GUIDE_CALC additions)
GUIDE_CALC.update({
    "seafarer-residency-rule": ("residential-status-calculator", "residential status"),
})
# ---- END round-60 NRI block
# ---- BEGIN round-61 other-sources-expenses (GUIDE_CALC addition)
GUIDE_CALC.update({
    "expenses-against-interest-and-dividend-income": ("dividend-tax-calculator", "dividend tax, with loan interest disallowed"),
})
# ---- END round-61 other-sources-expenses
# ---- BEGIN round-63 farmland-sale-checker (GUIDE_CALC addition)
GUIDE_CALC.update({
    "rural-agricultural-land": ("farmland-sale-checker", "whether your farmland is a capital asset"),
})
# ---- END round-63 farmland-sale-checker
# ---- BEGIN round-64 business-asset-sale-calculator (GUIDE_CALC addition)
GUIDE_CALC.update({
    "depreciation-and-the-180-day-rule": ("business-asset-sale-calculator", "depreciation on your block and the gain on a sale"),
})
# ---- END round-64 business-asset-sale-calculator
# ---- BEGIN round-64 nri-share-fund-tax-calculator (GUIDE_CALC addition: the refund an NRI files a return for)
GUIDE_CALC.update({
    "nri-no-return-if-only-investment-income": ("nri-share-fund-tax-calculator", "NRI tax on shares and funds, and the TDS refund"),
})
# ---- END round-64 nri-share-fund-tax-calculator
# ---- BEGIN round-64 nri-special-regime-compare (GUIDE_CALC addition: the 20% route against the normal rules)
GUIDE_CALC.update({
    "nri-special-20-percent-regime": ("nri-special-regime-compare", "NRI special regime against the normal rules"),
})
# ---- END round-64 nri-special-regime-compare
# ---- BEGIN round-70 royalty-deduction-calculator (GUIDE_CALC addition)
GUIDE_CALC.update({
    "royalty-for-authors": ("royalty-deduction-calculator", "the deduction on your book royalty and the tax it saves"),
    "patent-royalty": ("royalty-deduction-calculator", "the deduction on your patent royalty and the tax it saves"),
})
# ---- END round-70 royalty-deduction-calculator
# ---- BEGIN round-72 exempt-receipt-finder, agniveer-tax-calculator (GUIDE_CALC additions)
GUIDE_CALC.update({
    "scholarships": ("exempt-receipt-finder", "whether a scholarship or other sum you received is exempt"),
    "disaster-compensation": ("exempt-receipt-finder", "whether a compensation or other sum you received is exempt"),
    "agniveer-corpus-fund": ("agniveer-tax-calculator", "your tax as an Agniveer in both regimes"),
})
# ---- END round-72 exempt-receipt-finder, agniveer-tax-calculator
# ---- BEGIN round-73 vrs-exemption-calculator, retrenchment-compensation-calculator (GUIDE_CALC additions: section 19(1) Table Sl. No. 10 to 12)
GUIDE_CALC.update({
    "voluntary-retirement-compensation": ("vrs-exemption-calculator", "the exempt part of your VRS pay and the tax on the rest"),
    "retrenchment-compensation": ("retrenchment-compensation-calculator", "the exempt part of your retrenchment compensation and the tax"),
})
# ---- END round-73 vrs-exemption-calculator, retrenchment-compensation-calculator

# Guides a calculator lists but where no calculator works out the guide's main question; kept off the warning.
GUIDE_CALC_SKIP = {
    "business-expenses": "broad",
    "chit-fund-gain-reporting": "reporting",
    "life-insurance-premium": "premium",
    "lower-tds-certificate": "application",
    "no-return-at-75-with-pension-and-interest": "indirect",
    "reply-to-a-mismatch-notice": "procedural",
    "laptop-from-your-employer": "no perk to work out",
    "employer-paid-hospital-treatment": "no perk to work out",
    "free-education-for-employees-children": "perk: the perks checker covers the education allowance, not free schooling",
    "write-off-bad-debts": "business: a book entry, no figure to work out",
    "pay-taxes-bonus-and-loan-interest-before-filing": "business: timing rule",
    "in-house-scientific-research": "business: broad",
    "business-donations-for-research": "business: broad",
    "preliminary-expenses-over-five-years": "business: broad",
    "biodegradable-waste-business": "business: broad",
    "partners-share-of-firm-profit": "no firm calculator",
    "co-operative-society-deduction": "society-level; no calculator",
    "shift-a-factory-out-of-a-city": "capital gains: the exemption tool covers houses and farmland, not factories",
    "factory-land-taken-by-the-government": "capital gains: the exemption tool covers houses and farmland, not factories",
    "tea-coffee-and-rubber-growers": "no agricultural income calculator",
    "tea-coffee-and-rubber-development-account": "no agricultural income calculator",
    "plantation-replanting-subsidy": "no agricultural income calculator",
    "government-awards-and-rewards": "exempt: nothing to work out",
    "money-from-your-huf": "exempt: nothing to work out",
    "mp-and-mla-allowances": "exempt: nothing to work out",
}

# Guides with no button above: a short "Related tools" line under the lede instead (guide slug -> calculator slugs).
GUIDE_RELATED = {
    "business-expenses": ["business-expense-calculator", "presumptive-tax-calculator", "freelancer-tax-calculator"],
    "chit-fund-gain-reporting": ["chit-fund-return-calculator", "chit-bid-decision"],
    "life-insurance-premium": ["deduction-checker", "tax-saving-plan", "life-insurance-cover-calculator"],
    "lower-tds-certificate": ["tds-rate-finder", "form-15g-15h-checker"],
    "no-return-at-75-with-pension-and-interest": ["must-i-file-itr-checker", "senior-citizen-tax-calculator"],
    "reply-to-a-mismatch-notice": ["ais-matcher", "notice-explainer", "tax-notice-risk-checker"],
    "laptop-from-your-employer": ["employer-perks-tax-checker", "salary-slip-decoder", "salary-structure-optimiser"],
    "employer-paid-hospital-treatment": [
        "employer-perks-tax-checker", "disability-deduction-calculator", "health-insurance-cover-calculator"],
    "free-education-for-employees-children": [
        "employer-perks-tax-checker", "pro-salary-restructuring", "education-cost-planner"],
    "write-off-bad-debts": ["business-expense-calculator", "presumptive-tax-calculator", "freelancer-tax-calculator"],
    "pay-taxes-bonus-and-loan-interest-before-filing": [
        "business-expense-calculator", "msme-payment-tracker", "tax-audit-checker"],
    "in-house-scientific-research": ["business-expense-calculator", "tax-audit-checker", "presumptive-tax-calculator"],
    "business-donations-for-research": [
        "business-expense-calculator", "deduction-checker", "freelancer-tax-calculator"],
    "preliminary-expenses-over-five-years": [
        "business-expense-calculator", "presumptive-tax-calculator", "freelancer-tax-calculator"],
    "biodegradable-waste-business": [
        "business-expense-calculator", "presumptive-tax-calculator", "income-tax-calculator"],
    "partners-share-of-firm-profit": ["which-itr-form", "income-heads-finder", "income-tax-calculator"],
    "co-operative-society-deduction": ["which-itr-form", "tax-audit-checker", "income-heads-finder"],
    "shift-a-factory-out-of-a-city": [
        "capital-gains-exemption-calculator", "property-capital-gains-calculator", "advance-tax-calculator"],
    "factory-land-taken-by-the-government": [
        "capital-gains-exemption-calculator", "property-capital-gains-calculator", "advance-tax-calculator"],
    "tea-coffee-and-rubber-growers": ["income-heads-finder", "business-expense-calculator", "income-tax-calculator"],
    "tea-coffee-and-rubber-development-account": [
        "business-expense-calculator", "income-heads-finder", "income-tax-calculator"],
    "plantation-replanting-subsidy": ["income-heads-finder", "business-expense-calculator", "income-tax-calculator"],
    "government-awards-and-rewards": ["income-heads-finder", "winnings-tax-calculator", "income-tax-calculator"],
    "money-from-your-huf": ["huf-tax-calculator", "gift-tax-calculator", "income-heads-finder"],
    "mp-and-mla-allowances": ["income-heads-finder", "income-tax-calculator", "regime-breakeven-finder"],
}


# A second link under a guide's lede, to a part of a calculator page: guide slug -> (path under BASE, text).
GUIDE_NEXT = {"claim-a-tds-refund": ("refund-estimator/#waiting", "Filed already and the refund is late?")}
# ---- BEGIN round-60 capital-gains block
GUIDE_NEXT["transfers-that-are-not-taxed"] = ("inherited-property/", "Selling property you inherited? How the cost and years carry over")
# ---- END round-60 capital-gains block
# ---- BEGIN round-61 farmer-producer (agricultural extension project, section 47(1)(a); no calculator works out the
# deduction, so a Related tools line, and a link on to the co-operative society break for farmer groups)
GUIDE_CALC_SKIP["agricultural-extension-project"] = "business: notified project; no calculator works out the deduction"
GUIDE_RELATED["agricultural-extension-project"] = [
    "agricultural-income-tax-calculator", "business-expense-calculator", "income-heads-finder"]
GUIDE_NEXT["agricultural-extension-project"] = (
    "co-operative-society-deduction/", "A farmers' co-operative? How a society deducts its farm, dairy and marketing profit")
# ---- END round-61 farmer-producer
# ---- BEGIN round-62 fd-rd (GUIDE_CALC additions: the guides the FD and RD calculator lists)
GUIDE_CALC.update({
    "tds-on-interest-for-seniors-above-1-lakh": ("fd-rd-calculator", "TDS and tax on your FD or RD interest"),
    "deposit-interest-for-seniors-80ttb": ("deposit-interest-tax-calculator", "80TTB deduction and TDS on all your interest"),
    "form-15g-15h": ("form-15g-15h-checker", "whether you can give Form 121"),
})
# ---- END round-62 fd-rd
# ---- BEGIN round-63 salary-tds-form-122 (GUIDE_CALC addition: the TDS effect of a house property loss given on Form 122)
GUIDE_CALC.update({
    "house-property-loss-against-salary": ("salary-tds-other-credits-form-122", "lower salary TDS from the loss, on Form 122"),
})
# ---- END round-63 salary-tds-form-122
# ---- BEGIN round-63 clubbing-checker (GUIDE_CALC addition: the spouse-clubbing guide's own checker)
GUIDE_CALC.update({
    "avoid-clubbing-with-your-spouse": ("whose-income-is-it-clubbing-checker", "whose return the income from your gift goes in"),
})
# ---- END round-63 clubbing-checker
# ---- BEGIN round-62 breaks (rent arrears, short-stay foreign employees, family pension on a death in operational
# duties: no calculator works out any of them, so a Related tools line under the lede)
GUIDE_CALC_SKIP.update({
    "arrears-and-unrealised-rent": "rental: the calculators work out a year's rent, not arrears recovered later",
    "short-stay-foreign-employees": "nri: a days count and conditions, nothing to work out",
    "family-pension-for-armed-forces-killed-on-duty": "exempt: nothing to work out",
})
GUIDE_RELATED.update({
    "arrears-and-unrealised-rent": ["rental-income-tax-calculator", "multiple-properties-tax-calculator", "income-heads-finder"],
    "short-stay-foreign-employees": ["residential-status-calculator", "india-days-tracker", "dtaa-benefit-checker"],
    "family-pension-for-armed-forces-killed-on-duty": ["family-pension-tax-calculator", "income-heads-finder", "which-itr-form"],
})
# ---- END round-62 breaks
# ---- BEGIN round-63 rent-free-accommodation (GUIDE_CALC addition)
GUIDE_CALC.update({
    "housing-from-your-employer": ("rent-free-accommodation-perquisite-calculator", "company house perquisite"),
})
# ---- END round-63 rent-free-accommodation
# ---- BEGIN round-63 books-of-account-checker (section 62, old 44AA: the break's figures are what the checker works out)
GUIDE_CALC.update({
    "when-you-need-books-of-account": ("books-of-account-checker", "books of account test"),
})
# ---- END round-63 books-of-account-checker
# ---- BEGIN round-64 rent-arrears-calculator (section 23: the break's 70% and extra tax are what the calculator works out)
GUIDE_CALC_SKIP.pop("arrears-and-unrealised-rent", None)
GUIDE_RELATED.pop("arrears-and-unrealised-rent", None)
GUIDE_CALC.update({
    "arrears-and-unrealised-rent": ("rent-arrears-calculator", "tax on rent arrears"),
})
# ---- END round-64 rent-arrears-calculator
# ---- BEGIN round-64 lock-in-break-tax-checker (Schedule XV paragraphs 4 and 5: what comes back when the lock-in is broken)
GUIDE_CALC.update({
    "home-loan-principal-and-stamp-duty": ("lock-in-break-tax-checker", "tax if you sell within five years"),
    "pension-plans-from-insurers": ("lock-in-break-tax-checker", "tax on a surrender or pension"),
})
# ---- END round-64 lock-in-break-tax-checker
# ---- BEGIN round-64 amt-calculator (an LLP claiming section 140 pays alternate minimum tax, section 206(2))
GUIDE_CALC.update({
    "startup-tax-holiday": ("amt-calculator", "alternate minimum tax on an LLP's tax holiday"),
})
# ---- END round-64 amt-calculator
# ---- BEGIN round-64 bond-debenture-tax-calculator (sections 2(101), 76 and 197: tax on selling a bond or debenture)
GUIDE_CALC.update({
    "tax-free-bonds": ("bond-debenture-tax-calculator", "tax on selling the bonds"),
})
# ---- END round-64 bond-debenture-tax-calculator
# ---- BEGIN round-64 senior-75-no-return-check (sections 402(39), 263(8)(b): the checker answers the break's question)
GUIDE_CALC_SKIP.pop("no-return-at-75-with-pension-and-interest", None)
GUIDE_RELATED.pop("no-return-at-75-with-pension-and-interest", None)
GUIDE_CALC.update({
    "no-return-at-75-with-pension-and-interest": ("senior-75-no-return-check", "whether you can skip the return at 75"),
})
# ---- END round-64 senior-75-no-return-check
# ---- BEGIN round-64 tax-free-gain-room (GUIDE_CALC addition: how much gain to book before 31 March, with the unused basic exemption)
GUIDE_CALC.update({
    "harvest-long-term-gains": ("tax-free-gain-room", "how much gain you can book tax-free"),
})
# ---- END round-64 tax-free-gain-room
# ---- BEGIN round-65 unpaid-dues-deduction-checker (section 37, old 43B, and 29(1)(e): the checker answers the break's timing question)
GUIDE_CALC_SKIP.pop("pay-taxes-bonus-and-loan-interest-before-filing", None)
GUIDE_RELATED.pop("pay-taxes-bonus-and-loan-interest-before-filing", None)
GUIDE_CALC.update({
    "pay-taxes-bonus-and-loan-interest-before-filing": ("unpaid-dues-deduction-checker", "unpaid dues that count for 2026-27"),
})
# ---- END round-65 unpaid-dues-deduction-checker
# ---- BEGIN round-65 lower-tds-certificate-calculator (section 395(1), rule 213: whether a Form 128 certificate is worth it)
GUIDE_CALC_SKIP.pop("lower-tds-certificate", None)
GUIDE_RELATED.pop("lower-tds-certificate", None)
GUIDE_CALC.update({
    "lower-tds-certificate": ("lower-tds-certificate-calculator", "whether a lower TDS certificate is worth it"),
})
# ---- END round-65 lower-tds-certificate-calculator
# ---- BEGIN round-65 startup-tax-holiday-planner (section 140, old 80-IAC: the planner works out the break's three years; was the AMT calculator, round 64)
GUIDE_CALC.update({
    "startup-tax-holiday": ("startup-tax-holiday-planner", "best three tax-free years"),
})
# ---- END round-65 startup-tax-holiday-planner
# ---- BEGIN round-65 new-employee-deduction-calculator (section 146, old 80JJAA: the calculator works out the break's 30%)
GUIDE_CALC_SKIP.pop("new-employee-deduction", None)
GUIDE_RELATED.pop("new-employee-deduction", None)
GUIDE_CALC.update({
    "new-employee-deduction": ("new-employee-deduction-calculator", "the extra 30% for your new hires"),
})
# ---- END round-65 new-employee-deduction-calculator
# ---- BEGIN round-65 preliminary-expenses-writeoff-calculator (section 44, old 35D: the calculator works out the break's five-year write-off)
GUIDE_CALC_SKIP.pop("preliminary-expenses-over-five-years", None)
GUIDE_RELATED.pop("preliminary-expenses-over-five-years", None)
GUIDE_CALC.update({
    "preliminary-expenses-over-five-years": ("preliminary-expenses-writeoff-calculator", "five-year write-off of set-up costs"),
})
# ---- END round-65 preliminary-expenses-writeoff-calculator
# ---- BEGIN round-65 reverse-mortgage-calculator (section 70(1)(zh) and Schedule III Sl. No. 35, old 47(xvi) and 10(43): the calculator works out the payout)
GUIDE_CALC.update({
    "reverse-mortgage": ("reverse-mortgage-calculator", "the payout and loan balance"),
})
# ---- END round-65 reverse-mortgage-calculator
# ---- BEGIN round-65 inherited-gifted-asset-cost-finder (section 73(1) Table item 1, 2(101)(c)(B)(I): cost and holding carried over on a gift, will or HUF partition)
GUIDE_CALC.update({
    "transfers-that-are-not-taxed": ("inherited-gifted-asset-cost-finder", "the cost and holding date you carry over"),
})
# ---- END round-65 inherited-gifted-asset-cost-finder
# ---- BEGIN round-71 employer-asset-perquisite-calculator (GUIDE_RELATED addition)
GUIDE_RELATED["laptop-from-your-employer"] = GUIDE_RELATED["laptop-from-your-employer"] + ["employer-asset-perquisite-calculator"]
# ---- END round-71 employer-asset-perquisite-calculator
# ---- BEGIN round-70 compulsory-acquisition-compensation-calculator (section 67(12), old 45(5): award, enhanced compensation and interest by tax year)
GUIDE_CALC.update({
    "compulsory-acquisition-of-farmland": ("compulsory-acquisition-compensation-calculator", "your compensation by tax year"),
    "interest-on-enhanced-compensation": ("compulsory-acquisition-compensation-calculator", "the interest and gain on your compensation"),
    "reinvest-after-compulsory-acquisition": ("compulsory-acquisition-compensation-calculator", "the gain on your award and when to reinvest"),
})
# ---- END round-70 compulsory-acquisition-compensation-calculator
# ---- BEGIN round-69 refund-adjusted-against-demand (section 438, old 245: a refund set off against an old demand, often fixed by rectification)
GUIDE_CALC.update({
    "rectification-request": ("refund-adjusted-against-demand", "your reply when a refund is set off against an old demand"),
})
# ---- END round-69 refund-adjusted-against-demand
# ---- BEGIN round-70 joint-development-agreement-calculator
GUIDE_CALC.update({
    "joint-development-agreement": ("joint-development-agreement-calculator", "the tax in the completion certificate year"),
})
# ---- END round-70 joint-development-agreement-calculator
# ---- BEGIN round-70 slump-sale-calculator
GUIDE_CALC.update({
    "sell-your-business-as-a-going-concern": ("slump-sale-calculator", "the net worth, gain and tax on your slump sale"),
})
# ---- END round-70 slump-sale-calculator
# ---- BEGIN round-72 co-operative-society-tax-calculator (section 149, old 80P: the calculator works out the break's deduction)
GUIDE_CALC_SKIP.pop("co-operative-society-deduction", None)
GUIDE_RELATED.pop("co-operative-society-deduction", None)
GUIDE_CALC.update({
    "co-operative-society-deduction": ("co-operative-society-tax-calculator", "your society's deduction and tax"),
})
# ---- END round-72 co-operative-society-tax-calculator
# ---- BEGIN seo-fix rent guides (the rental income calculator works out the 30% and the municipal tax deduction)
GUIDE_CALC.update({
    "30-percent-deduction-on-rent": ("rental-income-tax-calculator", "your rent after the 30% deduction"),
    "municipal-taxes-on-a-rented-home": ("rental-income-tax-calculator", "your rent after municipal taxes and the 30%"),
})
# ---- END seo-fix rent guides
# ---- BEGIN seo-fix advance tax guide (the calculator works out what to pay by 15 March)
GUIDE_CALC.update({"advance-tax-by-15-march": ("advance-tax-calculator", "what to pay by 15 March")})
# ---- END seo-fix advance tax guide
# ---- BEGIN seo-fix round-70 guide buttons
GUIDE_CALC.update({
    "patent-royalty-taxed-at-10-percent": ("royalty-deduction-calculator", "the patent royalty deduction and tax saved"),
    "unabsorbed-depreciation-carries-forward": ("depreciation-block-calculator", "your depreciation block by block"),
})
# ---- END seo-fix round-70 guide buttons
# ---- BEGIN seo-fix round-72 guide button
GUIDE_CALC.update({"foreign-retirement-accounts-89a": ("foreign-retirement-account-relief", "whether you can defer tax on the account")})
# ---- END seo-fix round-72 guide button
# ---- BEGIN round-72 development-deposit-deduction-calculator (section 48 and Schedule IX, old 33AB: the calculator works out the deposit deduction)
GUIDE_CALC_SKIP.pop("tea-coffee-and-rubber-development-account", None)
GUIDE_RELATED.pop("tea-coffee-and-rubber-development-account", None)
GUIDE_CALC.update({
    "tea-coffee-and-rubber-development-account": ("development-deposit-deduction-calculator", "your deposit deduction and the tax it saves"),
})
# ---- END round-72 development-deposit-deduction-calculator
# ---- BEGIN round-73 pension-scheme-exit-tax-checker (section 124(6) to (12) and Schedule II Sl. No. 6: the checker works out the tax-free and taxed parts)
GUIDE_CALC.update({
    "nps-lump-sum-at-60": ("pension-scheme-exit-tax-checker", "the tax-free and taxed parts of your NPS exit"),
    "nps-paid-to-nominee-on-death": ("pension-scheme-exit-tax-checker", "what a nominee's NPS claim means for tax"),
    "nps-partial-withdrawal": ("pension-scheme-exit-tax-checker", "the tax-free part of your partial withdrawal"),
})
# ---- END round-73 pension-scheme-exit-tax-checker
# ---- BEGIN round-73 medical-bill-from-employer-checker, employer-school-perk-calculator (GUIDE_CALC additions)
for _g in ("employer-paid-hospital-treatment", "free-education-for-employees-children"):
    GUIDE_CALC_SKIP.pop(_g, None)
    GUIDE_RELATED.pop(_g, None)
GUIDE_CALC.update({
    "employer-paid-hospital-treatment": ("medical-bill-from-employer-checker", "medical bills from your employer: exempt or taxed"),
    "free-education-for-employees-children": ("employer-school-perk-calculator", "child's school perk and the tax on it"),
})
# ---- END round-73 medical-bill-from-employer-checker, employer-school-perk-calculator
# ---- BEGIN round-74 disability-certificate-tracker, disabled-dependant-policy-checker (GUIDE_NEXT additions)
GUIDE_NEXT["own-disability-80u"] = (
    "disability-certificate-tracker/", "Certificate about to expire? The last tax year it covers")
GUIDE_NEXT["disabled-dependant-80dd"] = (
    "disabled-dependant-policy-checker/", "A policy for a disabled dependant? Check it qualifies")
# ---- END round-74 disability-certificate-tracker, disabled-dependant-policy-checker
# ---- BEGIN round-73 commuted-pension-calculator, superannuation-payout-checker (section 19(1) Table Sl. No. 7 to 9, old 10(10A); Schedule II Sl. No. 8, old 10(13))
GUIDE_CALC.update({
    "commuted-pension": ("commuted-pension-calculator", "the tax-free part of your commuted pension"),
    "superannuation-fund-payouts": ("superannuation-payout-checker", "whether your superannuation payout is taxed"),
})
# ---- END round-73 commuted-pension-calculator, superannuation-payout-checker
# ---- BEGIN round-74 pf-taxable-interest-calculator (rule 277)
GUIDE_CALC.update({
    "general-provident-fund-gpf": ("pf-taxable-interest-calculator", "taxable interest on GPF above the yearly limit"),
})
# ---- END round-74 pf-taxable-interest-calculator
# ---- BEGIN round-74 minor-disabled-or-talent-income-checker (GUIDE_CALC addition, section 99(1)(c)(iii), old 64(1A))
GUIDE_CALC_SKIP.pop("minor-child-with-disability", None)
GUIDE_RELATED.pop("minor-child-with-disability", None)
GUIDE_CALC.update({"minor-child-with-disability": ("minor-disabled-or-talent-income-checker", "whose income it is, and the tax")})
# ---- END round-74 minor-disabled-or-talent-income-checker
# ---- BEGIN round-74 health-deduction-proof-checker (GUIDE_CALC additions: section 126 of the 2025 Act, old 80D)
GUIDE_CALC.update({
    "preventive-health-check-up": ("health-deduction-proof-checker", "whether your check-up and other health payments count"),
    "medical-bills-of-an-uninsured-senior": ("health-deduction-proof-checker", "whether a senior's medical bills count"),
})
# ---- END round-74 health-deduction-proof-checker
# ---- BEGIN round-75 school-fees-80c-checker (GUIDE_CALC addition, Schedule XV para 1(q), old 80C)
GUIDE_CALC.update({"childrens-tuition-fees": ("school-fees-80c-checker", "which fees count and which parent should claim")})
# ---- END round-75 school-fees-80c-checker
# ---- BEGIN round-75 defence-gallantry-and-operational-pension-checker (Schedule III Sl. Nos. 14 to 16 and 38A, old 10(18) and 10(19); rule 281)
GUIDE_CALC_SKIP.pop("family-pension-for-armed-forces-killed-on-duty", None)
GUIDE_RELATED.pop("family-pension-for-armed-forces-killed-on-duty", None)
GUIDE_CALC.update({
    "gallantry-and-disability-pensions": ("defence-gallantry-and-operational-pension-checker", "whether your pension is tax-free"),
    "family-pension-for-armed-forces-killed-on-duty": ("defence-gallantry-and-operational-pension-checker", "whether the family pension is tax-free"),
})
# ---- END round-75 defence-gallantry-and-operational-pension-checker
# ---- BEGIN round-75 senior-advance-tax-exemption-checker (GUIDE_CALC addition: section 403(3) of the 2025 Act, old 207(2))
GUIDE_CALC.update({"no-advance-tax-for-seniors": ("senior-advance-tax-exemption-checker", "whether advance tax applies to you")})
# ---- END round-75 senior-advance-tax-exemption-checker
# ---- BEGIN round-75 ups-retirement-payout-checker, nps-partial-withdrawal-tax-checker (Schedule II Sl. Nos. 15, 16; Schedule III Sl. No. 4, old 10(12B))
GUIDE_CALC.update({
    "unified-pension-scheme-lump-sums": ("ups-retirement-payout-checker", "your UPS lump sum, tax-free corpus and payout"),
    "nps-partial-withdrawal": ("nps-partial-withdrawal-tax-checker", "how much of the 25% limit is left"),
})
# ---- END round-75 ups-retirement-payout-checker, nps-partial-withdrawal-tax-checker
# ---- BEGIN round-76 employer-paid-perk-tax-checker (GUIDE_CALC addition: Schedule III Sl. No. 10, old 10(10CC))
GUIDE_CALC.update({"tax-on-perks-paid-by-your-employer": ("employer-paid-perk-tax-checker", "how much of the tax your employer pays is exempt")})
# ---- END round-76 employer-paid-perk-tax-checker
# ---- BEGIN round-76 cgas-unused-balance-tax, reinvestment-clawback-checker (sections 82 to 86 of the 2025 Act, old 54, 54B, 54EC, 54F)
GUIDE_CALC.update({"capital-gains-account-scheme": ("cgas-unused-balance-tax", "the tax if the deposit is not all used")})
GUIDE_NEXT["section-54ec-bonds"] = (
    "reinvestment-clawback-checker/", "Selling or pledging the bonds within five years? What comes back into tax")
# ---- END round-76 cgas-unused-balance-tax, reinvestment-clawback-checker
# ---- BEGIN round-76 current-year-loss-setoff-planner (GUIDE_CALC addition: sections 108 to 113 of the 2025 Act)
GUIDE_CALC.update({"set-off-fo-losses": ("current-year-loss-setoff-planner", "what an F&O loss can reduce this year")})
# ---- END round-76 current-year-loss-setoff-planner
# ---- BEGIN round-77 nri-need-i-file-on-investments (GUIDE_NEXT addition: sections 216 and 207(8) of the 2025 Act)
GUIDE_NEXT["nri-no-return-if-only-investment-income"] = (
    "nri-need-i-file-on-investments/", "Check your own income and TDS against the no-return rule")
# ---- END round-77 nri-need-i-file-on-investments
# ---- BEGIN round-77 let-out-coowner-rent-splitter, vacancy-and-unpaid-rent-checker (section 24 of the 2025 Act, old 26)
GUIDE_CALC.update({"co-own-a-rental": ("let-out-coowner-rent-splitter", "what each owner reports")})
# ---- END round-77 let-out-coowner-rent-splitter, vacancy-and-unpaid-rent-checker
# ---- BEGIN round-77 home-loan-2-lakh-eligibility (GUIDE_CALC addition: sections 21(7) and 22(2) of the 2025 Act)
GUIDE_CALC.update({"two-self-occupied-homes": ("home-loan-2-lakh-eligibility", "the interest limit for both homes together")})
# ---- END round-77 home-loan-2-lakh-eligibility
# ---- BEGIN round-105 change-tax-regime-when-filing (GUIDE_CALC addition: section 202(4) of the 2025 Act)
GUIDE_CALC.update({"file-on-time-to-keep-old-regime": ("change-tax-regime-when-filing", "refund or tax if you switch regime")})
# ---- END round-105 change-tax-regime-when-filing


def guide_calc(b):
    """(tool, topic) for the button under a guide's lede, or None."""
    m = GUIDE_CALC.get(b["slug"])
    return (TOOLBY[m[0]], m[1]) if m else None


def calc_link_check():
    """Warn (not fail) about guides that a calculator made for them (one listing three breaks or fewer) points to,
    but that have no button to it under the lede."""
    assert all(g in BYSLUG and t in TOOLBY for g, (t, _) in GUIDE_CALC.items()), "GUIDE_CALC names a missing guide or calculator"
    assert set(GUIDE_RELATED) == set(GUIDE_CALC_SKIP), "every GUIDE_CALC_SKIP guide needs a GUIDE_RELATED line, and only those"
    assert all(t in TOOLBY for ts in GUIDE_RELATED.values() for t in ts), "GUIDE_RELATED names a missing calculator"
    miss = sorted({r for t in TOOLS if len(t.get("related", [])) <= 3 for r in t.get("related", [])
                   if r in BYSLUG and r not in GUIDE_CALC and r not in GUIDE_CALC_SKIP})
    if miss:
        print(f"Warning: {len(miss)} guides have a matching calculator but no button to it near the top: " + ", ".join(miss))


def guide_link_check(b, body):
    """Fail the build if a guide's body (nav and footer are added later) links to itself, or to no calculator and
    no other guide."""
    hrefs = re.findall(r'href="' + re.escape(C.BASE) + r'([a-z0-9-]+)/', body)
    if b["slug"] in hrefs:
        sys.exit(f"Guide {b['slug']} links to itself")
    if not any(h in TOOLBY or h in BYSLUG for h in hrefs):
        sys.exit(f"Guide {b['slug']} links to no calculator and no other guide")


# ---- BEGIN seo-titles OP-1/OP-3/OP-4: year labels, section-led break titles, FAQ questions with the subject
# English pages only: the language versions of a break page keep the text their tables translate (page(i18n_src=)).
SEARCHED_CODE = re.compile(r"(?:80-?[A-Z]+[A-Z0-9]*(?:\([0-9A-Za-z]+\))?|24\([ab]\)|54[A-Z]{0,2}|10\(\d+[A-Z]*\)(?:\([ivx]+\))?"
                           r"|87A|89A?|44A[DE]A?|44A[AB]|139(?:\(\d+[A-Z]?\))?|112A|111A|115BAC|234[ABCF]|194[A-Z-]*|197A?"
                           r"|143\(1\)\(a\)|43B(?:\(h\))?|50C|55\(2\)\(ac\)|17\(2\)|56\(2\)\(x\)|64\(1A\)|2\(31\)|6\(6\))")


def searched_code(b):
    """The first section in the break's old (1961 Act) field that people search for ("80D", "24(b)", "10(13A)"), or ""."""
    if b["gst"] or law_kind(b) not in ("sec", "omitted"):
        return ""
    for part in (x.strip() for x in b["old"].split(",")):
        if SEARCHED_CODE.fullmatch(part):
            return part
    return ""


_PROPER = {"Sikkimese", "Indian", "India", "Hindu", "Agniveer", "Siachen", "Kisan", "Atal", "Mahila", "Sukanya", "Pradhan"}


def lc_first(s):
    """"Health insurance for you" -> "health insurance for you", "A car" -> "a car"; "ELSS ...", "Public Provident
    Fund", "Form 121", "Sikkimese ..." kept."""
    w = s.split(" ", 2)
    first_ok = s[:1].isupper() and (w[0][1:].islower() or len(w[0]) == 1) and w[0] not in _PROPER
    second = w[1] if len(w) > 1 else ""
    if first_ok and not (second[:1].isdigit() or (second[:1].isupper() and not second.isupper())):
        return s[0].lower() + s[1:]
    return s


def prev_year_name(s):
    """"Belated return for 2025-26" -> "Belated return for FY 2025-26 (AY 2026-27)": a page about the last year under
    the 1961 Act names it as that Act did."""
    py = C.prev_year()
    return re.sub(rf"(?<!FY ){re.escape(py)}", C.fy_ay(py), s, count=1) if py in s else s


def has_code(text, code):
    return re.search(rf"(?<![\w]){re.escape(code)}(?![\w])", text) is not None


def drop_code(text, code):
    """"Affordable housing loan (80EEA)" -> "Affordable housing loan"; "Scheduled Tribe exemption, 10(26)" likewise."""
    return re.sub(rf"(?:\s*\({re.escape(code)}\)|,\s*{re.escape(code)}$)", "", text).strip()


# Titles kept apart from a calculator's (seo-titles OP-7): the break page answers "when", the calculator "how much".
BREAK_TITLES = {"advance-tax": f"Advance tax due dates, {C.FY_LABEL}: 234B and 234C interest"}


def break_title(b):
    """"Section 80D: health insurance for you and your family, FY 2026-27 | TaxBachat" when the old section is one people
    search for, else "<name>, FY 2026-27 | TaxBachat". A break about last year (2025-26) names that year instead."""
    code, prev = searched_code(b), C.prev_year() in b["name"]
    yr = "" if prev else (" " if b["name"].endswith("?") else ", ") + C.FY_LABEL
    if b["slug"] in BREAK_TITLES:
        return BREAK_TITLES[b["slug"]] + f" | {C.SITE_NAME}"
    if code and not has_code(b["name"], code):
        for x in (b["name"].replace(": ", ", "), drop_code(b.get("short") or b["name"], code)):
            main = f"Section {code}: {lc_first(prev_year_name(x))}"
            if len(main) <= seo.TITLE_MAX and not has_code(x, code):
                return f"{main}{yr} | {C.SITE_NAME}"
    name = b["name"] if len(b["name"]) <= seo.TITLE_MAX else (b.get("short") or b["name"])  # never cut mid-phrase
    return f"{prev_year_name(name)}{yr} | {C.SITE_NAME}"


def break_desc(b, desc):
    """The break's description, with last year named as FY 2025-26 (AY 2026-27), and the searched section in it when
    the title has no room for it."""
    d = seo.fit_desc(desc)
    if C.prev_year() in b["name"]:
        d2 = seo.fit_desc(re.sub(rf"(?<!FY ){re.escape(C.prev_year())}", C.fy_ay(C.prev_year()), desc, count=1))
        d = d2 if C.fy_ay(C.prev_year()) in d2 else d
    code = searched_code(b)
    if code and not has_code(break_title(b), code) and not has_code(d, code):
        add = f" Section {code} of the old Act" + (f", now {sec(b['new'])}." if b["new"] else ".")
        d = d + add if len(d + add) <= seo.DESC_MAX else d
    return d


def year_line(prev=False):
    """The year line under the H1 of an English calculator or break page, linking the tax year converter."""
    if prev:
        py = C.prev_year()
        text = (f"{C.fy(py)} (1 April {py[:4]} to 31 March {int(py[:4]) + 1}) is the last year under the Income-tax Act, "
                f"1961, which calls it {C.ay_old(py)}.")
    else:
        text = C.YEAR_LINE
    return f'<p class="small yrline">{E(text)} <a href="{C.BASE}tax-year-converter/">Convert a year</a></p>'


def section_line(b):
    """First line under a break's H1: its old and new section, when it has a searched old section."""
    code = searched_code(b)
    if not code:
        return ""
    if b["new"]:
        return (f"<p class=\"secline\"><b>Section {E(code)}</b> of the Income-tax Act, 1961 is {E(sec(b['new']))} of the "
                f"Income-tax Act, 2025.</p>")
    return f'<p class="secline"><b>Section {E(code)}</b> of the Income-tax Act, 1961.</p>'


_GERUND = {"claim": "claiming", "pick": "picking", "file": "filing", "check": "checking", "carry": "carrying",
           "reinvest": "reinvesting", "pay": "paying", "hold": "holding", "reply": "replying",
           "restructure": "restructuring", "choose": "choosing", "book": "booking", "sell": "selling", "move": "moving",
           "keep": "keeping", "revise": "revising", "ask": "asking", "stop": "stopping", "put": "putting", "park": "parking"}


def break_qas(b, qas):
    """The six standard questions with the break's subject in them ("Is health insurance (80D) allowed in the new tax
    regime?"); any other question is kept as it is."""
    S = lc_first(b.get("short") or b["name"])
    w = S.split(" ", 1)
    if w[0].lower() in _GERUND:  # "Pick your regime" -> "picking your regime"
        S = " ".join([_GERUND[w[0].lower()]] + w[1:])
    code = searched_code(b)
    Sc = f"{S} (section {code})" if code and not has_code(S, code) else S
    prev = C.prev_year() in b["name"]  # a break about last year: its saving is not for this year
    new_q = {
        f"How much can it save in {C.TAX_YEAR}?": f"How much can {S} save?" if prev else f"How much can {S} save in {C.FY_LABEL}?",
        "What is the deadline?": f"What is the deadline for {S}?",
        "Does it work in the new regime?": f"Is {Sc} allowed in the new tax regime?",
        f"What changed for {C.TAX_YEAR}?": f"What changed for {S} in {C.TAX_YEAR}?",
        "Who is it for?": f"Who is {S} for?",
        "Who does it?": f"Who handles {S}?",
        "Where is it in the law?": f"Where is {S} in the law?",
    }
    return [(new_q.get(q, q), a) for q, a in qas]
# ---- END seo-titles OP-1/OP-3/OP-4


def build_break(b):
    flags = []
    if b["ended"]:
        flags.append('<span class="flag">Ended</span>')
    if b["newflag"]:
        flags.append('<span class="flag hot">Changed for 2026-27</span>')
    flags.append({"both": '<span class="flag both">Works in both regimes</span>',
                  "old": '<span class="flag old">Old regime only</span>',
                  "new": '<span class="flag">New regime only</span>'}[b["regime"]])
    nx = f'<p class="nx"><b>Changed for 2026-27.</b> {E(b["changed"])}</p>' if b["newflag"] else ""
    steps = "".join(f"<li><div><b>{E(t)}</b><span>{E(d)}</span></div></li>" for t, d in b["steps"])
    need = "".join(f"<li>{E(x)}</li>" for x in b["need"])
    watch = "".join(f"<li>{E(x)}</li>" for x in b["watch"])
    qas = [("How much can it save in 2026-27?",
            (worth_line(b) + (" " + worth_math(b) if worth_math(b) else "")
             + " What it saves you depends on your income and the rest of your return.") if b["upto"]
            else "It depends on your numbers" + (f": {b['basis']}." if b["basis"] else ".")),
           ("What is the deadline?", dl_answer_html(b)),
           ("Does it work in the new regime?",
            {"both": "Yes. It works in both the old and the new regime.",
             "old": "No. It only works if you choose the old regime for the year.",
             "new": "Yes, and only there: it does not apply in the old regime."}[b["regime"]])]
    if b["newflag"]:
        qas.append(("What changed for 2026-27?", b["changed"]))
    qas += [("Who is it for?", who_sentence(b)), ("Who does it?", C.BY[b["by"]][2]),
            ("Where is it in the law?", law_sentence(b))]
    qa = "".join(f"<dt>{E(q)}</dt><dd>{a if isinstance(a, Raw) else E(a)}</dd>" for q, a in qas)
    rel = "".join(f'<a href="{x["url"]}"><span>{E(x["name"])}</span>{short_amount(x)}</a>' for x in related(b))
    cs = calcs_for(b)
    calc_box = lambda b: ('<p class="small calcs"><b>Work out your own figure:</b> ' + ", ".join(
        f'<a href="{C.BASE}{t["slug"]}/">{E(t["name"])}</a>' for t in cs) + ".</p>") if cs else ""
    tlabel, tslug = C.TOPICS[b["topic"]]
    prompt = do_prompt(b)
    gc = guide_calc(b)
    tocalc = (f'<p class="tocalc"><a class="btn small" href="{C.BASE}{gc[0]["slug"]}/">Work out your {E(gc[1])}</a></p>'
              if gc else "")
    if b["slug"] in GUIDE_NEXT:
        nx_path, nx_text = GUIDE_NEXT[b["slug"]]
        tocalc += f'<p class="small tonext"><a href="{C.BASE}{nx_path}">{E(nx_text)}</a></p>'
    if b["slug"] in GUIDE_RELATED:
        tocalc += ('<p class="small torel"><b>Related tools:</b> ' + ", ".join(
            f'<a href="{C.BASE}{t}/">{E(TOOLBY[t]["name"])}</a>' for t in GUIDE_RELATED[b["slug"]]) + ".</p>")

    keep = [f'<button class="btn ghost small" id="save" data-slug="{b["slug"]}"{" data-ended" if b["ended"] else ""} aria-pressed="false">Save to my list</button>']
    D = C.DEADLINES.get(b["dl"])
    if D and D["iso"] and not b["ended"]:
        ev = {"slug": b["slug"], "name": b["name"], "line": b["line"], "iso": D["iso"]}
        keep.append(f'<button class="btn ghost small" data-until="{D["iso"]}" hidden data-ics-one="{E(jdump(ev))}" data-file="{b["slug"]}.ics">'
                    f'Add {E(D["label"])} to my calendar</button>')
    wa = f"{b['name']}: {b['line']} {b['abs']}"
    keep.append(f'<button class="btn ghost small" data-wa="{E(wa)}">{WA}Share on WhatsApp</button>')
    issue = (f"{REPO_ISSUES}?title={quote('TaxBachat: ' + b['name'])}"
             f"&body={quote('Page: ' + b['abs'] + chr(10) + chr(10) + 'What is wrong or out of date: ' + chr(10) + chr(10) + 'Where the rule says so (link): ')}")

    body = (
        f'<main class="w"><article class="bp">{crumb((C.BASE + "topics/" + tslug + "/", tlabel), (None, b["name"]))}'
        f'<h1>{nw(b["name"])}</h1><p class="lede">{E(b["lede"])}</p>{ended_note(b)}{year_end_note(b)}{advance_next() if b["slug"] == "advance-tax" else ""}{tocalc}<p class="answer">{answer_html(b)}</p>'
        f'<div class="flags">{"".join(flags)}</div>'
        f'<div class="plate datasheet">{dial(b)}{facts(b)}</div>{nx}'
        f'<div class="cols"><div><section id="how-to-do-it"><h2>How to do it</h2><ol class="steps">{steps}</ol>{calc_box(b)}{ask_box(b)}</section>'
        f'<section id="what-you-need"><h2>What you need</h2><ul class="bullets">{need}</ul></section>'
        f'<section id="watch-out-for"><h2>Watch out for</h2><ul class="bullets">{watch}</ul></section>'
        f'{refs_html(b)}'
        f'<section id="questions"><h2>Questions</h2><dl class="qa">{qa}</dl></section>'
        f'<section id="related"><h2>Related breaks</h2><div class="rel">{rel}</div></section></div>'
        f'<aside class="side"><div class="doit"><h2>Have your agent do it</h2><p>Claude, ChatGPT or your own assistant checks it '
        f'against your ITR and Form 130, takes you through each step and writes what you need to send.</p>'
        f'<button class="btn small" data-copy-from="tb-do">Copy the prompt</button><div class="opens">{ask_links(prompt)}</div>'
        f'<p class="small">Or <button class="lnk" data-copy-from="tb-md">copy its rules as Markdown</button>, or '
        f'<a href="{C.BASE}llms.txt">open them</a> for an agent that reads links.</p></div>'  # seo-links T7: the .md is a <link rel=alternate> in the head
        f'<div class="keepit"><h2>Keep track of it</h2><p>Save it to a list in this browser'
        f'{" and add its deadline to your calendar" if len(keep) > 2 else ""}. No sign-up.</p>{"".join(keep[:1])}'
        f'<div class="opens">{"".join(keep[1:])}</div></div>'
        f'<details class="find rep" id="report"><summary>Report a mistake</summary><div class="fb"><p>Something wrong or out of '
        f'date? Open an issue on GitHub with what you found and a link to the rule. Issues are public.</p>'
        f'<a class="btn ghost small" target="_blank" rel="noopener" href="{E(issue)}">Report it on GitHub</a></div></details>'
        f'<p class="small">{"Checked against the law on " + date_words(b["checked"]) if b.get("checked") else "Updated " + C.UPDATED_WORDS}. '
        f'Information, not advice.</p></aside></div></article></main>'
        f'<textarea id="tb-do" hidden>{E(prompt)}</textarea><textarea id="tb-md" hidden>{E(break_md(b))}</textarea>'
    )
    title = f"{b['name']}: what it saves in {C.TAX_YEAR} | {C.SITE_NAME}"
    # ---- BEGIN seo-titles OP-1/OP-3/OP-4: the English page; its language versions keep title, desc and body as above
    src = dict(title=title, desc=b.get("meta") or b["line"], body=body)
    prev = C.prev_year() in b["name"]
    qa_en = "".join(f"<dt>{E(q)}</dt><dd>{a if isinstance(a, Raw) else E(a)}</dd>" for q, a in break_qas(b, qas))
    h1 = f'<h1>{nw(b["name"])}</h1>'
    body = (body.replace(f'<dl class="qa">{qa}</dl>', f'<dl class="qa">{qa_en}</dl>', 1)
            .replace(h1, f'<h1>{nw(prev_year_name(b["name"]))}</h1>{section_line(b)}{year_line(prev)}', 1))
    title = break_title(b)
    # ---- END seo-titles
    guide_link_check(b, body)
    # seo-titles-data OP-1: seo_meta, a shorter English-only description with room for the year (the language versions
    # keep translating meta through src)
    page(b["slug"] + "/", title, break_desc(b, b.get("seo_meta") or src["desc"]), body, scripts=("mylist.js",), kind="break", modified=b.get("checked") or C.UPDATED,
         head=f'<link rel="alternate" type="text/markdown" href="{C.BASE}{b["slug"]}.md">', i18n_src=src)  # seo-links T7, seo-titles
    write(b["slug"] + ".md", break_md(b))


# ---------------------------------------------------------------- index pages

def build_all():
    letters = {}
    for b in sorted(BR, key=lambda b: b["name"].lower()):
        ch = b["name"][0].upper()
        ch = ch if ch.isalpha() else "#"
        letters.setdefault(ch, []).append(b)
    jump = "".join(f'<a href="#l-{"0" if k == "#" else k}">{k}</a>' for k in letters)
    groups = "".join(f'<h2 class="letter" id="l-{"0" if k == "#" else k}">{k}</h2>{hl(v)}' for k, v in letters.items())
    body = (f'<main class="w"><article class="bp">{crumb((None, "A to Z"))}<h1>Every break, A to Z</h1>'
            f'<p class="lede">{count_words(BR)} income-tax breaks for tax year {C.TAX_YEAR} in one list; the ended ones are marked. The list on the home '
            f'page filters them by who you are, your regime and your state. See also <a href="{C.BASE}new-for-2026-27/">what changed for {C.TAX_YEAR}</a>.</p><nav class="jump" aria-label="Letters">{jump}</nav>'
            f'{groups}</article></main>')
    page("all/", f"Every income-tax break in India, A to Z ({C.TAX_YEAR}) | {C.SITE_NAME}",
         f"{count_words(BR)} income-tax breaks in India for {C.TAX_YEAR}, A to Z, with what each saves and its deadline.", body)


def advance_next(calc=True):
    """The next advance tax date, for the advance tax guide and calculator: built hidden from the instalment table,
    filled in and shown by site.js from today's date in India, removed after 31 March."""
    from tools.income_tax import INSTALMENTS
    y = int(C.TAX_YEAR[:4])
    mon = {"June": 6, "September": 9, "December": 12, "March": 3}
    dates = []
    for when, pct, _tol, _int in INSTALMENTS:
        d, m = when.split()
        yy = y + 1 if mon[m] < 4 else y
        dates.append(f"{yy}-{mon[m]:02d}-{int(d):02d}|{when} {yy}|{pct}")
    calc_attr = f' data-calc="{C.BASE}advance-tax-calculator/"' if calc else ""
    return (f'<aside class="hint atnext" data-atnext="{E(";".join(dates))}" data-year="{C.TAX_YEAR}"'
            f'{calc_attr} data-until="{y + 1}-03-31" hidden aria-label="Next advance tax date"><p></p></aside>')


def deadline_card(short=False):
    """A short dated card for the 31 December belated-return deadline. Built hidden: site.js shows it only up to and
    including the date (India time) and removes it after, so with scripts off nothing out of date can show."""
    D, R = C.DEADLINES["dec31"], C.DEADLINES["mar31"]
    bel, rev = BYSLUG["belated-return-2025-26"], BYSLUG["revised-return-2025-26"]
    assert D["long"] in bel["line"], "dec31 deadline and the belated-return page disagree"
    assert R["long"] in rev["line"], "mar31 deadline and the revised-return page disagree"
    tslugs = {t["slug"] for t in TOOLS}
    links = [(bel["slug"], "Belated return for 2025-26"), (rev["slug"], "Revised return for 2025-26"),
             ("late-filing-fee-calculator", "Late fee calculator"), ("revised-return-checker", "Revised return checker"),
             ("updated-return-calculator", "Updated return calculator"),
             ("return-routes-2025-26", "Your 2025-26 options today")]
    links = [(s, n) for s, n in links if s in BYSLUG or s in tslugs]
    # ---- BEGIN ledger P2: the home page's one line, linked to the main page; the rest under "More"
    if short:
        return (f'<aside class="hint dlcard dl1" data-until="{D["iso"]}" hidden aria-label="Deadline"><details><summary>'
                f'<span><b>Belated 2025-26 return: last day {E(D["long"])}</b>, <span data-left="{D["iso"]}"></span>.</span></summary>'
                f'<p>A revised return can still go in until {E(R["long"])}, with a fee after {E(D["long"])}. '
                f'Per the dates on those pages: '
                + ", ".join(f'<a href="{C.BASE}{s}/">{E(n)}</a>' for s, n in links[1:]) + '.</p></details>'
                f'<a href="{C.BASE}{links[0][0]}/">What to do</a></aside>')
    # ---- END ledger P2
    return (f'<aside class="hint dlcard" data-until="{D["iso"]}" hidden aria-label="Deadline"><p>'
            f'<b>Belated 2025-26 return: last day {E(D["long"])}</b>, <span data-left="{D["iso"]}"></span>. '
            f'A revised return can still go in until {E(R["long"])}, with a fee after {E(D["long"])}. '
            f'Per the dates on those pages: '
            + ", ".join(f'<a href="{C.BASE}{s}/">{E(n)}</a>' for s, n in links) + '.</p></aside>')


def ye_link(key):
    """On the 15 March and 31 March deadline pages, up to that date: a link to the checklist by situation."""
    D = C.DEADLINES.get(key)
    if key not in ("mar15", "mar31") or "before-31-march-checklist/" not in EXTRA_RELS:
        return ""
    return (f'<p class="hint" data-until="{D["iso"]}" hidden>What to do by this date if you are salaried, self-employed, an investor '
            f'or a senior citizen: <a href="{C.BASE}before-31-march-checklist/">the checklist by situation</a>.</p>')


def build_deadlines():
    for key, D in C.DEADLINES.items():
        items = [b for b in OPEN if b["dl"] == key]
        slugs = " ".join(b["slug"] for b in items)
        if D["iso"]:
            # Shown up to the date (India time); from the next day, what the date was and what comes next.
            count = (f'<p class="countdown" data-until="{D["iso"]}" hidden><b data-left="{D["iso"]}">{E(D["long"])}</b>, '
                     f'{E(D["rail"])}.</p><p class="hint endnote" data-from="{day_after(D["iso"])}" hidden>'
                     f'<b>{dl_passed(key)}</b></p>')
            ev = {"slug": "deadlines/" + D["slug"], "name": D["title"], "line": f"{len(items)} tax breaks to act on.",
                  "iso": D["iso"]}
            cal = (f'<button class="btn ghost" data-until="{D["iso"]}" hidden data-ics-one="{E(jdump(ev))}" data-file="{D["slug"]}.ics">'
                   f'Add {E(D["label"])} to my calendar</button>')
            n_ = len(items)
            lede = f"{n_} tax break{' needs' if n_ == 1 else 's need'} you to act by {D['long']}."
            lede_html = until_text(D["iso"], E(lede), E(("The tax break below" if n_ == 1 else f"The {n_} tax breaks below")
                                                     + f" had to be acted on by {D['long']}."))
        else:
            count, cal = "", ""
            lede = (f"{len(items)} tax breaks come with a sale, a job change or retirement rather than a date. Where "
                    f"there is a clock, such as reinvesting the gain from a house sale, each says how long you have.")
            lede_html = E(lede)
        wa = f"{D['title']} (tax year {C.TAX_YEAR}): {C.SITE}/deadlines/{D['slug']}/"
        acts = (f'<div class="acts2"><button class="btn" data-saveall="{slugs}">Save all {len(items)} to my list</button>{cal}'
                f'<button class="btn ghost" data-wa="{E(wa)}">{WA}Share on WhatsApp</button></div>') if items else ""
        groups = ""
        for tk, (tl, _) in C.TOPICS.items():
            g = [b for b in items if b["topic"] == tk]
            if g:
                groups += f'<section class="sp"><h2>{E(tl)}</h2>{hl(g)}</section>'
        others = "".join(f'<a href="{C.BASE}deadlines/{d["slug"]}/"><b>{E(d["title"])}</b><i>{E(d["rail"].capitalize())}</i>'
                         f'<span>{sum(1 for b in OPEN if b["dl"] == k)}</span></a>'
                         for k, d in C.DEADLINES.items() if k != key)
        body = (f'<main class="w"><article class="bp">{crumb((None, "Deadlines"), (None, D["long"] if D["iso"] else D["label"]))}'
                f'<h1>{nw(D["title"])}</h1>{count}<p class="lede">{lede_html}</p>{year_end_note({"dl": key, "ended": False}) if key == "mar31" else ""}{ye_link(key)}{acts}{groups or "<p class=none>None right now.</p>"}'
                f'<section class="sp"><h2>The other deadlines</h2><div class="hl">{others}</div></section>{seo_more(WIDGET_LINE)}</article></main>')
        desc = lede[:-1] + f", tax year {C.TAX_YEAR}"  # the description names the first breaks, as many as fit
        for i, b in enumerate(items):
            nxt = desc + ((": " if len(items) == 1 else ". Among them: ") if i == 0 else "; ") + b["name"]
            if len(nxt) > 155:
                break
            desc = nxt
        page(f"deadlines/{D['slug']}/", f"{D['title']} ({C.TAX_YEAR}) | {C.SITE_NAME}", desc + ".", body)


def count_words(items):
    """'N open' or 'N open, M ended': open breaks are the count shown everywhere."""
    n_end = sum(1 for b in items if b["ended"])
    n = len(items) - n_end
    return f"{n} open, {n_end} ended" if n_end else f"{n} open"


def build_topics():
    cards = []
    for key, (label, slug) in C.TOPICS.items():
        items = [b for b in BR if b["topic"] == key]
        if not items:
            continue
        live = [b for b in items if not b["ended"]]
        cards.append(f'<a href="{C.BASE}topics/{slug}/"><b>{E(label)}</b><i>{E(count_words(items))} breaks</i></a>')
        names = [b["name"] for b in sorted(live, key=lambda b: b["o"], reverse=True)[:2]]
        lede = (f"{label}: {count_words(items)} income-tax breaks for tax year {C.TAX_YEAR}, worth most first, "
                f"by the regime they work in.")
        for k in (2, 1, 0):   # as many example names as fit whole in a description
            desc = (f"{label}: {count_words(items)} income-tax breaks for {C.TAX_YEAR}"
                    + (f", such as {' and '.join(names[:k])}" if names[:k] else "") + ", sorted by regime.")
            if len(desc) <= seo.DESC_MAX:
                break
        body = (f'<main class="w"><article class="bp">{crumb((C.BASE + "topics/", "Topics"), (None, label))}<h1>{nw(label)}</h1>'
                f'<p class="lede">{E(lede)}</p>{topic_intro(key, items)}{by_regime(items)}</article></main>')  # seo-links T6
        page(f"topics/{slug}/", f"{label}: tax breaks in India, {C.TAX_YEAR} | {C.SITE_NAME}", desc, body)
    body = (f'<main class="w"><article class="bp">{crumb((None, "Topics"))}<h1>Tax breaks by topic</h1>'
            f'<p class="lede">Every income-tax break on this site, grouped by what it is about. Pick a topic.</p>'
            f'<div class="hl" style="margin-top:24px">{"".join(cards)}</div>{who_cards()}</article></main>')  # seo-links: who pages
    page("topics/", f"Tax breaks by topic, {C.TAX_YEAR} | {C.SITE_NAME}",
         "Income-tax breaks in India grouped by topic, from savings and retirement to home, health and business, with counts.", body)


# ---- BEGIN seo-links: the who-it's-for pages, which only the footer linked
def who_cards(skip=None):
    used = {w for b in BR for w in b["who"]}
    xs = [(k, v) for k, v in C.WHO.items() if k in used and k != skip]
    if not xs:
        return ""
    h = "Tax breaks for other groups" if skip else "Tax breaks by who you are"
    return (f'<section class="sp"><h2>{h}</h2><p>' + ", ".join(
        f'<a href="{C.BASE}for/{v[1]}/">Tax breaks for {E(v[2])}</a>' for k, v in xs) + ".</p></section>")
# ---- END


def build_who():
    for key, (label, slug, plural) in C.WHO.items():
        items = [b for b in BR if key in b["who"]]
        if not items:
            continue
        lede = (f"{count_words(items)} income-tax breaks for {plural} in tax year {C.TAX_YEAR}. The ones that work in the new "
                f"regime come first.")
        link = f'<div class="acts2"><a class="btn" href="{C.BASE}?who={key}">Filter the full list</a></div>'
        body = (f'<main class="w"><article class="bp">{crumb((None, "Who it’s for"), (None, label))}'
                f'<h1>{nw("Tax breaks for " + plural)}</h1><p class="lede">{E(lede)}</p>{who_intro(key, items)}{link}{by_regime(items)}'
                f'{who_cards(key)}</article></main>')  # seo-links: T6 intro, L: the other who pages
        page(f"for/{slug}/", f"Tax breaks for {plural} in India, {C.TAX_YEAR} | {C.SITE_NAME}", lede, body)


def build_states():
    items = []
    for code, name in sorted(C.STATES.items(), key=lambda x: x[1]):
        st = S.get(code, {})
        n = len(st.get("rows", []))
        summ = st.get("summary", "Being researched.")
        kind = "Union territory" if code in C.UNION_TERRITORIES else "State"
        items.append(f'<a href="{C.BASE}states/{state_slug(name)}/"><b>{E(name)}</b><i>{E(summ)}</i>'
                     f'<span class="m">{kind}{", " + str(n) + (" item" if n == 1 else " items") if n else ""}</span></a>')
        rows = "".join(f'<div class="strow"><span class="nm">{E(r["name"])}</span><span class="ds">{E(r["line"])}{ended_note(r, "span")}</span>'
                       f'<span class="tags"><span>{E(r["kind"])}</span>'
                       f'{"<span class=dl>By " + E(C.DEADLINES[r["dl"]]["label"]) + "</span>" if r.get("dl") else ""}'
                       f'</span></div>' for r in st.get("rows", []))
        notes = [(BYSLUG[s], t) for s, t in st.get("notes", {}).items() if s in BYSLUG]
        nh = ""
        if notes:
            nh = ('<section class="sp"><h2>How it changes the all-India breaks</h2><div class="hl">' + "".join(
                f'<a href="{b["url"]}"><b>{E(b["name"])}</b><i>{E(t)}</i>'
                f'{NOT_HERE if not_here(t) else short_amount(b)}</a>' for b, t in notes)
                + "</div></section>")
        body = (f'<main class="w"><article class="bp state">{crumb((C.BASE + "states/", "States"), (None, name))}'
                f'<h1>{nw("Tax breaks in " + name)}</h1><p class="lede">{E(summ)}</p>'
                f'<section class="sp"><h2>{E(name)}’s own</h2>{rows or "<p class=none>Nothing state-specific is listed yet. Every all-India break still applies.</p>"}</section>'
                f'{state_pt_html(code, name)}'  # seo-tech T6
                f'{nh}{state_extra_html(code, name)}<p class="go"><a class="btn" href="{C.BASE}?state={code.lower()}">See every break with {E(name)}’s notes</a></p>'
                f'{state_sources_html(code, name)}'  # seo-tech T6
                f'<p class="small">Income tax is the same across India; what a state changes is professional tax, stamp duty '
                f'and registration on property, vehicle tax and its own schemes. Check with the state’s own department.</p>'
                f'</article></main>')
        kinds = sorted({r["kind"] for r in st.get("rows", [])})
        sdesc = (f"Tax breaks in {name}. {summ}" if st.get("summary") else
                 f"{name} ({kind.lower()}): no state-specific tax item is listed yet, so every all-India income-tax break still applies.")
        if len(sdesc) > seo.DESC_MAX and st.get("summary"):   # too long: a shorter lead, then whole "; " clauses, never a cut "…"
            parts = summ.rstrip(".").split("; ")
            sdesc = f"{name}: {parts[0]}."
            for q in parts[1:]:
                if len(sdesc[:-1] + "; " + q + ".") > seo.DESC_MAX:
                    break
                sdesc = sdesc[:-1] + "; " + q + "."
        covers = f" Covers {', '.join(k.lower() for k in kinds[:3])}."
        if kinds and st.get("summary") and len(sdesc + covers) <= seo.DESC_MAX:
            sdesc += covers
        page(f"states/{state_slug(name)}/", f"Tax breaks in {name}, {C.TAX_YEAR} | {C.SITE_NAME}", sdesc, body)
    body = (f'<main class="w"><article class="bp">{crumb((None, "States"))}<h1>Tax breaks by state</h1>'
            f'<p class="lede">Income tax is national, but your state sets professional tax, stamp duty on a home and a few '
            f'breaks of its own. Pick yours.</p><div class="hl" style="margin-top:24px">{"".join(items)}</div></article></main>')
    page("states/", f"Tax breaks by state and union territory | {C.SITE_NAME}",
         "Professional tax, stamp duty and state breaks for all 36 states and union territories.", body)


def build_mylist():
    data = {"breaks": {b["slug"]: [b["name"], b["line"], b["dl"], b["upto"], b["status"], b["regime"], law_tag(b)] for b in BR},
            "deadlines": {k: {"label": v["label"], "iso": v["iso"]} for k, v in C.DEADLINES.items()}}
    body = (f'<main class="w"><article class="bp">{crumb((None, "My list"))}<h1>My list</h1>'
            f'<p class="lede">The breaks you saved, soonest deadline first. It is kept in this browser, with no sign-up.</p>'
            f'<div id="mylist"><noscript><p class="none">My list needs JavaScript.</p></noscript></div>'
            f'<div class="keep" id="keep" hidden></div></article></main>'
            f'<script type="application/json" id="tb-list">{jdump(data)}</script>')
    page("my-list/", f"My list | {C.SITE_NAME}", "The tax breaks you saved, with their deadlines.", body,
         scripts=("mylist.js",))


def build_agent():
    prompt = home_prompt()
    ex = BYSLUG.get("hra-exemption", BR[0])
    files = [("breaks.md", "Every break, one line each, with its section, regime, figure, deadline and a link to its rules."),
             ("breaks.json", "Every field of every break: steps, what you need, what to watch, the law in both Acts."),
             (f"{ex['slug']}.md", "One break’s full rules. Every break has one: its slug and .md."),
             ("states.json", "Professional tax, stamp duty and state items for all 36 states and union territories."),
             ("llms.txt", "A map of the site for agents and crawlers."),
             ("llms-full.txt", "Every page on the site, with a one-line summary."), ("sitemap.xml", "Every page.")]  # seo-links T3
    fl = "".join(f'<a href="{C.BASE}{f}"><code>{C.SITE}/{f}</code><span>{E(d)}</span></a>' for f, d in files)
    body = (f'<main class="w"><article class="bp agent">{crumb((None, "For your agent"))}<h1>For your agent</h1>'
            f'<p class="lede">Everything here as plain Markdown and JSON, for Claude, ChatGPT or any assistant that reads '
            f'links. No key, no sign-up.</p>'
            f'<section><h2>The prompt</h2><p>Attach last year’s ITR, your Form 16 (now Form 130) and your AIS, and paste this.</p>'
            f'<div class="codel">{E(prompt)}</div><div class="acts2"><button class="btn" data-copy-from="tb-prompt">Copy the prompt</button>'
            f'{ask_links(prompt).replace(" small", "")}</div></section>'
            f'<section><h2>The files</h2><div class="files">{fl}</div>'
            f'{seo_more(WIDGET_LINE, ("verification-status/", "Figures still being checked are listed on ", "what we are still checking", "."))}</section>'
            f'<section><h2>What a break holds</h2><p>Each break has a name, a one-line summary, its topic and kind, who does it '
            f'(you, your employer, a CA or a lawyer), the regime it works in, the most it can save in a year and what that is '
            f'worked on, its deadline, who it is for, its section in the Income-tax Act, 1961 and, where checked, in the '
            f'Income-tax Act, 2025, an official place to check it, the steps, what you need and what to watch out for.</p>'
            f'<p>Figures are at the 30% slab plus 4% cess, before surcharge, unless the break names another rate. Never add '
            f'them up: many share a cap.</p></section></article></main>'
            f'<textarea id="tb-prompt" hidden>{E(prompt)}</textarea>')
    page("agent/", f"For your agent: TaxBachat as Markdown and JSON | {C.SITE_NAME}",
         "Every Indian income-tax break as Markdown and JSON, with a prompt for Claude or ChatGPT.", body)


def _sm(small):
    return f"<small>{small}</small>" if small else ""


# A field asking for the age on 31 March says how a 1 April birthday counts: the law takes an age as reached the day
# before the birthday, so someone born on 1 April 1967 is 60 for all of 2026-27 (tests/senior_crosscheck.js).
BORN_1_APRIL = "Someone born on 1 April is counted as turning a year older on 31 March, the day before."


def _age_sm(label, small):
    """The small hint of a field, with the 1 April note added when the field asks for an age on 31 March."""
    if re.search(r"\bage\b", label, re.I) and "31 March" in label + " " + (small or ""):
        note = f'<span class="b1a">{BORN_1_APRIL}</span>'
        return f"{small} {note}" if small else note
    return small


def _pa(p):
    return f' data-p="{p}"' if p else ""


def fld(fid, label, small="", ph="0", *, dec=False, neg=False, p=None, val="", kind="num"):
    """An amount field. dec keeps decimals (rates, years), neg allows a minus (losses), p ties it to the
    profile key p, kind="text" for words instead of an amount."""
    a = (" data-dec" if dec else "") + (" data-neg" if neg else "") + _pa(p)
    a += f' data-kind="{kind}"' if kind != "num" else ((' inputmode="numeric"' if fid.endswith("age") else ' inputmode="decimal"') if not neg else "")
    a += f' value="{E(val)}"' if val != "" else ""
    # Free text (names, companies, contacts) never goes into a share link; only searches, age lists and countries may.
    if kind == "text" and not (fid in ("q", "ages", "pages") or fid.startswith("ctry_")):
        a += " data-noshare"
    return (f'<div class="fld"><label for="{fid}">{label}{_sm(_age_sm(label, small))}</label>'
            f'<input type="text" id="{fid}" placeholder="{ph}" autocomplete="off"{a}></div>')


def seg(name, label, opts, small="", *, p=None, pick=0):
    bs = "".join(f'<button type="button" data-v="{v}" aria-pressed="{"true" if i == pick else "false"}"'
                 f'{" data-default" if i == pick and pick else ""}>{t}</button>' for i, (v, t) in enumerate(opts))
    aria = E(re.sub(r"<[^>]+>", "", label))
    return (f'<div class="fld sg"><label>{label}{_sm(_age_sm(label, small))}</label><div class="seg" data-seg="{name}" role="group" '
            f'aria-label="{aria}"{_pa(p)}>{bs}</div></div>')


def sel(fid, label, opts, small="", *, p=None, pick=None):
    os_ = "".join(f'<option value="{E(v)}"{" selected" if v == pick else ""}>{E(t)}</option>' for v, t in opts)
    return f'<div class="fld"><label for="{fid}">{label}{_sm(_age_sm(label, small))}</label><select id="{fid}"{_pa(p)}>{os_}</select></div>'


def chk(fid, label, small="", *, on=False, p=None):
    return (f'<div class="fld ck"><label for="{fid}">{label}{_sm(small)}</label>'
            f'<input type="checkbox" id="{fid}"{" checked" if on else ""}{_pa(p)}></div>')


def area(fid, label, small="", ph="", rows=6):
    return (f'<div class="fld ar"><label for="{fid}">{label}{_sm(small)}</label>'
            f'<textarea id="{fid}" rows="{rows}" placeholder="{E(ph)}" data-noshare spellcheck="false"></textarea></div>')


def datef(fid, label, small="", *, val=""):
    return (f'<div class="fld"><label for="{fid}">{label}{_sm(small)}</label>'
            f'<input type="date" id="{fid}"{f" value={chr(34)}{val}{chr(34)}" if val else ""}></div>')


def fset(legend, inner, note=""):
    return f'<fieldset class="fs"><legend>{legend}</legend>{f"<p>{note}</p>" if note else ""}{inner}</fieldset>'


def optional(summary, inner, small="Optional"):
    return f'<details class="opt2"><summary>{summary} <small>{small}</small></summary>{inner}</details>'


def rep(key, legend, inner, *, label="Row", add="Add another", least=1, most=30, note=""):
    """Rows the user can add, like trades or trips. Ids in inner end in _{i}: fld("amt_{i}", ...).
    tools.js numbers the rows; T.list(v, key) reads them back."""
    return (f'<fieldset class="fs rep" data-rep="{key}" data-label="{E(label)}" data-min="{least}" data-max="{most}">'
            f'<legend>{legend}</legend>{f"<p>{note}</p>" if note else ""}<template>{inner}</template>'
            f'<div class="reprows"></div><p class="repa"><button type="button" class="lnk repadd">{add}</button></p></fieldset>')


def calc_body():
    # Round 96 F8: salary and age first; the deductions row (#cded) stays hidden until calc.js finds that a deduction
    # could make the old regime cheaper, or one is already filled in (a link, or figures saved earlier).
    # Round 102 G1: #cbe, just above that row, says how much the old regime needs (calc.js needLine; English only).
    form = (
        '<form class="plate" id="cf" autocomplete="off" onsubmit="return false">'
        '<fieldset class="fs"><legend>Your pay</legend>'
        + fld("gross", "Gross salary", "A year, before tax. Type 15l, 15 lakh or 15,00,000", "15,00,000")
        + seg("age", "Your age", [("0", "Under 60"), ("60", "60 to 79"), ("80", "80+")], "On 31 March 2027")
        + '</fieldset><details class="opt2" id="cpay"><summary><span>Other income</span> <small><span>Basic pay</span>, NPS</small></summary>'
        '<fieldset class="fs"><legend>Income for the year</legend>'
        + fld("other", "Other income", "Interest, and rent after its 30% deduction")
        + fld("basic", "Basic pay plus DA", "Blank: half your salary, the floor under the labour codes", "auto")
        # round 102 G17: the payroll page's blank means something else; neither default may change (results would).
        + '<p class="small" lang="en-IN">If you leave basic pay blank, this page takes it as half your salary but our payroll declaration page takes it as 40%, '
          'so type the figure from your payslip to get matching answers.</p>'
        + fld("enps", "Your employer’s NPS contribution", "Counts in both regimes, up to a share of basic")
        + seg("emp", "Your employer", [("pvt", "Private"), ("govt", "Government")])
        + '</fieldset></details><p class="small" id="cbe" lang="en-IN" hidden></p><details class="opt2" id="cded" hidden><summary><span>Old-regime deductions</span> <small>Optional</small></summary>'
        '<fieldset class="fs">'
        + '<p>Only the old regime lets you take these off. Enter what you will actually pay or invest this year.</p>'
        + fld("hra", "HRA in your salary", "For the year")
        + fld("rent", "Rent you pay", "For the year")
        + seg("city", "Where you live", [("big", "Big 8 city"), ("other", "Elsewhere")],
              "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad")
        + fld("c80", "80C", "EPF, PPF, ELSS, life cover, tuition, home-loan principal. Cap ₹1.5 lakh")
        + fld("nps1b", "Your own NPS, 80CCD(1B)", "Cap ₹50,000, on top of 80C")
        + fld("d80", "Health insurance, 80D: you and family", "Cap ₹25,000, or ₹50,000 if you are 60 or older")
        + fld("d80p", "Health insurance, 80D: your parents", "Cap ₹25,000, or ₹50,000 if a parent is 60 or older")
        + seg("parsen", "Is a parent 60 or older?", [("no", "No"), ("yes", "Yes")])
        + fld("lta", "Leave travel allowance, LTA", "Fare for travel inside India, as in your payslip")
        + fld("home", "Home-loan interest", "A home you live in. Cap ₹2 lakh")
        + fld("e80", "Education-loan interest, 80E", "No cap")
        + fld("g80", "Donations you can deduct, 80G", "After the 50% or 100% rule")
        + fld("oth", "Other deductions", "80DD, 80DDB, 80U, 80TTA and the rest (now sections 123 to 154)")
        + fld("pt", "Professional tax", "Up to ₹2,500")
        + '</fieldset></details><p class="small"><button class="lnk" id="reset" type="button">Start again</button></p></form>'
    )
    out = (
        '<div class="plate out" aria-live="polite" data-empty><h2>Tax year 2026-27</h2><p class="verdict" id="verdict">Enter your salary to compare.</p>'
        '<p class="small" id="sub"></p><div class="cmp2"><div id="oldBox"><small>Old regime</small><b id="oldTax">₹0</b>'
        '<div class="bar2"><i id="oldBar" style="width:0"></i></div><dl id="oldDl"></dl></div><div id="newBox"><small>New regime'
        '</small><b id="newTax">₹0</b><div class="bar2"><i id="newBar" style="width:0"></i></div><dl id="newDl"></dl></div></div>'
        '<p class="hint" id="hint" hidden></p><details class="work" id="cworkw" hidden><summary>How we worked it out</summary>'
        '<ol id="cwork"></ol></details><p class="small">For resident individuals with salary. Includes the rebate, '
        'surcharge with marginal relief, and 4% cess. Capital gains taxed at special rates are left out. A guide, not advice. '
        'Your numbers stay in this browser.</p>' + SMALL_BTN + '<p class="tpr"><button class="btn ghost" id="clink" type="button">Copy link</button> '
        '<button class="btn ghost" id="cprint" type="button" hidden>Print or save as PDF</button></p></div>'
    )
    slabs_new = [("Up to ₹4 lakh", "Nil"), ("₹4 lakh to ₹8 lakh", "5%"), ("₹8 lakh to ₹12 lakh", "10%"),
                 ("₹12 lakh to ₹16 lakh", "15%"), ("₹16 lakh to ₹20 lakh", "20%"), ("₹20 lakh to ₹24 lakh", "25%"),
                 ("Over ₹24 lakh", "30%")]
    slabs_old = [("Up to ₹2.5 lakh (₹3 lakh at 60, ₹5 lakh at 80)", "Nil"), ("Up to ₹5 lakh", "5%"),
                 ("₹5 lakh to ₹10 lakh", "20%"), ("Over ₹10 lakh", "30%")]
    tbl = lambda rows: "".join(f"<tr><td>{a}</td><td><b>{b}</b></td></tr>" for a, b in rows)
    n_new = sum(1 for b in OPEN if b["regime"] in ("both", "new"))
    n_old = sum(1 for b in OPEN if b["regime"] == "old")
    body = (
        f'<main class="w"><article class="bp calcp">{crumb((None, "Old vs new"))}<h1>Old regime or new?</h1>'
        f'<div class="ldw"><p class="lede">Put in your salary and what you claim, and see which regime costs less for tax year {C.TAX_YEAR}, '
        f'by how much, and the deductions at which the old one starts to win. Not sure what you could claim? The '
        f'<a href="{C.BASE}salary-simulator/">salary simulator</a> works out the most you can save, step by step.</p><!--yrl-->{MORE_BTN}</div>'
        f'<div class="calc"{rbar_attr(True)}>{form}{out}</div>{NOJS_CSS}'
        f'<div class="vs" style="margin-top:48px"><div class="grid"><div><h2 style="margin:0 0 8px">The new regime</h2>'
        f'<table class="be"><thead><tr><th>Taxable income</th><th>Rate</th></tr></thead><tbody>{tbl(slabs_new)}</tbody></table>'
        f'<p class="small">No tax up to ₹12 lakh of taxable income, through the rebate, with marginal relief just above it. '
        f'A ₹75,000 standard deduction for salary and pension. {n_new} breaks on this site work in it. '
        f'<a href="{C.BASE}?rg=new">See them</a>.</p></div>'
        f'<div><h2 style="margin:0 0 8px">The old regime</h2><table class="be"><thead><tr><th>Taxable income</th><th>Rate</th>'
        f'</tr></thead><tbody>{tbl(slabs_old)}</tbody></table>'
        f'<p class="small">No tax up to ₹5 lakh of taxable income, through the rebate. A ₹50,000 standard deduction, and '
        f'{n_old} more breaks that only work here, from 80C and HRA to home-loan interest. '
        f'<a href="{C.BASE}?rg=old">See them all</a>.</p></div></div></div>'
        f'<section class="vs"><div class="sec"><h2>Where the old regime starts to win</h2><span>Under 60, salary only</span></div>'
        f'<table class="be" style="margin-top:12px"><thead><tr><th>Salary</th><th>Tax, new regime</th>'
        f'<th>Old regime wins once deductions pass</th></tr></thead><tbody>{be_rows()}</tbody></table>'
        f'<p class="small">Deductions are those beyond the standard deduction. Includes 4% cess.</p>'
        f'<p class="small" lang="en-IN">A dash means the new regime has no tax at that salary, so the old regime can at best match it.</p></section>'
        f'<section class="prose"><section><h2>How to choose</h2><p>With salary and no business income, you choose in the '
        f'return each year: tell your employer at the start of the year so TDS is right, and if you change your mind, '
        f'choose the other regime when you file by the due date.</p><p>With business or professional income, you can leave '
        f'the new regime once and come back once, by the due date of the return, so choose with care.</p></section></section>'
        f'</article></main>'
    )
    return body


def build_calc():
    body = calc_body().replace("<h1>Old regime or new?</h1>", "<h1>Old regime or new?</h1>" + HIU.switch_en("old-vs-new"), 1)
    body = body.replace(f"{MORE_BTN}</div>", f"{MORE_BTN}</div>" + f'<p class="go2"><a href="{C.BASE}professional-tax-planning/">Salaried? Plan your whole year in depth</a></p>', 1)
    body = body.replace("<h1>Old regime or new?</h1>", f"<h1>Old vs new tax regime calculator, {C.FY_LABEL}</h1>", 1).replace("<!--yrl-->", year_line(), 1)  # seo-titles OP-7, English only
    # Round 96 F8, English only: the two lighter ways in.
    body = body.replace('<div class="vs" style="margin-top:48px">', f'<p class="small">Don’t have the figures? Answer the <a href="{C.BASE}which-regime-quiz/">which '
                        f'regime quiz</a>. Want to see what could make up the break-even amount? Use the <a href="{C.BASE}regime-breakeven-finder/">breakeven '
                        f'finder</a>.</p><div class="vs" style="margin-top:48px">', 1)
    page("old-vs-new/", f"Old vs new tax regime calculator, {C.TAX_YEAR} | {C.SITE_NAME}",
         f"Which tax regime costs you less in {C.TAX_YEAR}, by how much, and the deductions at which the old regime wins.",
         body, scripts=rbar_scripts(True) + ("tax.js", "calc.js"), kind="tool")


def build_sections():
    rows = []
    for b in BR:
        if not b["new"] or b["gst"]:
            continue
        rows.append((b["old"], b["new"], b))
    rows.sort(key=lambda r: (natural(r[0]), r[2]["name"]))
    tr = "".join(f'<tr><td class="o">{E(o)}</td><td class="n">{E(n)}</td><td><a href="{b["url"]}">{E(b["name"])}</a></td></tr>'
                 for o, n, b in rows)
    unmapped = sum(1 for b in BR if not b["new"] and not b["gst"])
    body = (
        f'<main class="w"><article class="bp">{crumb((None, "Section finder"))}<h1>Old section, new number</h1>'
        f'<p class="lede">The Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026 and renumbered almost every '
        f'section. 80C is now 123, 80D is 126. Type the number you know.</p>'
        f'<label class="q secq"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
        f'aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>'
        f'<input id="sq" type="search" placeholder="80C, 24(b), 10(13A), HRA" aria-label="Find a section"></label>'
        f'<table class="stab" id="stab"><thead><tr><th>1961 Act</th><th>2025 Act</th><th>The break</th></tr></thead>'
        f'<tbody>{tr}</tbody></table><p class="none" id="snone" hidden>No match. Try the number alone, like 80C or 54.</p>'
        f'<p class="small">{len(rows)} breaks with a checked new number. {unmapped} more still show only the 1961 section: '
        f'their new numbers are being checked. The Income-tax Rules, 2026 replace the 1962 Rules in the same way. Looking for a form, such as Form 16 or 26AS? Use the <a href="{C.BASE}old-to-new-form-finder/">old to new form finder</a>.</p>'
        f'</article></main>'
    )
    page("sections/", f"Income-tax Act 1961 to 2025 section finder | {C.SITE_NAME}",
         "Find the new section number in the Income-tax Act, 2025 for 80C, 80D, 24(b), 10(13A) and more.", body,
         scripts=("sections.js",))


def changed_line(b):
    """A break's "changed" line on the new-for-2026-27 list. One that names the day the break ends (field "ends") is
    shown up to that day, India time, then its ended wording (ended_note())."""
    t = b["changed"]
    if not b.get("ends") or date_words(b["ends"]) not in t:
        return t
    after = (b.get("ended_text") or f"This was due to end on {date_words(b['ends'])}; check whether it was extended.")
    return Raw(until_text(b["ends"], E(t), E(after.rstrip(";,") + ("" if after.rstrip(";,").endswith(".") else "."))))


def build_new():
    items = [b for b in BR if b["newflag"]]
    body = (
        f'<main class="w"><article class="bp">{crumb((None, "What changed for 2026-27"))}<h1>What changed for 2026-27</h1>'
        f'<p class="lede">Tax year 2026-27 is the first under the Income-tax Act, 2025, which took over from the 1961 Act '
        f'on 1 April 2026. Most breaks carried over with new section numbers. These {len(items)} changed.</p>'
        f'<section class="sp"><h2>The new law, in four lines</h2><ul class="bullets">'
        f'<li>“Tax year” replaces the previous year and the assessment year: 2026-27 is the year you earn and the year it’s taxed for.</li>'
        f'<li>Form 16 from your employer is now Form 130.</li>'
        f'<li>The new regime’s slabs and its zero tax up to ₹12 lakh of taxable income are unchanged from 2025-26.</li>'
        f'<li>Section numbers changed: the <a href="{C.BASE}sections/">section finder</a> maps old to new.</li></ul></section>'
        f'<section class="sp"><h2>Breaks that changed</h2>{hl(items, sub=changed_line)}</section></article></main>'
    )
    page("new-for-2026-27/", f"What changed for tax year 2026-27 | {C.SITE_NAME}",
         f"{len(items)} income-tax breaks that changed for {C.TAX_YEAR}, the first year under the Income-tax Act, 2025.",
         body)


def build_about():
    # ---- BEGIN seo-eeat OP-8: the about page says what the site is, how each figure is checked, how mistakes are
    # corrected (#corrections, the Organization's correctionsPolicy in seo.py), how it is paid for and what it is not.
    # TODO(owner): add the maintainer's name and a way to contact them (other than GitHub issues) here, once the owner
    # decides to publish them. Do not invent a name or an email address.
    srcs = "".join(f'<li><a href="{E(u)}" rel="noopener">{E(n)}</a></li>' for n, u in C.SOURCES.values())
    B = C.BASE
    wn = (f' Fixes that change what a page says are listed on <a href="{B}whats-new/">what’s new</a>, newest first.'
          if "whats-new/" in EXTRA_RELS else "")
    law = (f' Changes in the law itself, such as a new rate or a new form, are on <a href="{B}changes/">changes in the law</a>.'
           if "changes/" in EXTRA_RELS else "")
    body = (
        f'<main class="w"><article class="bp prose">{crumb((None, "About"))}<h1>About {C.SITE_NAME} and how we check</h1>'
        f'<p class="lede">What {C.SITE_NAME} is, why it exists, where every figure comes from, how it is checked and what '
        f'happens when something is wrong.</p>'
        f'<section><h2>What {C.SITE_NAME} is</h2><p>{C.SITE_NAME} is a free website that lists every choice an individual, '
        f'a family (HUF) or a small business in India can make that lowers income tax, delays it or avoids interest and '
        f'penalties, for tax year {C.TAX_YEAR}. Each break has its own page: what it can save, who can use it, which regime '
        f'it works in, its deadline, its section in the Income-tax Act, 1961 and, where checked, in the Income-tax Act, 2025, '
        f'and the steps to claim it. Calculators work out the figures on your own numbers.</p>'
        f'<p>A few GST choices for freelancers and small businesses are included. Company tax, customs and goods-specific '
        f'GST rates are not.</p></section>'
        f'<section><h2>Why it exists</h2><p>The rules that save tax are spread across the Act, the Rules, circulars, '
        f'notifications and the forms on the e-filing portal. Much of what is written about them is selling a product, and '
        f'much of it is out of date. {C.SITE_NAME} puts every break in one place, in plain words, with the section it comes '
        f'from and the official page to check it against, so you can see what applies to you before you speak to anyone '
        f'or buy anything.</p></section>'
        f'<section><h2>How every figure is checked</h2><ul class="bullets">'
        f'<li><b>Tied to the law.</b> Every break names its section in the Income-tax Act and links to the official '
        f'source it was checked against. A section number under the Income-tax Act, 2025 is shown only where it has been '
        f'checked against a published table; the rest say “being checked”.</li>'
        f'<li><b>Official sources.</b> Figures are checked against the Income-tax Act, 2025, the Income-tax Rules, 2026, the '
        f'Finance Act and the official pages below.</li>'
        f'<li><b>A visible checked date.</b> Each break page says when it was last checked against the law, and each '
        f'calculator says when its rates, limits and rules were last checked and against what.</li>'
        f'<li><b>One set of rates.</b> The slabs, rates and limits the calculators use are kept in one place, and '
        f'automated checks compare the figures written on every page with them before the site is published.</li>'
        f'<li><b>Open points are listed.</b> Anything not yet confirmed from an official source is hedged on the page '
        f'and logged on a verification list in the site’s public source. The points that matter to visitors are on '
        f'<a href="{B}verification-status/">what we are still checking</a> until they are settled.</li></ul>'
        f'<p>Official sources used across the site:</p><ul class="bullets">{srcs}</ul>'
        f'{seo_more(("verification-status/", "Every point still open is on ", "what we are still checking", "."), ("glossary/", "Words such as rebate, surcharge and cess are explained in the ", "tax glossary", "."))}</section>'
        f'<section><h2>How “up to” is worked out</h2><p>The most a break can save in one year, at the 30% slab plus 4% cess '
        f'(31.2%), before surcharge, unless the break names another rate, such as 12.5% on long-term gains on shares. The '
        f'line under each figure says what it is worked on. Where the saving depends on your own numbers, it says '
        f'“Depends”.</p></section>'
        f'<section id="corrections"><h2>Corrections</h2><p>If a figure, a date or a rule on this site is wrong or out of '
        f'date, we want to know.</p><ul class="bullets">'
        f'<li><b>How to report it.</b> Every break has a “Report a mistake” link and every calculator a “Tell us” link. '
        f'Both open a public <a href="{E(REPO_ISSUES)}" rel="noopener">GitHub issue</a>. Say what you found and include a '
        f'link to the rule or the official page.</li>'
        f'<li><b>Keep it general.</b> Issues are public. Do not include your PAN, your income or anything else about '
        f'yourself.</li>'
        f'<li><b>What happens next.</b> The report is checked against the official source. If the page is wrong, it is '
        f'corrected, its checked date is updated, and any point that cannot be settled yet is hedged on '
        f'the page and added to the verification list.</li>'
        f'<li><b>Where fixes are logged.</b>{wn}{law} The full history of every change is in the site’s public source.</li>'
        f'</ul></section>'
        f'<section><h2>How it is paid for, and what it does not do</h2><ul class="bullets">'
        f'<li>No advertising, no sponsored listings and no affiliate income. No product on this site is ranked because '
        f'someone paid for it.</li>'
        f'<li>No analytics and no tracking. The site sets no cookies and loads nothing from other sites.</li>'
        f'<li>No accounts. Calculators run in your browser, and nothing you type is sent to a server. '
        f'<a href="{B}privacy/">Privacy</a> says what is kept on your device and how to clear it.</li></ul></section>'
        f'<section><h2>Information, not advice</h2><p>This is general information, not tax advice. Rules change and your '
        f'situation matters: check with a chartered accountant before you act. The figures on this site have not been '
        f'reviewed by a chartered accountant.</p>'
        f'<p>{C.SITE_NAME} is not the Income Tax Department and is not affiliated with it or with any government body. '
        f'To file a return or pay tax, use the official <a href="{E(C.SOURCES["efile"][1])}" rel="noopener">'
        f'{E(C.SOURCES["efile"][0])}</a>.</p></section></article></main>'
    )
    # ---- END
    page("about/", f"About {C.SITE_NAME} and how we check our figures",
         f"What {C.SITE_NAME} is, how every figure is checked against the Income-tax Act and official sources, how to "
         f"report a mistake, and what the site is not.", body)

# ---------------------------------------------------------------- files for agents

def build_files():
    head = (f"# Income-tax breaks in India, tax year {C.TAX_YEAR}\n\nFrom {C.SITE}/. Every break with its section in the "
            f"Income-tax Act, 1961 (and the 2025 Act where checked), the regime it works in, the most it can save in a year "
            f"at the 30% slab plus 4% cess unless stated, and its deadline. Updated {C.UPDATED_WORDS}. Information, not advice. "
            f"Never add figures up: many share a cap.\n")
    parts = [head]
    for tk, (tl, _) in C.TOPICS.items():
        g = [b for b in BR if b["topic"] == tk]
        if g:
            parts.append(f"\n## {tl}\n\n" + "\n".join(md_line(b) for b in g) + "\n")
    write("breaks.md", "".join(parts))

    def jb(b):
        D = C.DEADLINES.get(b["dl"])
        return {
            "slug": b["slug"], "name": b["name"], "summary": b["line"], "intro": b["lede"],
            "topic": C.TOPICS[b["topic"]][0], "kind": kind_tag(b), "done_by": C.BY[b["by"]][0],
            "regime": b["regime"], "up_to_inr": b["upto"] or None, "worked_on": b["basis"] or None,
            "rate": b["rate"], "deadline": ({"label": D["long"] if D["iso"] else D["label"], "date": D["iso"] or None}
                                            if D else None),
            "for": [C.WHO[w][0] for w in b["who"]],
            "law": {"income_tax_act_1961": b["old"].replace(", omitted", "") if law_kind(b) in ("sec", "omitted") and b["old"] else None,
                    "income_tax_act_2025": b["new"] or None,
                    "other": b["old"] if law_kind(b) in ("gst", "finance") else None,
                    "in_words": law_sentence(b)},
            "source": {"name": C.SOURCES[b["src"]][0], "url": C.SOURCES[b["src"]][1]},
            "sources": [{"name": n, "url": u} for n, u in b.get("refs", [])], "checked": b.get("checked") or None,
            "changed_for_2026_27": b["changed"] or None, "status": b["status"],
            "steps": [{"title": t, "detail": d} for t, d in b["steps"]], "need": b["need"], "watch_out": b["watch"],
            "url": b["abs"], "markdown": b["mdurl"],
        }
    data = {"site": C.SITE + "/", "tax_year": C.TAX_YEAR, "law": "Income-tax Act, 2025", "updated": C.UPDATED,
            "note": "Information, not advice. Figures are at the 30% slab plus 4% cess before surcharge unless rate says "
                    "otherwise. Many breaks share a cap, so never add them up.",
            "count": len(BR), "breaks": [jb(b) for b in BR]}
    write("breaks.json", json.dumps(data, ensure_ascii=False, indent=1) + "\n")

    st = {"tax_year": C.TAX_YEAR, "updated": C.UPDATED, "states": [
        {"code": c, "name": n, "union_territory": c in C.UNION_TERRITORIES, "url": f"{C.SITE}/states/{state_slug(n)}/",
         "summary": S.get(c, {}).get("summary") or None, "items": S.get(c, {}).get("rows", []),
         "notes": [{"break": s, "note": t, "url": BYSLUG[s]["abs"]} for s, t in S.get(c, {}).get("notes", {}).items()
                   if s in BYSLUG]}
        for c, n in sorted(C.STATES.items(), key=lambda x: x[1])]}
    write("states.json", json.dumps(st, ensure_ascii=False, indent=1) + "\n")

    L = [f"# {C.SITE_NAME}", "",
         f"> Every income-tax break in India for tax year {C.TAX_YEAR}, the first year under the Income-tax Act, 2025: what "
         f"each saves, its deadline, whether it works in the new regime, and its section in the 1961 and 2025 Acts. "
         f"Information, not advice.", "",
         "## Files", "", f"- [Every break as Markdown]({C.SITE}/breaks.md)", f"- [Every break as JSON]({C.SITE}/breaks.json)",
         f"- [States as JSON]({C.SITE}/states.json)", f"- [Salary tax-saving simulator]({C.SITE}/salary-simulator/)",
         f"- [Old vs new regime calculator]({C.SITE}/old-vs-new/)",
         f"- [Section finder, 1961 to 2025]({C.SITE}/sections/)", f"- [Every calculator as JSON]({C.SITE}/tools.json)",
         "", "## Breaks", ""]
    L += [f"- [{b['name']}]({b['mdurl']}): {b['line']}" for b in BR]
    if TOOLS:
        L += ["", "## Calculators", "", "Each runs in the browser; nothing you type leaves it.", ""]
        L += [f"- [{t['name']}]({C.SITE}/{t['slug']}/): {t['blurb']}" for t in sorted(TOOLS, key=lambda t: (t['order'], t['name']))]
    langs = []  # the Languages section: each built language's hub (/<code>/, when a page is there) and its pages
    for c in I18N.codes():
        Lr, hub = i18n.get(c), f"{c}/"
        order = {f"{c}/{r}": i for i, r in enumerate(I18N.scope(c))}
        rows = sorted(((r, t, d) for x, r, t, d in LANG_PAGES if x == c and r != hub), key=lambda x: order[x[0]])
        langs += ["", f"### {Lr['native']} ({Lr['name']}, {Lr['tag']}{', right to left' if Lr['dir'] == 'rtl' else ''})", ""]
        if (OUT / hub / "index.html").exists() and C.SITE + "/" + hub in PAGE_INFO:
            t, d = PAGE_INFO[C.SITE + "/" + hub]
            langs.append(f"- [{t}]({C.SITE}/{hub}): {d}")
        langs += [f"- [{t}]({C.SITE}/{r}): {d}" for r, t, d in rows]
    if langs:
        L += ["", "## Languages", "", "The site in Indian languages. Each page is its English page with the words translated: the same "
              "calculator and figures, and where the two differ the English page prevails. Codes are BCP 47.", *langs]
    in_langs = set(re.findall(r"\]\((\S+?)\)", "\n".join(langs)))
    other = [pg for pg in EXTRA_PAGES if f"{C.SITE}/{pg['rel']}" not in in_langs]
    if other:
        L += ["", "## Other pages", ""]
        L += [f"- [{pg['title']}]({C.SITE}/{pg['rel']}): {pg['desc']}" for pg in other]
    listed = set(re.findall(r"\]\((\S+?)\)", "\n".join(L))) | {b["abs"] for b in BR} | {C.SITE + "/"}
    hubs = [(u, t, d) for u, (t, d) in PAGE_INFO.items() if u not in listed]
    if hubs:
        L += ["", "## Lists and hubs", "", "Breaks grouped by topic, by who you are, by deadline and by state, and the calculator groups.", ""]
        L += [f"- [{re.sub(r' [|] ' + re.escape(C.SITE_NAME) + '$', '', t)}]({u}): {d}" for u, t, d in sorted(hubs)]
    # ---- BEGIN seo-links T3: the full map is llms-full.txt; llms.txt is a short curated index that points to it.
    L[0] = f"# {C.SITE_NAME}: every page"
    write("llms-full.txt", "\n".join(L) + "\n")
    write("llms.txt", llms_short())
    # ---- END


# ---- BEGIN seo-links T3: the short llms.txt (under LLMS_MAX bytes: tests/seo_links.py)
LLMS_MAX = 60_000
LLMS_KEY = [("", "Every tax break, with filters"), ("all/", "Every break, A to Z"), ("calculators/", "Every calculator"),
            ("income-tax-on-salary/", "Income tax on every salary from ₹5 lakh to ₹1 crore"),
            ("new-for-2026-27/", "What changed for this tax year"), ("guides/", "Guides for your situation"),
            ("topics/", "Breaks by topic"), ("states/", "Breaks by state and union territory"),
            ("sections/", "Old to new section finder, 1961 to 2025"), ("calendar/", "Tax calendar"), ("ask/", "Ask a question"),
            ("changes/", "Changes in the law"), ("glossary/", "Tax glossary"), ("verification-status/", "What is still being checked"),
            ("agent/", "For your AI agent: the prompt and the files"), ("about/", "How we check")]
LLMS_TOP = ["income-tax-calculator", "old-vs-new", "salary-simulator", "in-hand-salary-calculator", "income-tax-slab-calculator",
            "hra-calculator", "regime-breakeven-finder", "advance-tax-calculator", "capital-gains-statement-analyser",
            "which-itr-form", "form-16-reader", "notice-explainer", "missing-tax-benefits", "tax-saving-plan",
            "gratuity-calculator", "late-filing-fee-calculator", "professional-tax-planning"]


def llms_short():
    built = set(PAGE_INFO)
    S_ = C.SITE + "/"

    def line(rel, text):
        return f"- [{text}]({S_}{rel})" if S_ + rel in built else None
    L = [f"# {C.SITE_NAME}", "",
         f"> Every income-tax break in India for tax year {C.TAX_YEAR}, the first year under the Income-tax Act, 2025: what "
         f"each saves, its deadline, whether it works in the new regime, and its section in the 1961 and 2025 Acts; and "
         f"{len(hub_entries())} calculators that run in the browser. Information, not advice.", "",
         "This is the short map. The full one, every page with a one-line summary, is llms-full.txt (first under Files).", "",
         "## Files", "", f"- [Every page, with its summary]({S_}llms-full.txt)", f"- [Every break as Markdown]({S_}breaks.md)",
         f"- [Every break as JSON]({S_}breaks.json)", f"- [States as JSON]({S_}states.json)", f"- [Every calculator as JSON]({S_}tools.json)",
         f"- [Sitemap]({S_}sitemap.xml)", "", "## Key pages", ""]
    L += [x for x in (line(r, t) for r, t in LLMS_KEY) if x]
    L += [x for x in (line(f"deadlines/{d['slug']}/", d["title"]) for d in C.DEADLINES.values()) if x]
    L += ["", "## Top calculators", ""]
    names = {e["slug"]: (e["name"], e["blurb"]) for e in hub_entries()}
    L += [f"{x}: {names[s][1]}" for s, x in ((s, line(s + "/", names[s][0])) for s in LLMS_TOP if s in names) if x]
    L += [x for x in (line(f"calculators/{v[1]}/", f"{v[0]} calculators") for v in GROUPS.values()) if x]
    langs = [(c, i18n.get(c)) for c in I18N.codes() if S_ + c + "/" in built]
    if langs:
        L += ["", "## Languages", "", "Each language's own page lists its translated pages; llms-full.txt lists them all.", ""]
        L += [f"- [{Lr['native']} ({Lr['name']}, {Lr['tag']})]({S_}{c}/)" for c, Lr in langs]
    text = "\n".join(L) + "\n"
    assert len(text.encode("utf-8")) < LLMS_MAX, "llms.txt is too long: keep it a short map"
    return text
# ---- END


# The salary simulator's steps: key used by sim.js, the break it draws its how-to from, and its label in the plan.
SIM_PAY = [("meal", "meal-vouchers", "Meal cards"), ("phone", "phone-and-internet-bills", "Phone and internet bills"),
           ("gifts", "gifts-from-your-employer", "Gift vouchers"), ("enps", "employer-nps-contribution", "Employer NPS")]
SIM_OLD = [("hra", "hra-exemption", "HRA on your rent"), ("lta", "leave-travel-allowance", "Leave travel allowance"),
           ("c80", "section-80c", "80C: EPF, ELSS, PPF and more"), ("nps1b", "nps-extra-50000", "Your own NPS"),
           ("d80", "health-insurance-80d", "Your health insurance"),
           ("d80p", "parents-health-insurance-80d", "Your parents’ health insurance"),
           ("home", "home-loan-interest-24b", "Home-loan interest"),
           ("edu", "education-loan-interest-80e", "Education-loan interest")]
SIM_MORE = ["restructure-your-ctc", "claim-what-your-employer-missed", "car-from-your-employer",
            "childrens-education-allowance", "employer-pf-contribution", "disabled-dependant-80dd", "donations-80g",
            "leave-encashment"]


def how_card(key, b):
    steps = "".join(f"<li><div><b>{E(t)}</b><span>{E(d)}</span></div></li>" for t, d in b["steps"])
    watch = "".join(f"<li>{E(x)}</li>" for x in b["watch"])
    return (f'<section class="how" id="how-{key}"><h3>{E(b["name"])}</h3>'
            f'<p class="tags">{regime_tag(b)}<span>{E(law_tag(b))}</span></p><p class="hl1">{E(b["line"])}</p>'
            f'<p class="mine" data-how="{key}" hidden></p><div class="hc"><div><h4>How to do it</h4><ol class="steps">{steps}</ol>'
            f'</div><div><h4>Watch out for</h4><ul class="bullets">{watch}</ul>'
            f'<p class="small"><a href="{b["url"]}">Everything about {E(b["short"])}</a></p></div></div></section>')


def build_sim():
    for _, s, _ in SIM_PAY + SIM_OLD:
        assert s in BYSLUG, f"simulator step {s} is missing from the data"
    form = (
        '<form class="plate" id="sf" autocomplete="off" onsubmit="return false">'
        '<fieldset class="fs"><legend>Your salary</legend>'
        + fld("salary", "Salary for the year", "Gross, before tax. Type 15l, 15 lakh or 15,00,000", "15,00,000")
        + fld("rent", "Rent you pay a month", "Blank if you own your home or live with family")
        + fld("home", "Home-loan interest a year", "On a home you live in, or would if not for your job. Your share if the loan is joint")
        + fld("prin", "Home-loan principal a year", "The part of your EMIs that pays off the loan. It counts in 80C")
        + seg("age", "Your age", [("0", "Under 60"), ("60", "60 to 79"), ("80", "80+")], "On 31 March 2027")
        + seg("emp", "Your employer", [("pvt", "Private"), ("govt", "Government")])
        + seg("city", "Where you live", [("big", "Big 8 city"), ("other", "Elsewhere")],
              "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad")
        + '</fieldset><details class="opt2" id="sopt"><summary>Your pay, education loan and parents <small>Optional</small></summary>'
        + '<fieldset class="fs"><legend>Your pay, if you know it</legend>'
        + '<p>Leave these blank and we use a typical pay structure, shown in grey. Your payslip or CTC letter has the real figures.</p>'
        + fld("basic", "Basic pay plus DA", "A year. Blank: half your salary, the floor under the labour codes", "auto")
        + fld("hra", "HRA in your salary", "A year. Blank: half of basic in a big 8 city, 40% elsewhere", "auto")
        + fld("epf", "Your own EPF", "A year. Blank: 12% of basic", "auto")
        + fld("lta", "LTA in your salary", "A year, if your pay has it")
        + fld("pt", "Professional tax", "A year. None in Delhi, Haryana, UP and some others", "2,500")
        + '</fieldset><fieldset class="fs"><legend>Education loan and parents</legend>'
        + fld("edu", "Education-loan interest", "A year, on a loan for you, your spouse or children")
        + seg("par", "Your parents’ health cover", [("u60", "Under 60"), ("60", "60 or over"), ("none", "Not paying")],
              "If you pay for it")
        + '</fieldset></details><p class="small"><button class="lnk" id="sreset" type="button">Start again</button></p></form>'
    )
    out = (
        '<div class="plate out" aria-live="polite" data-empty><h2>Tax year 2026-27</h2>'
        '<p class="verdict" id="sv">Enter your salary to see your plan.</p><p class="small" id="ssub"></p>'
        '<div class="cmp2"><div id="nBox"><small id="nLab">New regime, your plan</small><b id="nTax">₹0</b>'
        '<div class="bar2"><i id="nBar" style="width:0"></i></div><dl id="nDl"></dl></div>'
        '<div id="oBox"><small id="oLab">Old regime, your plan</small><b id="oTax">₹0</b>'
        '<div class="bar2"><i id="oBar" style="width:0"></i></div><dl id="oDl"></dl></div></div>'
        '<p class="hint" id="shint" hidden></p>'
        f'<div class="acts2"><button class="btn" id="scp" type="button">Copy my plan</button>'
        f'<button class="btn ghost" id="swa" type="button">{WA}Share on WhatsApp</button>'
        '<button class="btn ghost" id="slink" type="button">Copy link</button></div>'
        '<p class="tpr"><button class="btn ghost" id="sprint" type="button" hidden>Print or save as PDF</button></p>'
        f'<p class="go2"><a href="{C.BASE}professional-tax-planning/">Want more depth? Professional tax planning: restructure your salary, plan month by month, family moves and three years</a></p>'
        '<p class="small">For a resident with salary as the only income. Includes the rebate, surcharge with marginal '
        'relief and 4% cess. A guide, not advice: check your figures with HR or a CA before you act. Your numbers stay '
        'in this browser.</p>' + SMALL_BTN + '</div>'
    )
    plans = (
        '<div id="plans" hidden>'
        '<section class="vs"><div class="sec"><h2>Your plan in the new regime</h2><span id="pnSum"></span></div>'
        '<p class="sub">The default. Only a few things come off, all of them switches in how your employer pays you. '
        'Untick any step you can’t take.</p><div class="pl" id="lvNew"></div></section>'
        '<section class="vs"><div class="sec"><h2>Your plan in the old regime</h2><span id="poSum"></span></div>'
        '<p class="sub">The same pay switches, plus HRA and the deductions that need you to rent, invest or insure. '
        'Untick any step you can’t take.</p><div class="pl" id="lvOld"></div></section></div>'
    )
    hows = ("".join(how_card(k, BYSLUG[s]) for k, s, _ in SIM_PAY),
            "".join(how_card(k, BYSLUG[s]) for k, s, _ in SIM_OLD))
    when = [
        ("At the start of the year, or when you join",
         "Tell your employer which regime you want, so the right tax is taken from each month’s pay. Ask HR which "
         "parts of your pay you can switch, such as NPS, meal cards and phone bills; most employers allow it once a year, "
         "usually in April."),
        ("Through the year",
         "Invest every month rather than in a March rush: an ELSS SIP, PPF deposits, NPS. Pay rent and premiums by bank "
         "transfer or UPI, and keep every receipt."),
        ("January to March",
         "Give your employer your proofs with Form 124, the old Form 12BB: rent receipts, your landlord’s PAN if the rent "
         "is over ₹1 lakh a year, premium receipts, investment statements and the home-loan interest certificate."),
        ("By 31 March 2027<span data-days=\"2027-03-31\"></span>",
         "The last day to invest, pay premiums or donate for 2026-27. Money paid on 1 April counts for next year.", MAR31_UNTIL),
        ("Tax year 2026-27 has ended",
         "It ended on 31 March 2027. The same steps apply for 2027-28, by 31 March 2028.", MAR31_FROM),
        ("By mid-June 2027",
         "Your employer gives you Form 130, the old Form 16. Check it against your AIS and Form 26AS on the income-tax portal."),
        ("By 31 July 2027",
         "File your return. With salary and no business income you choose the regime in it, and can claim anything your "
         "employer missed. Pay any tax still due before you file."),
    ]
    when_html = "".join(f"<li{x[2] if len(x) > 2 else ''}><div><b>{x[0]}</b><span>{E(x[1])}</span></div></li>" for x in when)
    care = [
        ("Tax saved isn’t money earned.", "₹1.5 lakh in 80C saves at most ₹46,800, and only in the old regime. Invest in "
         "what you would want anyway, and know the lock-in: ELSS 3 years, a tax-saver FD 5, PPF 15, NPS until 60."),
        ("Skip insurance sold as a tax saver.", "Buy term cover and health cover. Only premium up to 10% of the sum assured "
         "counts for 80C, and big premiums can make the payout taxable."),
        ("Every claim needs proof.", "Rent receipts and an agreement, the landlord’s PAN above ₹1 lakh a year of rent, and "
         "Form 124 now asks how you are related to your landlord. Rent to a parent works only if the money really moves "
         "and they show it as income."),
        ("Pay by bank or UPI.", "Health premiums paid in cash don’t count, though check-ups can, and nor do cash donations "
         "over ₹2,000."),
        ("Your return must match AIS and Form 130.", "Claims are matched against what employers, banks and landlords "
         "report, and misreporting can cost a penalty of 200% of the tax."),
        ("Pay switches change your take-home.", "NPS money is locked until 60, and cutting basic pay lowers your PF and "
         "gratuity. Employer EPF, NPS and superannuation over ₹7.5 lakh a year in total are taxed."),
        ("You can change regime each year.", "With salary only, choose in each year’s return. With business income you "
         "can leave the new regime only once."),
        ("Other income changes the answer.", "Interest, rent or capital gains are left out here. Add them in the "
         f'<a href="{C.BASE}old-vs-new/">old vs new calculator</a>.'),
    ]
    care_html = "".join(f"<li><b>{E(a)}</b> {b if '<a ' in b else E(b)}</li>" for a, b in care)
    more = [BYSLUG[s] for s in SIM_MORE if s in BYSLUG]
    data = {"lv": {k: {"name": n, "url": BYSLUG[s]["url"]} for k, s, n in SIM_PAY + SIM_OLD}}
    body = (
        f'<main class="w"><article class="bp calcp">{crumb((None, "Salary simulator"))}'
        f'<h1>{nw("How much tax can you save on your salary?")}</h1>'
        f'<div class="ldw"><p class="lede">Put in your salary and see the most you can cut your tax for {C.TAX_YEAR}, in the new regime and '
        f'the old: each step, what it saves, how to do it and what to watch out for.</p>{MORE_BTN}</div>'
        f'<div class="calc"{rbar_attr(True)}>{form}{out}</div>{NOJS_CSS}{plans}'
        f'<section class="vs"><div class="sec"><h2>How to do each step</h2><span>Works in both regimes</span></div>'
        f'{hows[0]}</section>'
        f'<section class="vs"><div class="sec"><h2>Old regime only</h2><span>Rent, invest, insure, borrow</span></div>'
        f'{hows[1]}</section>'
        f'<section class="vs"><div class="sec"><h2>When to do what</h2><span>For tax year {C.TAX_YEAR}</span></div>'
        f'<ol class="steps">{when_html}</ol></section>'
        f'<section class="vs"><div class="sec"><h2>Before you act</h2><span>For any plan</span></div>'
        f'<ul class="bullets care">{care_html}</ul></section>'
        f'<section class="vs"><div class="sec"><h2>More for salaried people</h2>'
        f'<span><a href="{C.BASE}for/salaried/">Every break for salaried people</a></span></div>{hl(more)}</section>'
        f'</article></main><script type="application/json" id="tb-sim">{jdump(data)}</script>'
    )
    page("salary-simulator/", f"Salary tax-saving simulator, {C.TAX_YEAR} | {C.SITE_NAME}",
         f"Enter your salary and see the most you can save in tax in {C.TAX_YEAR}, in the old and new regimes, step by "
         f"step, with how to do each and what to watch out for.", body, scripts=rbar_scripts(True) + ("tax.js", "sim.js"),
         kind="tool")


# ---------------------------------------------------------------- calculators from _src/tools/

# Groups for the calculators hub: key -> (name, url slug under calculators/, one line).
GROUPS = {
    "tax": ("Your tax", "your-tax", "Your total tax, the regime choice, slabs, advance tax and year-by-year comparisons."),
    "salary": ("Salary and pay", "salary", "Take-home pay, allowances, bonuses, job changes and leaving a job."),
    "invest": ("Investments and capital gains", "investments", "Shares, funds, property, gold, crypto, ESOPs and trading."),
    "schemes": ("Savings schemes", "savings-schemes",
                "PPF, NPS, Sukanya Samriddhi, SCSS and the rest: what they pay and how they are taxed."),
    "filing": ("Filing and notices", "filing", "Which ITR, your documents, matching TDS, refunds, late returns and notices."),
    "business": ("Business, freelancing and GST", "business", "Presumptive tax, audits, freelancing and the GST toolkit."),
    "nri": ("NRIs and abroad", "nri", "Residential status, NRE and NRO, tax treaties, foreign tax credit and coming home."),
    "family": ("Family, seniors and retirement", "family", "Couples, parents, children, gifts, HUFs, seniors and pensions."),
    "money": ("Loans, homes and planning", "planning", "Home and car loans, rent or buy, TDS and TCS, goals and insurance."),
    "vehicle": ("Vehicle loans", "vehicle-loans",
                "Car, two-wheeler and EV loans: EMI, what you can borrow, the real interest rate, prepaying, refinancing, "
                "lease or buy, and the tax angle."),
}
# ---- BEGIN round-66 credit-card-reward-calculator (topic hubs linked under a calculators group page; used in build_tools)
GROUP_HUBS = {"money": f'<p class="small" style="margin-block-start:20px">More on cards: <a href="{C.BASE}credit-card/">Credit card: '
                       f'rewards, costs and tax</a></p>'}
# ---- END round-66 credit-card-reward-calculator
# Calculators built elsewhere in this file, listed in the hubs as well.
PINNED = [
    dict(slug="old-vs-new", group="tax", name="Old vs new regime calculator",
         blurb="Which regime costs you less this year, by how much, and where the old one starts to win."),
    dict(slug="salary-simulator", group="salary", name="Salary tax-saving simulator",
         blurb="The most you can cut the tax on your salary, step by step, in both regimes."),
    dict(slug="sections", group="filing", name="Section finder, 1961 to 2025",
         blurb="Find a section’s new number in the Income-tax Act, 2025."),
]
TOOL_FIELDS = {"slug", "group", "name", "blurb", "h1", "lede", "form", "script", "sources", "verified", "title", "desc",
               "out", "empty", "out_title", "small", "sections", "related", "keywords", "example", "data", "css",
               "layout", "regime", "also", "scripts", "who", "order", "kind", "assume", "sample", "pre", "ids", "rates", "next", "rbar"}


def steps_html(items):
    """[(title, detail)] as the numbered steps used across the site."""
    return '<ol class="steps">' + "".join(f"<li><div><b>{t}</b><span>{d}</span></div></li>" for t, d in items) + "</ol>"


def bullets_html(items):
    return '<ul class="bullets">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def table_html(head, rows, cls=""):
    th = "".join(f"<th>{h or '<span class=vh>Item</span>'}</th>" for h in head)
    tb = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tscroll"><table class="tt {cls}"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'


def faq_html(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"


def day_after(iso):
    return (datetime.date.fromisoformat(iso) + datetime.timedelta(days=1)).isoformat()


def until_text(iso, now, after="", tag="span"):
    """HTML text that names a date: `now` is shown up to and including iso (India time) and removed after it by
    site.js dated(); `after`, if given, is shown from the next day. Both are built hidden, like every dated line."""
    out = f'<{tag} data-until="{iso}" hidden>{now}</{tag}>'
    if after:
        out += f'<{tag} data-from="{day_after(iso)}" hidden>{after}</{tag}>'
    return out


def next_year_words(iso):
    """2027-03-15 -> 15 March 2028: the same date a year on."""
    return date_words(f"{int(iso[:4]) + 1}{iso[4:]}")


# What a dated deadline reads once it has passed (deadline pages and the guides' "What is the deadline?").
DL_PAST = {"dec15": "the third advance tax instalment for 2026-27", "mar15": "the last advance tax instalment for 2026-27",
           "dec31": "the last day for a belated return for 2025-26", "mar31": "the last day of tax year 2026-27",
           "itr": "the due date of a 2026-27 return without business income",
           "itrbiz": "the due date of a 2026-27 business return with no audit"}


def dl_passed(key):
    """The past-tense line (HTML) for a dated deadline in config.DEADLINES, and what comes next."""
    D = C.DEADLINES[key]
    t = E(f"{D['long']}, {DL_PAST[key]}, has passed.")
    if key in ("itr", "itrbiz"):
        return t + " A late return for 2026-27 can still be filed by 31 December 2027, with a fee."
    if key == "dec31":
        R = C.DEADLINES["mar31"]
        return t + until_text(R["iso"], f" A filed 2025-26 return can still be revised until {E(R['long'])}.")
    return t + E(f" The same steps apply for 2027-28, by {next_year_words(D['iso'])}.")


def rate_note():
    """Beside small-savings rates: a neutral line that is true in any quarter, and, from the day after the quarter in
    config.RATE_QTR ends (site.js shows [data-from]), a lead-in saying these were that quarter's rates."""
    R = C.RATE_QTR
    links = " or ".join(f'{"the " if n.startswith("the ") else ""}<a href="{u}">{E(n.removeprefix("the "))}</a>' for n, u in C.RATE_CHECK)
    # Round 61: from the day after, also say the next quarter's rates are not on the site yet (without naming that
    # quarter: tests/rate_quarter.py lets only the PPF "due by" note name it).
    return (f'<span class="ratenote"><span data-from="{day_after(R["end"])}" hidden>These were the rates for {E(R["label"])}. '
            f'The next quarter’s rates are not on this site yet, so the figures here still use these. </span>'
            f'Rates are reset every quarter; check the current rate on {links}.</span>')


# The 31 March 2027 wording on the home page, the menu and the salary simulator: built hidden, shown by site.js up to
# 31 March 2027 (MAR31_UNTIL) or from 1 April 2027 (MAR31_FROM), India time. Listed in STALE_TEXT.
MAR31_UNTIL = ' data-until="2027-03-31" hidden'
MAR31_FROM = ' data-from="2027-04-01" hidden'


def _btext(b):
    out = []
    def walk(x):
        if isinstance(x, str):
            out.append(x)
        elif isinstance(x, (list, tuple)):
            for y in x:
                walk(y)
        elif isinstance(x, dict):
            for y in x.values():
                walk(y)
    walk({k: b.get(k) for k in ("name", "line", "lede", "steps", "need", "watch", "changed", "basis")})
    return " ".join(out)


def year_end_kind(b):
    """"mar31" for an open guide that says 31 March (the tax year's last day), "mar15" for one due on 15 March,
    else None. Guides with their own "ends" note (a window that closes for good) are left to it."""
    if b.get("ended") or b.get("ends"):
        return None
    if b["dl"] == "mar31" or "31 March" in _btext(b):
        return "mar31"
    if b["dl"] == "mar15":
        return "mar15"
    return None


def year_end_note(b):
    """One line under a guide's lede, shown by site.js once its date for tax year 2026-27 has passed."""
    k = year_end_kind(b)
    if k == "mar31":
        return ('<p class="hint endnote yearend" data-from="2027-04-01" hidden><b>Tax year 2026-27 ended on 31 March 2027. '
                'The same steps apply for 2027-28, by 31 March 2028.</b></p>')
    if k == "mar15":
        return ('<p class="hint endnote yearend" data-from="2027-03-16" hidden><b>The 15 March 2027 date has passed. '
                'The same steps apply for 2027-28, by 15 March 2028.</b></p>')
    return ""


def ended_note(b, tag="p"):
    """For text that holds a date something ends on (field "ends"): a note shown only from the day after, by site.js.
    "ended_text" overrides the default wording; "ended_link" is (link text, path under the site)."""
    if not b.get("ends"):
        return ""
    t = b.get("ended_text") or f"This was due to end on {date_words(b['ends'])}; check whether it was extended."
    lk = b.get("ended_link")
    t = E(t) + (f' <a href="{C.BASE}{lk[1]}">{E(lk[0])}</a>.' if lk else "")
    if tag == "span":
        return f' <span class="endnote" data-from="{day_after(b["ends"])}" hidden><b>{t}</b></span>'
    return f'<p class="hint endnote" data-from="{day_after(b["ends"])}" hidden><b>{t}</b></p>'


# Dated wording the build can't check: (what, where, the last day it is right). stale_lint() warns 14 days ahead and
# after; break fields "ends" and state rows' "ends" are added to it. Update or remove an entry once its text is updated.
STALE_TEXT = [
    ("itr-filing-guide", "tools/itr_guide.py FORMS_CHECKED: 'return forms for tax year 2026-27 are not out yet': look at the portal again", "2027-03-31"),  # round-92 E22
    ("small-savings-rates", f"config.RATE_QTR, {C.RATE_QTR['label']}", C.RATE_QTR["end"]),
    ("rooftop-solar-payback-calculator", "tools/rooftop_solar.py STATUS: scheme due to end; check the portal for new slots", "2027-03-31"),  # round-86
    ("rbi-floating-rate-bonds-calculator", "tools/schemes_more.py RFRB coupon for 1 January to 30 June 2027; April to June NSC rate", "2027-03-31"),
    ("ppf-calculator", "tools/schemes_retire.py PPF next: rate for April to June 2027 due by 31 March 2027", "2027-03-31"),
    ("ask", "tools/assistant.py revised-return: a revised return for 2025-26 can be filed until this day", "2027-03-31"),  # round-92
    ("home", "build.py: home lede and button, menu item, salary simulator list (MAR31_UNTIL / MAR31_FROM)", "2027-03-31"),
    ("season", "build.py season_strip(): 2026-27 filing-season strip; add 2027-28 slabs, then set NEXT_YEAR_RATES", SEASON_UNTIL),
    # ---- BEGIN budget-day
    ("budget-day", "static/tax.js BUDGET block: fill it from the Finance Bill (MAINTAINING.md, 'Budget day')", "2027-01-31"),
    # ---- END budget-day
    ("guides", "build.py year_end_note(): 31 March 2027 guides switch to the 2027-28 note", "2027-03-31"),
    ("guides", "build.py year_end_note(): 15 March 2027 guides switch to the 2027-28 note", "2027-03-15"),
    ("home_prompt", "build.py home_prompt(): breaks for tax year 2026-27, many end on 31 March 2027", "2027-03-31"),
    ("adv-core.js", "static/t/adv-core.js: months left and the revised-return line for tax year 2026-27", "2027-03-31"),
    ("biz-common.js", "static/t/biz-common.js: instalment dates roll with the year; the tax worked out is 2026-27's", "2027-03-31"),
    # Filing season for tax year 2026-27: JS wording that switches by itself the day after its date (India time). Check it
    # reads right after the switch, then move these on to tax year 2027-28.
    ("fguide-lib.js", "static/t/fguide-lib.js: 2026-27 forms note switches to 'check the e-filing portal for the forms for 2026-27': confirm the forms are out", "2027-03-31"),
    ("biz-freelancer.js", "static/t/biz-freelancer.js: 'Advance tax, all by 15 March 2027' switches to 'was due by 15 March 2027'", "2027-03-15"),
    ("biz-presumptive.js", "static/t/biz-presumptive.js: 'All by 15 March 2027 on presumptive tax' switches to 'Was due by 15 March 2027'", "2027-03-15"),
    ("fguide-lib.js", "static/t/fguide-lib.js: step 'File by 31 July 2027' switches to the late-return step (until 31 December 2027)", "2027-07-31"),
    ("sim.js", "static/sim.js: 'choose it when you file by 31 July 2027' switches to the past form", "2027-07-31"),
    ("adv-core.js", "static/t/adv-core.js nextDate(): 'Your 2026-27 return is due' switches to 'was due on 31 July 2027'", "2027-07-31"),
    ("pay-first.js", "static/t/pay-first.js: 'The deadline is 31 July 2027' and 'File your return by 31 July 2027' switch to the late-return form", "2027-07-31"),
    ("first-job-tax-calculator", "static/t/pay-first.js months(): the month list ends at March 2028; move the page on to the next tax year", "2028-03-31"),  # round-103
    ("qw-march.js", "static/t/qw-march.js: '(usually due 31 July 2027)' switches to the late-return form", "2027-07-31"),
    ("itax-advance.js", "static/t/itax-advance.js: 'by 31 July 2027, and no interest runs' and 'by the time you file on 31 July/August 2027' switch", "2027-07-31"),
    ("struct-two.js", "static/t/struct-two.js: pay-date table row '31 July 2027, the due date' and 234A row (labels of fact; no switch)", "2027-07-31"),
    ("family-returns", "tools/family_returns.py: due-date rows for tax year 2026-27 (31 July to 31 December 2027); lint only", "2027-07-31"),
    ("guides", "tools/guides.py: guide steps 'File by 31 July 2027' / 'by 31 August 2027'; lint only", "2027-07-31"),
    ("fguide-lib.js", "static/t/fguide-lib.js: business step 'File by 31 August 2027' switches to the audit / late-return step", "2027-08-31"),
    ("biz-common.js", "static/t/biz-common.js B.fileBy(): 'by 31 August 2027' (freelancer, presumptive) switches to the late-return form", "2027-08-31"),
    ("biz-audit.js", "static/t/biz-audit.js: 'Return due 31 August 2027' rows and note switch to 'was due'", "2027-08-31"),
    ("trade-lib.js", "static/t/trade-lib.js: 'file your return by 31 August 2027 to keep it' and the ITR-3 row switch", "2027-08-31"),
    ("guides", "tools/guides.py: guide steps 'by 31 August 2027'; lint only", "2027-08-31"),
    ("biz-audit.js", "static/t/biz-audit.js and trade-lib.js: 'Form 26 by 30 September 2027' switches to 'was due'", "2027-09-30"),
    ("biz-audit.js", "static/t/biz-audit.js, biz-common.js, trade-lib.js: '31 October 2027' (audit cases) switches to 'was due'", "2027-10-31"),
    ("fguide-lib.js", "static/t/fguide-lib.js, biz-common.js, pay-first.js, trade-lib.js, adv-core.js: late-return wording 'until 31 December 2027'", "2027-12-31"),
    ("calendar", "tools/tax_calendar.py: the 2027 rows run to the late return on 31 December 2027; add 2028 rows; lint only", "2027-12-31"),
    # The year-end checklist: its items drop off by themselves after 15 and 31 March 2027 (India time); from 1 April 2027 it
    # shows its 2027-28 list (round-100 G22). Moving config.DEADLINES mar15 / mar31 on rolls it again: check it then.
    ("before-31-march-checklist", "tools/year_end_checklist.py: rolls to the 2027-28 list by itself; tax year 2026-27 checklist, dates from config.DEADLINES mar15 / mar31 and tools/tax_calendar.py", "2027-03-31"),
]


def stale_lint(today=None):
    """Warnings only: print dated text that is past its last day, or within 14 days of it (India time)."""
    if today is None:
        today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=330)).date()
    rows = list(STALE_TEXT) + [(b["slug"], "break field ends", b["ends"]) for b in BR if b.get("ends")]
    rows += [(f"states/{state_slug(C.STATES[c])}", r["name"], r["ends"]) for c, st in S.items() for r in st.get("rows", []) if r.get("ends")]
    for slug, what, iso in rows:
        n = (datetime.date.fromisoformat(iso) - today).days
        if n < 0:
            print(f"STALE: {slug} {iso} ({what})")
        elif n <= 14:
            print(f"Stale soon: {slug} {iso} ({what})")


def brk(slug, text=None):
    """A link to a break's page, by slug."""
    b = BYSLUG[slug]
    return f'<a href="{b["url"]}">{E(text or b["name"])}</a>'


def tool_link(slug, text):
    return f'<a href="{C.BASE}{slug}/">{E(text)}</a>'


class UI:
    """What a module in _src/tools/ gets: the site's form and content helpers, and its config."""
    E = staticmethod(E)
    inr = staticmethod(inr)
    lakh = staticmethod(lakh)
    fld = staticmethod(fld)
    seg = staticmethod(seg)
    sel = staticmethod(sel)
    chk = staticmethod(chk)
    area = staticmethod(area)
    date = staticmethod(datef)
    fs = staticmethod(fset)
    opt = staticmethod(optional)
    steps = staticmethod(steps_html)
    bullets = staticmethod(bullets_html)
    table = staticmethod(table_html)
    faq = staticmethod(faq_html)
    until = staticmethod(until_text)
    brk = staticmethod(brk)
    tool = staticmethod(tool_link)
    rep = staticmethod(rep)
    crumb = staticmethod(crumb)
    date_words = staticmethod(date_words)
    nw = staticmethod(nw)
    hl = staticmethod(hl)
    jdump = staticmethod(jdump)
    C = C
    BR = BR
    DEADLINES = C.DEADLINES
    REPO_ISSUES = REPO_ISSUES
    TOOLS = []  # every calculator, filled in once they are loaded
    BASE = C.BASE
    SITE = C.SITE
    TAX_YEAR = C.TAX_YEAR
    WA = WA
    BYSLUG = BYSLUG
    GROUPS = GROUPS


def load_tools():
    tools = []
    for f in sorted((HERE / "tools").glob("*.py")):
        if f.name.startswith("_"):
            continue
        mod = importlib.import_module(f"tools.{f.stem}")
        for t in mod.tools(UI):
            t["module"] = f.name
            tools.append(t)
    seen = set(BYSLUG) | RESERVED | {g[1] for g in GROUPS.values()} | {p["slug"] for p in PINNED}
    for t in tools:
        where = f'{t.get("module")}: {t.get("slug")}'
        bad = set(t) - TOOL_FIELDS - {"module"}
        assert not bad, f"{where}: unknown fields {bad}"
        for k in ("slug", "group", "name", "blurb", "h1", "lede", "form", "script", "sources", "verified"):
            assert t.get(k), f"{where}: missing {k}"
        assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", t["slug"]), f"{where}: bad slug"
        assert t["slug"] not in seen, f"{where}: slug already used by a break, page or tool"
        seen.add(t["slug"])
        assert t["group"] in GROUPS, f"{where}: unknown group {t['group']}"
        assert all(g in GROUPS for g in t.get("also", [])), f"{where}: unknown group in also"
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", t["verified"]), f"{where}: verified must be YYYY-MM-DD"
        assert all(u.startswith("https://") for _, u in t["sources"]), f"{where}: sources need https links"
        assert (HERE / "static" / t["script"]).exists(), f"{where}: script {t['script']} not in static/"
        for x in t.get("scripts", ()):
            assert (HERE / "static" / x).exists(), f"{where}: script {x} not in static/"
        for r in t.get("related", []):
            assert r in BYSLUG, f"{where}: related break {r} doesn't exist"
        for w in t.get("who", []):
            assert w in C.WHO, f"{where}: unknown who {w}"
        html_parts = t["form"] + t.get("out", "") + "".join(h for _, h in t.get("sections", []))
        assert "='" not in html_parts, f"{where}: use double quotes in HTML attributes"
        ids = set(re.findall(r'\bid="([^"]+)"', t["form"])) | set(re.findall(r'data-seg="([^"]+)"', t["form"]))
        for k in t.get("example", {}):
            assert k in ids or re.sub(r"_\d+$", "_{i}", k) in ids, f"{where}: example field {k} isn't in the form"
        for k in ("name", "blurb", "h1", "lede", "form", "out", "empty", "small", "sections", "assume"):
            if k in t:
                t[k] = curly(t[k])
        t.setdefault("order", 50)
    return tools


TOOLS = load_tools()
TOOLBY = {t["slug"]: t for t in TOOLS}
UI.TOOLS = TOOLS
I18N.UI = UI  # the browser tables (tools/i18n/site.py runtime_tables()) read each calculator's scripts
UI.HUB_SLUGS = {p["slug"] for p in PINNED} | {t["slug"] for t in TOOLS}  # every calculator in tools.json


def hub_entries():
    """Every calculator, pinned ones first in their group."""
    return [dict(p, url=f'{C.BASE}{p["slug"]}/') for p in PINNED] + [
        dict(slug=t["slug"], group=t["group"], name=t["name"], blurb=t["blurb"], url=f'{C.BASE}{t["slug"]}/',
             also=t.get("also", []), keywords=t.get("keywords", []), order=t["order"])
        for t in sorted(TOOLS, key=lambda t: (t["order"], t["name"]))]


def group_url(g):
    return f'{C.BASE}calculators/{GROUPS[g][1]}/'


def rbar_attr(on):
    """Phone result bar (static/rbar.js): every calculator gets this on its .calc and loads rbar.js."""
    return " data-rbar" if on else ""


def rbar_scripts(on):
    return ("rbar.js",) if on else ()


def next_links(t):
    """'What next' links under a tool's result, from its optional next=[(slug, label), ...]. Hidden until there is a
    result (tools.js shows it); every slug must be a calculator in tools.json."""
    nx = t.get("next") or []   # (slug, label) or (slug, label, "en"): "en" marks a link whose page is English only
    for slug, *_ in nx:
        assert slug in UI.HUB_SLUGS and slug != t["slug"], f"{t['slug']}: next names an unknown calculator {slug}"
    if not nx:
        return ""
    return ('<p class="nx" id="tnext" hidden><b>What next:</b> '
            + " · ".join(f'<a href="{C.BASE}{x[0]}/"' + (' lang="en-IN"' if x[2:] == ("en",) else "") + f'>{E(x[1])}</a>' for x in nx) + "</p>")


# The intro and the year line show as one line each on a phone, with a button for the rest; the small print under a
# result waits behind the same words until there is an answer (site.js opens both; NOJS_CSS shows them without a script).
FAV_BTN = '<p class="tfav"><button class="lnk" id="tfav" type="button" aria-pressed="false"><span>Add to favourites</span></button></p>'
MORE_BTN = '<button class="ldm" type="button" data-more aria-expanded="false" aria-label="More detail"></button>'
SMALL_BTN = '<p class="tsmb"><button class="lnk" type="button" data-more aria-expanded="false">More detail</button></p>'
NOJS_CSS = ('<noscript><style>#tnoload,.calcp .ldm,.calcp .tsmb{display:none!important}.calcp .ldw .lede,.calcp .ldw .yrline{display:block!important}'
            '.calcp .out>p.small{display:block!important}</style></noscript>')


def calc_lay(t):
    """Form and result side by side on a wide screen, or one under the other: layout="stack" keeps a page stacked
    unless data/side_by_side.json lists it (its result was measured to fit the half-width column at 1280px)."""
    return " stack" if t.get("layout") == "stack" and t["slug"] not in SIDE_BY_SIDE else ""


SIDE_BY_SIDE = set(json.loads((HERE / "data" / "side_by_side.json").read_text(encoding="utf-8")))


def tool_out(t):
    empty = t.get("empty", "Enter your numbers to see the result.")
    small = t.get("small") or ("A guide, not advice: check with a chartered accountant before you act. "
                               "Your numbers stay in this browser.")
    if t.get("assume"):
        small = t["assume"] + " " + small
    return (
        f'<div class="plate out" id="tout" aria-live="polite" data-empty><h2>{t.get("out_title", "Tax year " + C.TAX_YEAR)}</h2>'
        f'<p class="verdict" id="tv">{empty}</p><p class="small" id="tsub"></p>'
        f'<div class="acts2"><button class="btn" id="tcopy" type="button" disabled>Copy result</button>'
        f'<button class="btn ghost" id="twa" type="button" disabled>{WA}Share on WhatsApp</button></div>'
        f'<p class="tacts"><button class="lnk" id="tlink" type="button" disabled>Copy link</button>'
        f'<button class="lnk" id="tprint" type="button" hidden disabled>Print or save as PDF</button>'
        f'<button class="lnk" id="tcsv" type="button" hidden>Download CSV for Excel</button></p>'
        f'<div class="cmp2" id="tcmp" hidden></div><dl class="tdl" id="trows" hidden></dl><div id="ttable" hidden></div>'
        f'<div id="tx" hidden></div>'
        f'<p class="hint" id="thint" hidden></p>'
        f'<details class="work" id="tworkw" hidden><summary>How we worked it out</summary><ol id="twork"></ol></details>'
        f'<div class="tnotes" id="tnotes" hidden></div>{next_links(t)}'
        f'<p class="small">{small}</p>{SMALL_BTN}</div>'
    )


# ---- BEGIN seo-titles OP-6: a calculator's description names it
def tool_desc(t):
    """The description, led by "Free <name> for FY 2026-27: " when it does not name the calculator, as long as a whole
    sentence still fits in 160 characters. A page about last year names it as FY 2025-26 (AY 2026-27)."""
    d = " ".join((t.get("desc") or t["blurb"]).split())
    py = C.prev_year()
    if py in t["slug"]:
        return re.sub(rf"(?<!FY ){re.escape(py)}", C.fy_ay(py), d, count=1)
    name = t["name"]
    if name.endswith("?") or name.lower() in d.lower():
        return d
    body = d[0].lower() + d[1:] if d[1:2].islower() and d.split(" ", 1)[0] not in _PROPER else d
    sents = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9₹])", body)
    for lead in (f"Free {lc_first(name)} for {C.FY_LABEL}: ", f"{name} for {C.FY_LABEL}: ", f"{name}: "):
        for n in range(len(sents), 0, -1):
            x = lead + " ".join(sents[:n])
            if len(x) <= seo.DESC_MAX:
                return x
    x = f"{name}: {sents[0]}"[:seo.DESC_MAX]  # one long sentence: end it at its last clause that fits
    i = x.rfind(", ") if ": " not in sents[0] else -1
    while i >= max(90, len(name) + 2 + 0.7 * len(sents[0])):  # keeps most of the sentence, or leaves it whole
        last = x[:i].rsplit(", ", 1)[-1]
        if not last.startswith(("and ", "or ")) and not x[:i].endswith((" and", " or")):  # not half of a list item
            return x[:i] + "."
        i = x.rfind(", ", 0, i)
    return d
# ---- END seo-titles OP-6


def build_tool(t):
    g = t["group"]
    form = (f'<form class="plate" id="tf" data-tool="{t["slug"]}" autocomplete="off" onsubmit="return false">{t["form"]}'
            f'<p class="small tfoot"><button class="lnk" id="treset" type="button">Start again</button>'
            f'<button class="lnk" id="tkeep" type="button" hidden>Save to my profile</button></p></form>'
            f'<noscript><p class="plate small">This calculator needs JavaScript. The explanation below works without it.</p></noscript><p class="plate small" id="tnoload" role="status">This calculator didn’t load. Reload the page; if it still doesn’t work, check your connection.</p>'
            f'{NOJS_CSS}')
    out = t.get("out") or tool_out(t)
    ids = t.get("ids", {})
    assert set(ids) <= {h for h, _ in t.get("sections", [])}, f"{t['slug']}: ids name a missing section"
    secs = "".join(f'<section{f" id={chr(34)}{ids[h]}{chr(34)}" if h in ids else ""}><h2>{h}</h2>{x}</section>'
                   for h, x in t.get("sections", []))
    rel = [BYSLUG[r] for r in t.get("related", [])]
    rel_html = f'<section class="sp trel"><h2>Tax breaks this touches</h2>{hl(rel)}</section>' if rel else ""
    near = [e for e in hub_entries() if (e["group"] == g or g in e.get("also", [])) and e["slug"] != t["slug"]][:6]
    near_html = ('<section class="sp tnear"><h2>More calculators like this</h2><div class="tcards">' + "".join(
        f'<a href="{e["url"]}"><b>{E(e["name"])}</b><span>{E(e["blurb"])}</span></a>' for e in near) + "</div></section>"
                 ) if near else ""
    vwords = date_words(t["verified"])
    src = "".join(f'<li><a href="{E(u)}" rel="noopener">{E(n)}</a></li>' for n, u in t["sources"])
    issue = f"{REPO_ISSUES}?title={quote('Mistake in ' + t['name'])}"
    srcs = (f'<section class="sp tsrc"><h2>Sources and checks</h2><p>Rates, limits and rules on this page were last checked '
            f'on <b>{vwords}</b> against:</p><ul class="bullets">{src}</ul>'
            f'<p class="small">Not reviewed by a chartered accountant. Spotted a mistake? '
            f'<a href="{issue}" rel="noopener">Tell us</a>.</p></section>')
    data = f'<script type="application/json" id="tb-data">{jdump(t["data"])}</script>' if t.get("data") is not None else ""
    css = f'<style>{t["css"]}</style>' if t.get("css") else ""
    lay = calc_lay(t)
    ex = t.get("example") if t.get("sample") else None
    sample = (f'<p class="small tsample"><a href="{C.BASE}{t["slug"]}/?{E(urlencode(ex))}&amp;sample=1" id="tsample">Try sample numbers</a> '
              f'to see how it works.</p>' if ex else "")
    # The planners link back to the full list of breaks on the home page.
    back = (f'<p class="small tback"><a href="{C.BASE}#list">Browse all {len(OPEN)} breaks</a></p>'
            if t["slug"] in ("tax-saving-plan", "march-tax-saver") else "")
    rnote = f'<p class="small ratenote">{rate_note()}</p>' if t.get("rates") else ""  # small-savings rates on the page
    body = (
        f'<main class="w tool">{css}<article class="bp calcp">'
        f'{crumb((C.BASE + "calculators/", "Calculators"), (group_url(g), GROUPS[g][0]), (None, t["name"]))}'
        f'{back}{FAV_BTN}<h1>{nw(prev_year_name(t["h1"]))}</h1>{HIU.switch_en(t["slug"])}<div class="ldw"><p class="lede">{t["lede"]}</p>{year_line(C.prev_year() in t["slug"])}{MORE_BTN}</div>{rnote}{advance_next(False) if t["slug"] == "advance-tax-calculator" else ""}{t.get("pre", "")}'
        f'{sample}'
        f'<div class="calc{lay}"{rbar_attr(True)}>{form}{out}</div>'
        f'<div class="prose tprose">{secs}</div>{rel_html}{near_html}{srcs}</article></main>{data}'
    )
    title = t.get("title") or (f'{t["name"]} ({C.TAX_YEAR}) | {C.SITE_NAME}' if t["name"].endswith("?")  # not "taxable?, 2026-27"
                               else f'{t["name"]}, {C.TAX_YEAR} | {C.SITE_NAME}')
    scripts = rbar_scripts(True) + ("tax.js", "tools.js") + tuple(t.get("scripts", ())) + (t["script"],)
    page(f'{t["slug"]}/', title, tool_desc(t), body, scripts=scripts, kind="tool", modified=t["verified"])


def extra_keys(e):
    """Search words for a card that its name and blurb do not already contain (hub.js searches the card text too)."""
    seen = (e["name"] + " " + e["blurb"]).lower()
    ks = []
    for k in e.get("keywords", []):
        k = k.lower()
        if k not in seen:
            ks.append(k)
            seen += " " + k
    return " ".join(ks)


def cards(entries, fresh=None):
    """fresh: {slug: last day of its "New" chip} (the calculators hub), as data-new on the card. hub.js draws the chip up
    to and including that day, by India time like [data-until] (a short attribute, not a hidden chip on every card,
    keeps the hub inside its page budget)."""
    fresh = fresh or {}

    def one(e):
        k = extra_keys(e)
        return (f'<a href="{e["url"]}" data-s="{e["slug"]}"' + (f' data-k="{E(k)}"' if k else "")
                + (f' data-new="{fresh[e["slug"]]}"' if e["slug"] in fresh else "") + '>'
                f'<b>{E(e["name"])}</b><span>{E(e["blurb"])}</span></a>')
    return '<div class="tcards">' + "".join(one(e) for e in entries) + "</div>"


# ---- Round 62: calculators hub "New" chips and "Recently added" row (add-only block) ----
NEW_DAYS = 30  # a calculator is "New" on the hub for this many days after it first appeared
HUB_CSS = ("<style>.tcards i.tn{display:inline-block;vertical-align:2px;margin:0 0 0 6px;padding:0 6px;border:1px solid var(--accText);"
           "border-radius:999px;font-size:11.5px;font-weight:600;line-height:17px;letter-spacing:.02em;color:var(--accText)}"
           ".tkh{margin:6px 0 0;font-size:13px;color:var(--muted)}.tkh kbd{font:600 12.5px var(--f);padding:0 5px;"
           "border:1px solid var(--rule);border-radius:4px;background:var(--face)}"
           ".tcount{margin:10px 0 0;font-size:14.5px;color:var(--muted);min-height:1.4em}"
           "@media (hover:none),(pointer:coarse){.tkh{display:none}}</style>")


def build_day():
    """The day the build runs, by India time; TB_TODAY=YYYY-MM-DD pins it (tests/all.py --date sets it)."""
    d = os.environ.get("TB_TODAY", "")
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
        return datetime.date.fromisoformat(d)
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)).date()


def hub_added(entries):
    """{slug: day the calculator first appeared}, as on /whats-new/ (tools/whats_new.py): whats_new.json from git, else
    the calculator's `verified` day, else config.UPDATED. Days before whats_new.SINCE (the site's first days) are left out."""
    from tools import whats_new as WN
    snap = WN._snapshot()
    out = {}
    for e in entries:
        d = snap.get(e["slug"]) or TOOLBY.get(e["slug"], {}).get("verified") or C.UPDATED
        if d >= WN.SINCE:
            out.setdefault(e["slug"], d)
    return out


def hub_fresh(added, today=None):
    """{slug: last day of its "New" chip} for calculators that are still new on the build day."""
    today = today or build_day()
    out = {}
    for s, d in added.items():
        until = datetime.date.fromisoformat(d) + datetime.timedelta(days=NEW_DAYS - 1)
        if until >= today:
            out[s] = until.isoformat()
    return out


def hub_recent(entries, added, n=6):
    """The "Recently added" row: the n calculators that appeared last, newest first."""
    seen, rows = set(), []
    for e in entries:
        if e["slug"] in added and e["slug"] not in seen:
            seen.add(e["slug"])
            rows.append(e)
    rows.sort(key=lambda e: (-datetime.date.fromisoformat(added[e["slug"]]).toordinal(), e["name"].lower()))
    if not rows:
        return ""
    def one(e):
        d = datetime.date.fromisoformat(added[e["slug"]])
        return (f'<a href="{e["url"]}"><b>{E(e["name"])}</b><span>{E(e["blurb"])}</span>'
                f'<i>Added <time datetime="{d.isoformat()}">{d.day} {d.strftime("%B %Y")}</time></i></a>')
    return (f'<section id="tnew"><details class="hfold"><summary><h2>Recently added</h2></summary>'
            f'<div class="tcards">{"".join(one(e) for e in rows[:n])}</div>'
            f'<p class="small"><a href="{C.BASE}whats-new/">What’s new</a></p></details></section>')
# ---- end Round 62 block ----


# ---- BEGIN ledger P3 (calculators list: start tiles, one-line deadline, category cards) ----
# "Start with these" on the calculators list: picked by hand (we keep no usage counts, so never call them "most used").
HUB_START = [("income-tax-calculator", "Income tax"), ("old-vs-new", "Old vs new regime"),
             ("in-hand-salary-calculator", "In-hand salary"), ("hra-calculator", "HRA"),
             ("home-loan-tax-calculator", "Home loan tax"), ("share-capital-gains-calculator", "Gains on shares"),
             ("which-itr-form", "Which ITR form"), ("advance-tax-calculator", "Advance tax")]
# One icon per GROUPS key: the inside of a 24 x 24 outline drawing.
HUB_ICONS = {
    "tax": '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 14l2 2 4-4"/>',
    "salary": '<path d="M3 6h18v12H3z"/><circle cx="12" cy="12" r="2.5"/><path d="M6.5 9.5v.1M17.5 14.5v.1"/>',
    "invest": '<path d="M4 4v16h16M8 15l4-4 3 2 5-6M16 7h4v4"/>',
    "schemes": '<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6zM9 11.5l2 2 4-4"/>',
    "filing": '<path d="M4 5h16v14H4zM4 6.5l8 6.5 8-6.5"/>',
    "business": '<path d="M3 8h18v11H3zM9 8V5h6v3M3 13h18"/>',
    "nri": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c-5 5-5 13 0 18M12 3c5 5 5 13 0 18"/>',
    "family": '<circle cx="9" cy="8" r="3"/><path d="M3 20v-2c0-3 2-5 6-5s6 2 6 5v2M16 5.5a3 3 0 0 1 0 5.5M17.5 14c2.5.6 3.5 2.2 3.5 4v2"/>',
    "money": '<path d="M3 11l9-7 9 7M5.5 9.5V20h13V9.5M10 20v-6h4v6"/>',
    "vehicle": '<path d="M3 17v-5l2-1 2-4h9l3 4 2 1v5zM5 11h14"/><circle cx="7.5" cy="17" r="2"/><circle cx="16.5" cy="17" r="2"/>',
}


def hub_icon(g):
    return ('<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{HUB_ICONS[g]}</svg>')


# ---- BEGIN round 116 J7: the same eight tiles for a busy month. Built hidden; static/hub.js shows the set whose months
# (data-mo) hold today's month in India and hides HUB_START, which every other month and a visitor without a script gets.
HUB_SEASONS = [
    ("1", "January: proofs for your employer", [
        ("payroll-investment-declaration", "Proofs to give"), ("hra-proof-reconciler", "Rent proofs"),
        ("rent-receipt-generator", "Rent receipts"), ("health-deduction-proof-checker", "Health insurance proofs"),
        ("home-loan-certificate-reader", "Home loan certificate"), ("proof-gap-rescue", "Invested less than declared?"),
        ("tds-rest-of-year-calculator", "TDS left to March"), ("income-tax-calculator", "Income tax")]),
    ("3", "March: what to pay by the 31st", [
        ("year-end-31-march-planner", "My 31 March list"), ("march-tax-saver", "Room left in 80C and 80D"),
        ("paid-by-31-march-checker", "Will my payment count?"), ("advance-tax-calculator", "Advance tax"),
        ("capital-gain-advance-tax-catchup", "Advance tax on a gain"), ("ppf-ssy-keep-alive-checker", "Keep PPF and SSY alive"),
        ("tax-free-gain-room", "Tax-free gains"), ("income-tax-calculator", "Income tax")]),
    ("4", "April: tell your employer your plan", [
        ("payroll-investment-declaration", "What to declare"), ("old-vs-new", "Old vs new regime"),
        ("regime-breakeven-finder", "When the old regime wins"), ("hra-calculator", "HRA"),
        ("home-loan-tax-calculator", "Home loan tax"), ("salary-structure-optimiser", "A better pay structure"),
        ("in-hand-salary-calculator", "In-hand salary"), ("income-tax-calculator", "Income tax")]),
    ("6 7", "June and July: file your return", [
        ("must-i-file-itr-checker", "Must I file?"), ("which-itr-form", "Which ITR form"),
        ("pre-filing-checklist", "Papers to gather"), ("form-16-reader", "Read your Form 16"),
        ("ais-matcher", "Match your AIS"), ("itr-filing-guide", "Filing, step by step"),
        ("refund-estimator", "Refund"), ("income-tax-calculator", "Income tax")]),
]


def hub_start():
    def tiles(rows):
        assert all(s in UI.HUB_SLUGS for s, _ in rows), "Start with these: names an unknown calculator"
        return '<div class="hstart">' + "".join(f'<a href="{C.BASE}{s}/">{E(n)}</a>' for s, n in rows) + "</div>"
    sets = "".join(f'<div data-mo="{mo}" hidden><p class="small">{E(line)}</p>{tiles(rows)}</div>' for mo, line, rows in HUB_SEASONS)
    return f'<section id="tstart"><h2>Start with these</h2><div data-mo="">{tiles(HUB_START)}</div>{sets}</section>'
# ---- END round 116 J7


def hub_cat(g, es, fresh):
    """One category: a <details> that shares its name with the others, so the browser keeps one open at a time without
    a script. The id sits inside it, so a link to #salary opens the category by itself."""
    name, slug, _line = GROUPS[g]
    cnt = f'{len(es)} {"calculator" if len(es) == 1 else "calculators"}'
    return (f'<details class="tgrp" name="calc-subject"><summary class="sec">{hub_icon(g)}'
            f'<h2>{E(name)} <span class="vh">({cnt})</span></h2>'
            f'<span aria-hidden="true" data-n="{len(es)}">{cnt}</span></summary><div class="tin" id="{slug}">{cards(es, fresh)}'
            f'<p class="tall"><a href="{group_url(g)}">{E(name)} on its own page</a></p></div></details>')
# ---- END ledger P3 ----


def build_tools():
    for t in TOOLS:
        build_tool(t)
    E_ = hub_entries()
    n = len(E_)
    added = hub_added(E_)
    fresh = hub_fresh(added)
    secs = []
    for g, (name, slug, line) in GROUPS.items():
        es = [e for e in E_ if e["group"] == g or g in e.get("also", [])]
        if es:
            secs.append(hub_cat(g, es, fresh))
    body = (
        f'<main class="w"><article class="bp hubp">{crumb((None, "Calculators"))}<h1>Tax calculators</h1>'
        f'<p class="lede">{n} calculators and checkers for tax year <span class="ny">{C.TAX_YEAR}</span>.</p>'
        f'{deadline_card(short=True)}'
        f'{HUB_CSS}<div class="fx2"><label class="vh" for="tq">Find a calculator</label>'
        f'<input id="tq" type="search" placeholder="Find a calculator: HRA, gratuity, crypto, GST…" autocomplete="off" '
        f'aria-keyshortcuts="/" aria-describedby="tcount">'
        f'<p class="tkh" id="tkh" hidden>Press <kbd>/</kbd> to jump to this search.</p>'
        f'<p class="tcount" id="tcount" role="status" aria-live="polite" aria-atomic="true"></p></div>'
        f'<section id="tfavs" hidden><div class="sec"><h2>Your favourites</h2><span>Kept in this browser</span></div>'
        f'<div class="tcards" id="tfavl"></div></section>'
        f'<section id="trec" hidden><div class="sec"><h2>Pick up where you left off</h2><span>Saved in this browser</span></div>'
        f'<div class="tcards" id="trecl"></div></section>'
        f'{hub_start()}'
        f'<p class="none" id="tnone" hidden>No calculator matches that. Try fewer words.</p>'
        f'<div class="hcats"><h2 id="tpick">Pick a subject</h2>{"".join(secs)}</div>{hub_recent(E_, added)}'
        f'<p class="small hnote">From your take-home pay to capital gains, GST and NRI rules. Each shows how it worked out '
        f'the answer. Your numbers stay in this browser. '
        f'Want a quick answer for one salary? See <a href="{C.BASE}income-tax-on-salary/">income tax by salary, from ₹5 lakh to ₹1 crore</a>.</p>'
        f'{seo_more(WIDGET_LINE)}</article></main>'
    )
    page("calculators/", f"Tax calculators for India, {C.TAX_YEAR} | {C.SITE_NAME}",
         f"{n} free income-tax, GST and money calculators for tax year {C.TAX_YEAR}: salary, HRA, capital gains, "
         f"crypto, gratuity, NRI status, savings schemes and more.", body, scripts=("hub.js",))
    for g, (name, slug, line) in GROUPS.items():
        es = [e for e in E_ if e["group"] == g or g in e.get("also", [])]
        if not es:
            continue
        find = ('<div class="fx2"><label class="vh" for="tq">Find a calculator</label>'
                f'<input id="tq" type="search" placeholder="Search these {len(es)}" autocomplete="off" aria-keyshortcuts="/" aria-describedby="tcount">'
                '<p class="tcount" id="tcount" role="status" aria-live="polite" aria-atomic="true"></p></div>'
                f'<p class="none" id="tnone" hidden>No calculator matches that. <a href="{C.BASE}calculators/">Search all {n}</a>.</p>'
                if len(es) >= 20 else "")   # ledger P3: a search box on the longer category pages
        body = (f'<main class="w"><article class="bp hubp">{crumb((C.BASE + "calculators/", "Calculators"), (None, name))}'
                f'<h1>{nw(name)}</h1><p class="lede">{E(line)}</p>{deadline_card(short=True) if g == "filing" else ""}{find}<section class="tgrp">{cards(es)}</section>{GROUP_HUBS.get(g, "")}'
                f'<p class="small" style="margin-top:28px"><a href="{C.BASE}calculators/">All {n} calculators</a></p></article></main>')
        page(f"calculators/{slug}/", f"{name} calculators, {C.TAX_YEAR} | {C.SITE_NAME}", line, body, scripts=("hub.js",) if find else ())
    write("tools.json", json.dumps({"tax_year": C.TAX_YEAR, "count": n, "tools": [
        dict(slug=e["slug"], name=e["name"], group=e["group"], blurb=e["blurb"], url=C.SITE + "/" + e["slug"] + "/",
             keywords=e.get("keywords", []), example=TOOLBY[e["slug"]].get("example", {}) if e["slug"] in TOOLBY else {},
             empty=TOOLBY[e["slug"]].get("empty", "Enter your numbers to see the result.") if e["slug"] in TOOLBY else None)
        for e in E_]}, ensure_ascii=False, indent=1) + "\n")


PAGE_FIELDS = {"rel", "title", "desc", "body", "scripts", "css", "data", "lang", "ld", "nav", "head", "modified", "kind"}
EXTRA_EXT = (".ics", ".json", ".txt", ".md", ".csv", ".xml")


def load_extra():
    """Pages and files from modules in _src/tools/ that define pages(UI) or files(UI), checked but not yet written."""
    taken = set(BYSLUG) | set(TOOLBY) | RESERVED | {p["slug"] for p in PINNED}
    seen, out, files = set(), [], []
    for f in sorted((HERE / "tools").glob("*.py")):
        if f.name.startswith("_"):
            continue
        mod = importlib.import_module(f"tools.{f.stem}")
        for pg in (mod.pages(UI) if hasattr(mod, "pages") else []):
            where = f'{f.name}: {pg.get("rel")}'
            bad = set(pg) - PAGE_FIELDS
            assert not bad, f"{where}: unknown fields {bad}"
            for k in ("rel", "title", "desc", "body"):
                assert pg.get(k), f"{where}: missing {k}"
            assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*(/[a-z0-9]+(-[a-z0-9]+)*)*/", pg["rel"]), f"{where}: rel must look like my/ or hi/salary/"
            assert pg["rel"].split("/")[0] not in taken, f"{where}: {pg['rel']} clashes with a break, tool or page"
            assert pg["rel"] not in seen, f"{where}: two pages at {pg['rel']}"
            assert "='" not in pg["body"], f"{where}: use double quotes in HTML attributes"
            for x in pg.get("scripts", ()):
                assert (HERE / "static" / x).exists() or re.fullmatch(r"i18n/[a-z]{2,3}(/[a-z0-9-]+)?\.js", x), f"{where}: script {x} not in static/"  # i18n/<code>.js, i18n/<code>/<key>.js: a language's tables, written by copy_assets()
            seen.add(pg["rel"])
            out.append(pg)
        for rel, text in (mod.files(UI) if hasattr(mod, "files") else []):
            assert rel.endswith(EXTRA_EXT) and re.fullmatch(r"[a-z0-9][a-z0-9/._-]*", rel) and ".." not in rel, f"{f.name}: bad file {rel}"
            assert rel not in OWN_FILES and rel.split("/")[0] not in taken, f"{f.name}: {rel} clashes with a file or page"
            assert rel not in {r for r, _ in files}, f"{f.name}: two files at {rel}"
            files.append((rel, text))
    return out, files


OWN_FILES = {"sitemap.xml", *(f"sitemap-{x['code']}.xml" for x in i18n.LANGS), "llms.txt", "llms-full.txt", "breaks.json", "breaks.md", "states.json", "tools.json"}
UI.calc_body, UI.tool_out, UI.group_url, UI.GROUPS = (staticmethod(calc_body), staticmethod(tool_out),
                                                       staticmethod(group_url), GROUPS)
UI.rbar_attr, UI.rbar_scripts, UI.calc_lay = staticmethod(rbar_attr), staticmethod(rbar_scripts), staticmethod(calc_lay)
UI.MORE_BTN, UI.FAV_BTN, UI.NOJS_CSS = MORE_BTN, FAV_BTN, NOJS_CSS
UI.icon_card, UI.FIND_ICON = staticmethod(icon_card), FIND_ICON  # ledger P2
UI.rbar_attr, UI.rbar_scripts = staticmethod(rbar_attr), staticmethod(rbar_scripts)
EXTRA_PAGES, EXTRA_FILES = load_extra()
EXTRA_RELS = {pg["rel"] for pg in EXTRA_PAGES}


def build_extra():
    for rel, text in EXTRA_FILES:
        assert not (OUT / rel).exists(), f"{rel} is already written"
        write(rel, text)
    for pg in EXTRA_PAGES:
        css = f'<style>{pg["css"]}</style>' if pg.get("css") else ""
        data = f'<script type="application/json" id="tb-data">{jdump(pg["data"])}</script>' if pg.get("data") is not None else ""
        body = f'<main class="w">{css}{curly(pg["body"])}</main>{data}'
        page(pg["rel"], pg["title"], pg["desc"], body, scripts=tuple(pg.get("scripts", ())), ld=pg.get("ld"),
             lang=pg.get("lang", "en-IN"), head=pg.get("head", ""), modified=pg.get("modified"), kind=pg.get("kind"))
    # The offline page in each built language (sw.js shows it for an unopened address under /<code>/): tools/offline.py's
    # own (Hindi), else the English one through the language's table (what it has no entry for stays English, marked).
    en_off = next((pg for pg in EXTRA_PAGES if pg["rel"] == "offline/"), None)
    for code in I18N.codes():
        if en_off is None or any(pg["rel"] == f"offline/{code}/" for pg in EXTRA_PAGES):
            continue
        T = I18N.table(code)
        body = T.tr_html(I18N.links(code, f'<main class="w">{curly(en_off["body"])}</main>'))
        page(f"offline/{code}/", T.tr(en_off["title"]), T.tr(en_off["desc"]), body, scripts=tuple(en_off.get("scripts", ())),
             lang=i18n.get(code)["tag"], head=en_off.get("head", ""), kind=en_off.get("kind"))


# ---- BEGIN seo-links T5: a hub's lastmod is the latest modified date among the pages its <main> links to (a hub that
# lists hubs takes theirs once worked out), never the date it was built.
def hub_rels():
    return ([""] + ["all/", "calculators/", "guides/", "topics/", "states/"]
            + [rel for u in PAGE_INFO for rel in [u[len(C.SITE) + 1:]]
               if re.fullmatch(r"(calculators|topics|for|states|deadlines)/[a-z0-9-]+/", rel)])


def hub_lastmod():
    mods = dict(SITEMAP)
    hubs = [r for r in hub_rels() if C.SITE + "/" + r in mods]
    links = {}
    for r in hubs:
        h = (OUT / r / "index.html").read_text(encoding="utf-8")
        m = re.search(r"<main\b.*</main>", h, re.S)
        hs = set(re.findall(r'href="' + re.escape(C.BASE) + r'([^"#?]*)', m.group(0) if m else ""))
        links[r] = {C.SITE + "/" + x for x in hs if x != r} & set(mods)
    hub_urls = {C.SITE + "/" + r for r in hubs}
    new = {}
    for _ in range(len(hubs) + 1):  # hubs of hubs: repeat until nothing moves
        changed = False
        for r in hubs:
            # a hub counts only below this one (states/ takes its states'; a crumb up to a parent or home never counts)
            ds = [new.get(u) or mods[u] for u in links[r]
                  if u not in hub_urls or (r and u in new and u[len(C.SITE) + 1:].startswith(r))]
            if ds and max(ds) != new.get(C.SITE + "/" + r):
                new[C.SITE + "/" + r], changed = max(ds), True
        if not changed:
            break
    for i, (u, m) in enumerate(SITEMAP):
        if u in new and new[u] != m:
            SITEMAP[i] = (u, new[u])
            f = OUT / u[len(C.SITE) + 1:] / "index.html"
            t = f.read_text(encoding="utf-8")
            n = t.replace(f'"dateModified":"{m}"', f'"dateModified":"{new[u]}"', 1)
            if n != t:
                f.write_text(n, encoding="utf-8")
# ---- END


def sitemap_files():
    return [f"sitemap-{c}.xml" for c in ["en"] + I18N.codes()]


def build_sitemap():
    """sitemap.xml is a sitemap index (the URL robots.txt names) with one sitemap per language: sitemap-en.xml, then
    sitemap-<code>.xml for each built language in LANGS order. A page goes in the sitemap of its language (a language
    guide of tools/languages.py in its language's, once that language is built; English otherwise)."""
    idx = []
    for c, f in zip(["en"] + I18N.codes(), sitemap_files()):
        rows = [(u, m) for u, m in SITEMAP if SITEMAP_LANG[u] == c]
        urls = "".join(f"<url><loc>{E(u)}</loc><lastmod>{m}</lastmod></url>" for u, m in rows)
        write(f, f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                 f"{urls}</urlset>\n")
        idx.append(f"<sitemap><loc>{C.SITE}/{f}</loc>" + (f"<lastmod>{max(m for _, m in rows)}</lastmod>" if rows else "") + "</sitemap>")
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                         f'{"".join(idx)}</sitemapindex>\n')


def fix_lang_links():
    """A language page links to that language's version of a page only when it was published; otherwise to English."""
    for code in I18N.codes():
        rx = re.compile(r'href="' + re.escape(C.BASE + code + "/") + r'([^"#?]*)')

        def keep_or_en(m):
            t = OUT / code / m.group(1)
            return m.group(0) if (t / "index.html").exists() or t.is_file() else f'href="{C.BASE}{m.group(1)}'
        for c, rel, _, _ in LANG_PAGES:
            if c != code:
                continue
            f = OUT / rel / "index.html"
            t = f.read_text(encoding="utf-8")
            n = rx.sub(keep_or_en, t)
            if n != t:
                f.write_text(n, encoding="utf-8")
        # ---- BEGIN seo-multilingual L2: the language's own page at /<code>/ (tools/languages.py) links its versions too
        f = OUT / I18N.guide_rel(code) / "index.html"
        if f.exists() and not any(c == code and rel == I18N.guide_rel(code) for c, rel, _, _ in LANG_PAGES):
            t = f.read_text(encoding="utf-8")
            n = rx.sub(keep_or_en, t)
            if n != t:
                f.write_text(n, encoding="utf-8")
        # ---- END seo-multilingual L2


def i18n_report():
    """Each built language: every page in its scope must have been tried; prints the coverage report."""
    for c in I18N.codes():
        tried = {r[0] for r in I18N.REPORT.get(c, [])}
        missing = [r for r in I18N.scope(c) if r not in tried]
        assert not missing, f"i18n {c}: no English page at {missing} (tools/i18n/{c}: SLUGS or RELS)"
    for line in I18N.report_lines():
        print(line)


def build_pwa():
    """The install manifest and the service worker (scope /taxbachat/ only). The cache name changes whenever any asset or the
    build date changes, so a new build replaces the old saved files."""
    B = C.BASE
    manifest = {
        "id": B, "name": C.SITE_NAME, "short_name": C.SITE_NAME,
        "description": "Income-tax breaks and calculators for India. Runs in your browser; nothing you type leaves your device.",
        "start_url": B, "scope": B, "display": "standalone", "lang": "en-IN",
        "background_color": "#F5F0E6", "theme_color": "#F5F0E6",
        "icons": [
            {"src": f"{B}assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": f"{B}assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
            {"src": f"{B}assets/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
            {"src": f"{B}assets/favicon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any"}]}
    write("manifest.webmanifest", json.dumps(manifest, indent=1, ensure_ascii=False) + "\n")
    ver = hashlib.md5(("|".join(f"{k}={v}" for k, v in sorted(ASSETS.items())) + C.UPDATED).encode()).hexdigest()[:10]
    # Shell: pages and the files they need. The big engines (vendor/tesseract, vendor/pdfjs) are saved only when used.
    shell = [B, f"{B}calculators/", f"{B}offline/", *(f"{B}offline/{c}/" for c in I18N.codes()), f"{B}tools.json", f"{B}privacy/", f"{B}assets/favicon.svg", f"{B}assets/icon-192.png"]
    # t/dg-whatif.js is loaded by calc.js/sim.js from a script, so a page's first-visit save (which reads its HTML) misses it.
    shell += [v for k, v in sorted(ASSETS.items()) if k in ("site.css", "site.js", "tax.js", "tools.js", "hub.js", "home.js", "langhome.js", "i18n.js", "t/dg-whatif.js")]
    # ---- BEGIN seo-perf PX7: a language's common table is not in the shell (22 of them were about 2 MB gzipped on
    # every install): sw.js saves the table of the language a visitor opens (__LANG_TABLES__), with that page.
    lang_tables = {c: ASSETS[f"i18n/{c}.js"] for c in I18N.codes() if f"i18n/{c}.js" in ASSETS}
    # ---- END
    # Every font site.css names (the latin-ext faces; the condensed face the headings), not only the preloaded three.
    shell += [f"{B}assets/fonts/{v}" for k, v in sorted(FONTS.items()) if k.endswith(".woff2")]
    shell += [ASSETS["site-extra.js"]]  # seo-perf PX9: loaded by site.js from a script, so a page's own save misses it
    assert all("vendor/" not in u for u in shell)
    sw = (HERE / "sw.template.js").read_text(encoding="utf-8")
    for k, v in (("__CACHE__", f"tb-{ver}"), ("__BASE__", B), ("__SHELL__", json.dumps(shell, indent=1)), ("__LANGS__", json.dumps(I18N.codes())),
                 ("__LANG_TABLES__", json.dumps(lang_tables, indent=1))):  # seo-perf PX7
        sw = sw.replace(k, v)
    write("sw.js", sw)


def clean():
    assert OUT.name == "taxbachat", OUT
    for p in OUT.iterdir():
        if p.name == "_src":
            continue
        if p.is_dir():
            shutil.rmtree(p)
        else:
            p.unlink()


def main():
    clean()
    copy_assets()
    _seo_links_setup()  # seo-links
    build_home()
    calc_link_check()
    for b in BR:
        build_break(b)
    build_all()
    build_deadlines()
    build_topics()
    build_who()
    build_states()
    build_mylist()
    build_agent()
    build_calc()
    build_sim()
    build_tools()
    build_extra()
    build_sections()
    build_new()
    build_about()
    fix_lang_links()
    i18n_report()
    hub_lastmod()  # seo-links T5
    build_files()
    build_sitemap()
    build_pwa()
    save_published()  # seo-schema S4
    print(f"{len(BR)} breaks, {len(SITEMAP)} pages written to {OUT}")
    stale_lint()


if __name__ == "__main__":
    main()
