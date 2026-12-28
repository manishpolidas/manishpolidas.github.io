"""The money figures and rates in the prose of every built English page other than the breaks match the site's
central figures, and the pages that compare tax years agree with static/tax.js for 2024-25, 2025-26 and 2026-27.

    python3 taxbachat/_src/tests/page_figures.py           (run by tests/all.py; build first; needs node)
    python3 taxbachat/_src/tests/page_figures.py --list    every figure tied to a topic, page by page
    python3 taxbachat/_src/tests/page_figures.py --draft   print an allowlist for the current mismatches (merge by hand)

tests/break_figures.py checks the breaks (data/*.py). This checks the pages built from everything else: guides,
myths, quiz, tips, calendar, glossary, i-just, what's new, the income-tax-on-X-lakh-salary pages, the calculators'
static text (intro, FAQ, assumptions, labels), the state pages, hubs and the rest (<html lang="en-IN">, not a break,
not embed/ or offline/). It reads each page's <main> as text (scripts, styles, SVG and templates left out), one block
per paragraph, list item, table row or link card, and drops any break name or line a hub repeats (break_figures.py
checks those). Each ₹ figure and percentage is tied to the nearest topic word in its clause (break_figures.nearest)
and must be one of that topic's figures:
  - break_figures.topics(): TB.tax.L, rebateFor, SPECIAL, config.TOP_RATE and the scheme data, with a few topics
    widened here (the EPF wage ceiling and shares, 80CCD(1) within ₹1.5 lakh, the old regime's nil bands, a slab
    rate with cess such as 20.8%, "a ₹2 lakh home loan");
  - "slab edge": the new-regime slab edges for config.TAX_YEAR and the old regime's, lakh figures only;
  - "surcharge": the lines and rates of sRate() in static/tax.js (and 4% cess on tax and surcharge);
  - "TDS": the thresholds of the TDS rate finder (tools/tds_tcs.py).
Only figures that could be a limit are checked: a round amount (₹200, ₹12,500, ₹1.5 lakh; not ₹46,800 or
₹6,07,500), not an amount of income ("a ₹35 lakh salary", "₹8 lakh basic"), and a percentage that is not a share of
pay ("50% of basic"). In a worked example (a sum with − + =, "taxable income is", "she", a question, "for example")
a figure is tied only to a topic word right beside it ("₹75,000 standard deduction"). A clause or table row that
names an earlier tax year tax.js holds may also use that year's slabs, standard deduction and rebate.

A figure that is right where it stands but is not the topic's current figure (a worked example, an old year's
figure, another section's limit next to the topic word) goes in tests/page_figures_ok.json: {"page" (path, e.g.
"guides/families/"), "topic", "figure" (as written), "count", "reason"}. More mismatches than listed fails; fewer
fails too (lower the count or drop the entry).

Year pages (income-tax-slab-calculator, marginal-relief-12-lakh, marginal-relief-calculator, tax-by-year-comparison,
what-changed-for-me) and the year text of their scripts (static/t/tyc.js, wc-me.js), against taxjs.years(): each
"Tax year" table row's slabs ("Nil to ₹4 lakh; 5% to ₹8 lakh; ...", "Same as 2025-26"), standard deduction and rebate;
each "Income" band table's new- and old-regime rates; "the same in 2025-26 and 2026-27" claims; "slab tax on ₹X is
₹Y" and where the slab tax equals the excess over the rebate limit; the per-year notes in tyc.js. Each of 2024-25,
2025-26 and 2026-27 must have at least one claim checked.
"""
import collections
import html
import json
import os
import re
import sys
from html.parser import HTMLParser

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.dirname(SRC)
sys.path[:0] = [SRC, os.path.join(SRC, "tests")]
import config as C  # noqa: E402
import break_figures as BF  # noqa: E402

OK_FILE = os.path.join(SRC, "tests", "page_figures_ok.json")
SKIP_TOP = {"_src", "assets", "embed", "offline", "fonts"}
# budget-day: next year's figures (tools/_next_year.py), not config.TAX_YEAR's; tests/budget_day.py checks them
NEXT_BLOCK = re.compile(r'<div lang="en-IN" data-budget>.*?<p data-budget-end>.*?</p></div>', re.S)
BLOCK = {"p", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "dt", "dd", "div", "section", "summary",
         "details", "label", "legend", "option", "caption", "figcaption", "blockquote", "br", "table", "ul", "ol",
         "button", "small", "article", "aside", "header", "footer", "nav", "fieldset", "select"}
YEAR = re.compile(r"\b(?:FY|AY|tax year|financial year)?\s*(20\d\d)-(\d\d)\b")


# ---------------------------------------------------------------- the figures, from static/tax.js

def tax_years():
    """taxjs.years() (every year's new-regime slabs, standard deduction and rebate, and the old regime) plus the
    surcharge lines and rates as sRate() in static/tax.js has them."""
    import taxjs
    d = dict(taxjs.years())
    d["old"] = [d["old"][k] for k in ("0", "60", "80")]
    with open(os.path.join(SRC, "static", "tax.js"), encoding="utf-8") as fh:
        src = fh.read()
    body = re.search(r"function sRate\(.*?\n  \}", src, re.S)
    d["sur"] = [(float(a), float(r)) for a, r in re.findall(r"inc > ([\de.]+)[^)]*\) return ([\d.]+)", body.group(0))] if body else []
    if not d["sur"]:
        sys.exit("page_figures: could not read the surcharge lines from sRate() in static/tax.js")
    return d


def edges(slabs):
    return {float(s[1]) for s in slabs if s[1]}


def topics(T):
    """break_figures.topics() plus the slab edges, the surcharge and TDS."""
    from tools import tds_tcs
    Y = T["years"][C.TAX_YEAR]
    old = set().union(*(edges(s) for s in T["old"]))
    tds = tds_tcs._rows()
    from tools.schemes_retire import EPF as E
    old_nil = {float(o[0][1]) for o in T["old"]}
    extra = [
        # Slab edges are written in lakh ("₹4 lakh to ₹8 lakh"); a slab tax in digits ("slab tax is ₹42,500") is a
        # worked result, so only lakh figures are tied here (LAKH_ONLY), and rates are left to "slab rates".
        ("slab edge", r"\bslabs?\b(?! (?:tax|rates?)\b)|\bbrackets?\b", edges(Y["slabs"]) | old, set(), 40),
        # Close to the word only: "12.5% plus surcharge and cess" is the base rate, not a surcharge rate.
        ("surcharge", r"surcharge", {float(a) for a, _ in T["sur"]},
         {round(r * 100, 4) for _, r in T["sur"]} | {round(BF.F.L["cess"] * 100, 4)}, 14),
        # TDS thresholds only: the rates vary by payment and payee, and sit next to advance-tax instalments.
        ("TDS", r"\bTDS\b|deducted at source", {float(r["thr"]) for r in tds if r["thr"]} | {30000.0}, set(), 40),
    ]
    out = []
    for name, rx, mv, pv, win in BF.topics():
        if name == "80CCD(1B)":  # "₹50,000 of NPS", "the ₹50,000 for your own NPS", "over ₹50,000 counts under 80CCD(1)"
            rx = re.compile(rx.pattern + r"|80CCD\s?\(1\)|\bof NPS\b|for (?:your )?(?:own )?NPS\b", re.I)
            mv = set(mv) | {float(BF.F.L["c80"])}  # 80CCD(1), your own NPS over ₹50,000, counts within the 80C ₹1.5 lakh
        if name in ("cess", "top rate", "slab rates"):  # a slab rate with cess on it: 26%, 20.8%, 15.6% (rate × 1.04)
            pv = set(pv) | {round(r * (1 + BF.F.L["cess"]) * 100, 4) for r in {s[2] for s in Y["slabs"]} | {s[2] for o in T["old"] for s in o}}
            if name == "cess":
                rx = re.compile(rx.pattern + r"|health and education cess", re.I)
        if name == "rebate":  # break_figures' rebate words less those that also sit by worked examples
            rx = re.compile(r"\brebate\b|\b87A\b|section 156\b|no tax (?:up to|on)|nil tax|zero-tax", re.I)
        if name == "EPF":  # the wage ceiling (new and old), the EPS share, the employer share and the shared 80C limit
            mv = set(mv) | {float(E["ceil"]), float(E["old_ceil"]), float(E["cap"]), float(BF.F.L["c80"])}
            pv = set(pv) | {round(E["eps"] * 100, 4), round(E["er"] * 100, 4)}
        if name == "home-loan interest":  # "a ₹2 lakh home loan" on the salary pages is the 24(b) interest figure
            rx = re.compile(rx.pattern + r"|\bhome loan\b", re.I)
        if name == "nil band":  # the old regime's basic exemption too (₹2.5, ₹3 and ₹5 lakh by age)
            mv = set(mv) | old_nil
        out.append((name, rx, mv, pv, win))
    for x in extra:
        out.append((x[0], re.compile(x[1], re.I), x[2], x[3], x[4]))
    return out


# A worked example or a question about one person's numbers: a sum ("₹15,00,000 − ₹50,000 standard deduction"), a
# result ("taxable income is", "slab tax is", "breaks even"), a person ("she", "his"), a question. Its figures are
# results and inputs, not limits, so only a figure right next to its topic word ("₹75,000 standard deduction") is tied.
WORKED = re.compile(r"[−+=×÷]\s*₹|₹[\d,.]+(?:\s*(?:lakh|crore))?\s*[−+=×÷]|\bworks? out\b|taxable income (?:is|of|was)\b|"
                    r"\bslab tax\b|\bslabs (?:give|charge|total)|\bbreaks? even\b|\bbreakeven\b|\b(?:she|he|her|his|they)\b|"
                    r"\?$|\bfor example\b|\be\.g\.|\bsay\b|\bless\b|\bleaves\b|\bcomes to\b|\bso\b|\bin all\b|"
                    r"\bassum|\bif your basic\b|cheaper by|\b(?:saves?|costs?) about\b|\bthe usual set\b", re.I)
NEAR = 3


def year_figures(T, clause):
    """Figures right for an earlier tax year the clause names: {topic: (money, pct)}."""
    m, p = set(), set()
    for a, b in YEAR.findall(clause):
        y = "%s-%s" % (a, b)
        if y == C.TAX_YEAR or y not in T["years"]:
            continue
        Y = T["years"][y]
        m |= edges(Y["slabs"]) | {float(Y["std"]), float(Y["rebate"]["upto"]), float(Y["rebate"]["max"]),
                                  float(Y["rebate"]["upto"] + Y["std"])}
        p |= {round(s[2] * 100, 4) for s in Y["slabs"]}
    return m, p


# ---------------------------------------------------------------- which figures are checked

# An amount of income, not a limit: "a ₹35 lakh salary", "₹50.75 lakh of salary", "₹15 lakh gross".
INCOME_AFTER = re.compile(r"\s*(?:a year\s*|a month\s*)?(?:of\s*)?(?:gross\s*|taxable\s*|total\s*)?(?:salary|salaries|CTC|income|gross|pay\b|earner|basic\b|loan\b|in sales|of sales|turnover|profit)", re.I)
# A percentage of pay assumed for a worked example ("an assumed 50% basic", "40% of gross"), not a rate.
SHARE_AFTER = re.compile(r"\s*(?:of\s*)?(?:(?:your|the)\s*)?(?:gross|basic|salary|CTC|pay\b)", re.I)


def limit_like(fig, clause):
    """True for a figure that could be a limit or rate the site holds centrally: a round amount (₹200, ₹12,500,
    ₹1.5 lakh, ₹12 lakh; not a worked result such as ₹46,800 or ₹6,07,500) that is not an amount of income, or a
    percentage that is not a share of pay."""
    after = clause[fig[1]:fig[1] + 30]
    if fig[2] == "pct":
        return not SHARE_AFTER.match(after)
    v = fig[3]
    if INCOME_AFTER.match(after):
        return False
    if v < 1000:
        return v % 50 == 0
    digits = ("%d" % round(v)).rstrip("0")
    return round(v) % 2500 == 0 and len(digits) <= 3


LAKH_ONLY = {"slab edge"}


def hit_needs_lakh(fig, clause, tps):
    """True when the figure's nearest topic takes only lakh figures and this one is written in digits."""
    hit = BF.nearest(clause, fig, tps)
    return bool(hit) and hit[1] in LAKH_ONLY and not re.search(r"lakh|crore", fig[4])


def break_strings():
    """The name, short name and line of every break that carry a figure, longest first."""
    out = {re.sub(r"\s+", " ", b.get(k) or "").strip() for _, b in BF.breaks() for k in ("name", "short", "line")}
    return sorted((x for x in out if "₹" in x or "%" in x), key=len, reverse=True)


def break_clauses():
    """Every clause of every break's prose: hubs and lists repeat them, and break_figures.py checks them already."""
    out = set()
    for _, b in BF.breaks():
        for _, t in BF.texts(b):
            for c in BF.CLAUSE.split(t):
                out.add(re.sub(r"\s+", " ", c).strip())
    return out


# ---------------------------------------------------------------- the pages

CELL = " ¦ "  # between the cells of a table row: a row is one block (its year is in its first cell), each cell a clause


class Text(HTMLParser):
    """The text of <main>, one string per block; script, style, template and JSON left out."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth, self.skip, self.blocks, self.cur = 0, 0, [], []

    def flush(self):
        t = re.sub(r"\s+", " ", "".join(self.cur)).strip()
        if t:
            self.blocks.append(t)
        self.cur = []

    def handle_starttag(self, tag, attrs):
        self.cur.append(CELL if tag in ("td", "th") else " ")
        if tag == "main":
            self.depth += 1
        if tag in ("script", "style", "template", "svg"):
            self.skip += 1
        if tag in BLOCK:
            self.flush()

    def handle_endtag(self, tag):
        self.cur.append(" ")
        if tag == "a":  # the end of a link: a hub card (title, line, amount) ends here, before the next card's title
            self.flush()
        if tag in ("script", "style", "template", "svg"):
            self.skip = max(0, self.skip - 1)
        if tag in BLOCK:
            self.flush()
        if tag == "main":
            self.flush()
            self.depth = max(0, self.depth - 1)

    def handle_data(self, data):
        if self.depth and not self.skip:
            self.cur.append(data)


def kind(rel):
    top = rel.split("/")[0]
    if top in ("guides", "states", "calculators"):
        return top
    if re.match(r"income-tax-on-.*-salary/$", rel):
        return "salary"
    if top in ("myths", "quiz", "tips", "calendar", "glossary", "i-just", "whats-new", "learn"):
        return top
    return "page"


def pages():
    """[(rel, kind, blocks)] for every built English page that is not a break."""
    breaks = {b["slug"] for _, b in BF.breaks()}
    langs = set()
    try:
        from tools.i18n import LANGS
        langs = {x["code"] for x in LANGS}
    except Exception:
        pass
    out = []
    for dp, dns, fns in os.walk(SITE):
        rel = os.path.relpath(dp, SITE).replace(os.sep, "/")
        rel = "" if rel == "." else rel + "/"
        top = rel.split("/")[0]
        if top in SKIP_TOP or top in langs:
            dns[:] = []
            continue
        if "index.html" not in fns or rel.rstrip("/") in breaks or rel == "":
            continue
        with open(os.path.join(dp, "index.html"), encoding="utf-8") as fh:
            h = NEXT_BLOCK.sub("", fh.read())
        if '<html lang="en-IN"' not in h:
            continue
        p = Text()
        p.feed(h)
        p.flush()
        out.append((rel, kind(rel), p.blocks))
    return sorted(out)


def scan(T):
    tps = topics(T)
    tps_near = [(a, b, c, d, min(w, NEAR)) for a, b, c, d, w in tps]
    seen_b = break_clauses()
    cards = break_strings()
    rows, total, n = [], 0, 0
    for rel, k, blocks in pages():
        n += 1
        for block in blocks:
            if "₹" in block or "%" in block:
                for c in cards:  # a break's name and line, repeated on a hub card: checked by break_figures.py
                    if c in block:
                        block = block.replace(c, " | ")
            row = YEAR.search(block.split(CELL.strip())[1]) if CELL.strip() in block and block.count(CELL.strip()) > 1 else None
            for clause in (c for part in re.split(r" \| |¦", block) for c in BF.CLAUSE.split(part)):
                figs = BF.figures_in(clause)
                if not figs or clause.strip() in seen_b:
                    continue
                ym, yp = year_figures(T, clause + (" " + row.group(0) if row else ""))
                use = tps_near if WORKED.search(clause.strip()) else tps
                for fig in figs:
                    total += 1
                    if not limit_like(fig, clause):
                        continue
                    if hit_needs_lakh(fig, clause, use):
                        continue
                    hit = BF.nearest(clause, fig, use)
                    if not hit:
                        continue
                    _, topic, allowed = hit
                    allowed = set(allowed) | (ym if fig[2] == "money" else yp)
                    ok = any(abs(fig[3] - a) < 1e-6 for a in allowed)
                    rows.append(dict(page=rel, kind=k, topic=topic, figure=fig[4], value=fig[3], fkind=fig[2], ok=ok,
                                     allowed=sorted(hit[2]), clause=clause.strip()))
    return rows, total, n


# ---------------------------------------------------------------- the year pages

# The pages that set tax years side by side, and the scripts that write their year-by-year text.
YEAR_PAGES = ["income-tax-slab-calculator/", "marginal-relief-12-lakh/", "marginal-relief-calculator/",
              "tax-by-year-comparison/", "what-changed-for-me/"]
YEAR_JS = ["static/t/tyc.js", "static/t/wc-me.js"]
CHECK_YEARS = ["2024-25", "2025-26", "2026-27"]  # each must be checked somewhere, or the test fails
YL = re.compile(r"\b20\d\d-\d\d\b")
RS = r"₹\s?(\d+(?:,\d+)*(?:\.\d+)?)(?:\s*(lakh|crore)\b)?"


def rupee(m, i=1):
    return BF.money_value(m.group(i), m.group(i + 1))


def rate_at(slabs, x):
    return next(r for lo, hi, r in slabs if x >= lo and (hi is None or x < hi))


def slab_tax(slabs, x):
    return sum((min(x, hi if hi is not None else x) - lo) * r for lo, hi, r in slabs if x > lo)


def say_year(T, where, y, text, prev=None):
    """What a page says about tax year y (a table row, a sentence) against tax.js. prev: the year before, for
    "same as" and "rose from". Returns (failures, number of claims checked)."""
    bad, n = [], 0
    Y = T["years"][y]
    sl = Y["slabs"]

    def fail(what):
        bad.append("%s: for %s it says %s; tax.js has otherwise ('%s')" % (where, y, what, text[:140]))

    for m in re.finditer(r"\bnil to " + RS, text, re.I):
        x, n = rupee(m), n + 1
        if not (rate_at(sl, x - 1) == 0 and rate_at(sl, x) > 0):
            fail("nil up to %s" % BF.show(x, "money"))
    for m in re.finditer(r"(\d+(?:\.\d+)?)%\s*(?:up )?to " + RS, text):
        x, r, n = rupee(m, 2), float(m.group(1)) / 100, n + 1
        if abs(rate_at(sl, x - 1) - r) > 1e-9:
            fail("%s%% up to %s" % (m.group(1), BF.show(x, "money")))
    for m in re.finditer(r"(\d+(?:\.\d+)?)%\s*above(?:\s+" + RS + ")?", text):
        r, n = float(m.group(1)) / 100, n + 1
        x = rupee(m, 2) if m.group(2) else None
        if abs((rate_at(sl, x) if x is not None else sl[-1][2]) - r) > 1e-9 or (x is not None and sl[-1][0] != x):
            fail("%s%% above %s" % (m.group(1), BF.show(x, "money") if x else "the last slab"))
    for m in re.finditer(r"slabs of " + RS + " each|steps every " + RS, text):
        x, n = rupee(m) if m.group(1) else rupee(m, 3), n + 1
        if any(hi - lo != x for lo, hi, _ in sl if hi is not None):
            fail("slabs %s wide" % BF.show(x, "money"))
    for m in re.finditer(r"standard deduction rose from " + RS + " to " + RS, text):
        n += 1
        if prev is None or T["years"][prev]["std"] != rupee(m) or Y["std"] != rupee(m, 3):
            fail("a standard deduction from %s to %s" % (BF.show(rupee(m), "money"), BF.show(rupee(m, 3), "money")))
    for m in re.finditer(r"income up to " + RS + " (?:is )?tax-free|rebate that makes income up to " + RS, text):
        x, n = (rupee(m) if m.group(1) else rupee(m, 3)), n + 1
        if x != Y["rebate"]["upto"]:
            fail("nil tax up to %s" % BF.show(x, "money"))
    same = re.search(r"\bSame as (20\d\d-\d\d)|\bNo change in slabs, standard deduction or rebate", text)
    if same:
        other, n = same.group(1) or prev, n + 1
        O = T["years"].get(other)
        if not O or O["slabs"] != sl or O["std"] != Y["std"] or O["rebate"] != Y["rebate"]:
            fail("the same as %s" % other)
    return bad, n


def table_rows(t):
    rows = []
    for r in re.findall(r"<tr.*?</tr>", t, re.S):
        rows.append([html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", c))).strip()
                     for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S)])
    return [r for r in rows if r]


def band(cell):
    """(lo, hi or None) of "Up to ₹2.5 lakh", "₹4 lakh to ₹5 lakh", "Above ₹24 lakh"; None if not a band."""
    ms = list(re.finditer(RS, cell))
    if re.match(r"Up to", cell) and len(ms) == 1:
        return 0, rupee(ms[0])
    if re.match(r"Above", cell) and len(ms) == 1:
        return rupee(ms[0]), None
    if len(ms) == 2 and " to " in cell:
        return rupee(ms[0]), rupee(ms[1])
    return None


def year_pages(T):
    """The year pages against tax.js: tables by tax year, slab tables, "same as" claims, worked slab sums, and the
    year-by-year text of their scripts. Returns (failures, {year: claims checked})."""
    bad, seen = [], collections.Counter()
    ys = sorted(T["years"])
    prev_of = {y: (ys[i - 1] if i else None) for i, y in enumerate(ys)}
    now = T["years"][C.TAX_YEAR]
    for rel in YEAR_PAGES:
        f = os.path.join(SITE, rel, "index.html")
        if not os.path.exists(f):
            bad.append("%s is not built" % rel)
            continue
        with open(f, encoding="utf-8") as fh:
            h = NEXT_BLOCK.sub("", fh.read())
        m = re.search(r"<main.*?</main>", h, re.S)
        main = m.group(0) if m else h
        for t in re.findall(r"<table.*?</table>", main, re.S):
            rows = table_rows(t)
            if len(rows) < 2:
                continue
            head = [c.lower() for c in rows[0]]
            if head[0].startswith("tax year"):
                prev = None
                for r in rows[1:]:
                    y = r[0]
                    if y not in T["years"] or len(r) != len(head):
                        continue
                    Y = T["years"][y]
                    for hd, cell in zip(head[1:], r[1:]):
                        where = "%s (table, %s)" % (rel, hd)
                        if "slab" in hd:
                            b, k = say_year(T, where, y, cell, prev or prev_of[y])
                            bad, seen[y] = bad + b, seen[y] + k
                        elif "standard deduction" in hd:
                            ms = re.search(RS, cell)
                            seen[y] += 1
                            if not ms or rupee(ms) != Y["std"]:
                                bad.append("%s: %s standard deduction '%s'; tax.js has %s" % (where, y, cell, BF.show(Y["std"], "money")))
                        elif "rebate" in hd:
                            ms = re.search(RS, cell)
                            mx = re.search(r"rebate up to " + RS, cell)
                            seen[y] += 1
                            if not ms or rupee(ms) != Y["rebate"]["upto"] or (mx and rupee(mx) != Y["rebate"]["max"]):
                                bad.append("%s: %s rebate '%s'; tax.js has %s, up to %s" % (where, y, cell,
                                           BF.show(Y["rebate"]["upto"], "money"), BF.show(Y["rebate"]["max"], "money")))
                    prev = y
            elif head[0] == "income":
                for r in rows[1:]:
                    b = band(r[0])
                    if not b or len(r) != len(head):
                        continue
                    for hd, cell in zip(head[1:], r[1:]):
                        sl = now["slabs"] if "new" in hd else T["old"][2 if "80" in hd else 1 if "60" in hd and "under" not in hd else 0] if "old" in hd else None
                        pm = re.match(r"(\d+(?:\.\d+)?)%|nil", cell, re.I)
                        if sl is None or not pm:
                            continue
                        want = float(pm.group(1)) / 100 if pm.group(1) else 0.0
                        lo, hi = b
                        seen[C.TAX_YEAR] += 1
                        if rate_at(sl, lo) != want or (hi is not None and rate_at(sl, hi - 1) != want):
                            bad.append("%s: slab table row '%s', %s: %s; tax.js has %g%% from %s"
                                       % (rel, r[0], hd, cell, rate_at(sl, lo) * 100, BF.show(lo, "money")))
        text = " ".join(Text_blocks(h))
        for clause in re.split(r"(?<=[.?!])\s+", text):
            if re.search(r"\bsame\b|\bunchanged\b", clause) and re.search(r"slab|standard deduction|rebate", clause, re.I):
                named = [y for y in YL.findall(clause) if y in T["years"]]
                pair = named[:2] if len(named) >= 2 else ([named[0], C.TAX_YEAR] if named else [])
                if len(pair) == 2 and pair[0] != pair[1]:
                    A, B = T["years"][pair[0]], T["years"][pair[1]]
                    for word, k in (("slab", "slabs"), ("standard deduction", "std"), ("rebate", "rebate")):
                        if word in clause.lower():
                            seen[pair[0]] += 1
                            seen[pair[1]] += 1
                            if A[k] != B[k]:
                                bad.append("%s: says the %s are the same in %s and %s; tax.js differs ('%s')"
                                           % (rel, word, pair[0], pair[1], clause[:140]))
            for m in re.finditer(r"[Ss]lab tax on " + RS + r" is " + RS + r"|\bAt " + RS + r" the slabs give " + RS, clause):
                x, v = (rupee(m), rupee(m, 3)) if m.group(1) else (rupee(m, 5), rupee(m, 7))
                seen[C.TAX_YEAR] += 1
                if abs(slab_tax(now["slabs"], x) - v) > 1:
                    bad.append("%s: slab tax on %s is %s by tax.js, not %s"
                               % (rel, BF.show(x, "money"), "₹{:,.0f}".format(slab_tax(now["slabs"], x)), BF.show(v, "money")))
            for m in re.finditer(r"\bAt " + RS + r" the slab tax equals the excess", clause):
                x, up = rupee(m), now["rebate"]["upto"]
                seen[C.TAX_YEAR] += 1
                if abs(slab_tax(now["slabs"], x) - (x - up)) > 1:
                    bad.append("%s: says the slab tax equals the excess over %s at %s; tax.js does not"
                               % (rel, BF.show(up, "money"), BF.show(x, "money")))
    for js in YEAR_JS:
        with open(os.path.join(SRC, js), encoding="utf-8") as fh:
            src = fh.read()
        for m in re.finditer(r'"(20\d\d-\d\d)":\s*"((?:[^"\\]|\\.)*)"', src):
            if m.group(1) in T["years"]:
                b, k = say_year(T, js, m.group(1), m.group(2), prev_of[m.group(1)])
                bad, seen[m.group(1)] = bad + b, seen[m.group(1)] + k
        for m in re.finditer(r'"([^"]*same in both years[^"]*)"', src):  # wc-me.js: 2025-26 against 2026-27
            A, B = T["years"][prev_of[C.TAX_YEAR]], now
            seen[C.TAX_YEAR] += 1
            if A != B:
                bad.append("%s: says slabs, standard deduction and rebate are the same in %s and %s; tax.js differs"
                           % (js, prev_of[C.TAX_YEAR], C.TAX_YEAR))
            if re.search(RS, m.group(1)):
                bad.append("%s: a figure typed into '%s': read it from TB.tax" % (js, m.group(1)[:80]))
    for y in CHECK_YEARS:
        if not seen[y]:
            bad.append("year pages: nothing checked for %s (did a table or sentence move?)" % y)
    return bad, seen


def Text_blocks(h):
    p = Text()
    p.feed(h)
    p.flush()
    return p.blocks


# ---------------------------------------------------------------- main

def main():
    T = tax_years()
    rows, total, n = scan(T)
    bad_rows = [r for r in rows if not r["ok"]]
    found = collections.Counter((r["page"], r["topic"], r["figure"]) for r in bad_rows)
    if "--list" in sys.argv:
        for r in rows:
            print("%-4s %-40s %-18s %-12s %s" % ("ok" if r["ok"] else "BAD", r["page"], r["topic"], r["figure"],
                                                 r["clause"][:110]))
    if "--draft" in sys.argv:
        out = [{"page": p, "topic": t, "figure": f, "count": c, "reason": ""} for (p, t, f), c in sorted(found.items())]
        print(json.dumps(out, indent=1, ensure_ascii=False))
        return
    with open(OK_FILE, encoding="utf-8") as fh:
        ok = json.load(fh)
    listed, bad = {}, []
    for e in ok:
        key = (e["page"], e["topic"], e["figure"])
        if key in listed:
            bad.append("duplicate allowlist entry %s / %s / %s" % key)
        if not e.get("reason", "").strip():
            bad.append("allowlist entry %s / %s / %s has no reason" % key)
        listed[key] = e
    by = collections.defaultdict(list)
    for r in bad_rows:
        by[(r["page"], r["topic"], r["figure"])].append(r)
    built = {r[0] for r in pages()}
    for key, c in sorted(found.items()):
        e = listed.get(key)
        if not e or c > e["count"]:
            r0 = by[key][0]
            bad.append("%s: %s next to %s, which the site holds as %s; %d found, %d listed:"
                       % (key[0], key[2], key[1], " / ".join(BF.show(a, r0["fkind"]) for a in r0["allowed"]),
                          c, e["count"] if e else 0))
            bad += ["    %s" % r["clause"][:150] for r in by[key]]
    for key, e in sorted(listed.items()):
        if key[0] not in built:
            bad.append("allowlist entry for %s: no such built page" % key[0])
        elif found.get(key, 0) < e["count"]:
            bad.append("%s / %s / %s: listed %d, found %d; lower the count in page_figures_ok.json"
                       % (key + (e["count"], found.get(key, 0))))
    yp, ychecked = year_pages(T)
    bad += yp
    kinds = collections.Counter(r["kind"] for r in rows)
    print("%d figures on %d pages; %d tied to a topic and checked (%s); %d mismatches, %d listed with a reason; "
          "year pages: %s claims checked (%s), %s" % (total, n, len(rows), ", ".join("%s %d" % kv for kv in kinds.most_common()),
                             len(bad_rows), sum(e["count"] for e in ok), sum(ychecked.values()),
                             ", ".join("%s %d" % kv for kv in sorted(ychecked.items())), "agree with tax.js" if not yp else "DISAGREE"))
    if bad:
        print("\nFAIL page_figures:\n  " + "\n  ".join(bad))
        print("Fix the figure at its source (or write it from taxjs.F), or add it to tests/page_figures_ok.json "
              "with a reason.")
        sys.exit(1)
    print("PASS page_figures")


if __name__ == "__main__":
    main()
