"""The small-savings quarter is stated the same way everywhere: config.RATE_QTR.

    python3 taxbachat/_src/tests/rate_quarter.py     (run by tests/all.py; build the site first)

Fails if
  - RATE_QTR's label, span and end disagree with each other;
  - a built page's data-rateq is not "end|label", or a rate page's "These were the rates for" note is not the label
    (shown from the day after end);
  - a rate page (one with the rate note, plus RATE_PAGES), a non-English page (hi/ and the rest), or a source file in
    SOURCES names a quarter other than RATE_QTR's (or, for the "due by" note, the quarter after it), or a half-year
    other than the one RATE_QTR falls in. Quarters and half-years are found in English ("October to December 2026",
    "1 October to 31 December 2026", "Oct-Dec 2026") and in Hindi ("अक्टूबर से दिसंबर 2026", Devanagari digits too);
  - the RFRB coupon period (tools/schemes_more.py RFRB["rate_for"]) is not the half-year holding RATE_QTR;
  - the PPF next-quarter note (tools/schemes_retire.py PPF["next"]) is not about the quarter after RATE_QTR, due by
    RATE_QTR's end;
  - the STALE_TEXT rows for these three (build.py) do not end on RATE_QTR's end.
Other spans (a tax year, "1 April to 31 December 2027") are not quarters or half-years and are ignored."""
import contextlib
import datetime
import glob
import html
import io
import os
import re
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.dirname(SRC)
sys.path[:0] = [SRC, os.path.join(SRC, "tools")]
import config as C  # noqa: E402

# Pages that show small-savings rates; each must exist and carry the rate note. Any other page with the note is
# checked too.
RATE_PAGES = ["ppf-calculator", "sukanya-samriddhi-calculator", "scss-calculator", "nsc-calculator", "kvp-calculator",
              "tax-saver-fd-calculator", "elss-calculator", "rbi-floating-rate-bonds-calculator",
              "goal-savings-calculator", "retirement-corpus-calculator",
              "post-office-mis-calculator"]
# Files that hold rate-quarter wording (MAINTAINING.md "Every quarter", plus the Hindi page builders).
SOURCES = ["config.py", "tools/schemes_save.py", "tools/schemes_retire.py", "tools/schemes_more.py", "tools/goals.py",
           "tools/pro_retire.py", "tools/verify_page.py", "tools/calc_hi.py", "tools/_hi_ui.py",
           "static/t/ssav-calc.js", "static/t/sret-ppf.js", "static/t/smore-elss.js", "static/t/smore-rfrb.js",
           "static/t/goal-savings.js", "static/t/goal-retirement.js", "static/t/pro-retire.js", "static/t/pro-invest.js",
           "static/site.js", "tools/pomis.py", "static/t/pomis.js"]
# The translated pages' words (tools/i18n/<lang>/, with calc/<slug>.py for each calculator).
SOURCES += sorted(os.path.relpath(f, SRC) for f in glob.glob(os.path.join(SRC, "tools", "i18n", "**", "*.py"), recursive=True))
# Calculators whose month ranges are not rate quarters (LTA journeys: "January to March 2026" is calendar months).
NOT_RATES = ["salary-allowances-tax-free-calculator"]
SOURCES = [f for f in SOURCES if not any(f.endswith("/calc/" + s.replace("-", "_") + ".py") for s in NOT_RATES)]
STALE_SLUGS = ["small-savings-rates", "rbi-floating-rate-bonds-calculator", "ppf-calculator"]

EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",
      "December"]
HI = [["जनवरी"], ["फ़रवरी", "फरवरी"], ["मार्च"], ["अप्रैल", "अप्रेल"], ["मई"], ["जून"], ["जुलाई"], ["अगस्त"],
      ["सितंबर", "सितम्बर"], ["अक्टूबर", "अक्तूबर"], ["नवंबर", "नवम्बर"], ["दिसंबर", "दिसम्बर"]]
MONTH = {}
for i, m in enumerate(EN):
    MONTH[m.lower()] = MONTH[m[:3].lower()] = i + 1
    if m == "September":
        MONTH["sept"] = 9
    for h in HI[i]:
        MONTH[h] = i + 1
M = "(" + "|".join(sorted((re.escape(k) for k in MONTH), key=len, reverse=True)) + ")"
TO = r"\s*(?:to|until|till|से|–|—|-)\s*"
# "1 October [2026] to 31 December 2026" (a span), "October [2026] to December 2026" (a label)
SPAN = re.compile(r"(?<![\w\d])(\d{1,2})\s+" + M + r"(?:\s+(\d{4}))?" + TO + r"(\d{1,2})\s+" + M + r"\s+(\d{4})(?!\d)",
                  re.I)
LABEL = re.compile(r"(?<![\w\d])" + M + r"(?:\s+(\d{4}))?" + TO + M + r"\.?\s+(\d{4})(?!\d)", re.I)
DEVA = str.maketrans("०१२३४५६७८९", "0123456789")


def month(s):
    return MONTH[s.lower().rstrip(".")]


def norm(text):
    return html.unescape(text).translate(DEVA).replace("\u00a0", " ").replace("\u2011", "-")


def periods(text):
    """(kind, (start year, start month), (end year, end month), quoted text) for each quarter or half-year named."""
    text, out, used = norm(text), [], []
    for m in SPAN.finditer(text):
        d1, m1, y1, d2, m2, y2 = m.groups()
        if d1 != "1":
            continue
        used.append(m.span())
        out.append(((int(y1 or y2), month(m1)), (int(y2), month(m2)), m.group(0)))
    for m in LABEL.finditer(text):
        if any(a <= m.start() < b for a, b in used):
            continue
        m1, y1, m2, y2 = m.groups()
        out.append(((int(y1 or y2), month(m1)), (int(y2), month(m2)), m.group(0)))
    res = []
    for s, e, q in out:
        n = (e[0] - s[0]) * 12 + e[1] - s[1] + 1
        if n == 3 and s[1] in (1, 4, 7, 10):
            res.append(("quarter", s, e, q))
        elif n == 6 and s[1] in (1, 7):
            res.append(("half-year", s, e, q))
    return res


def add_months(ym, k):
    y, m = ym
    i = y * 12 + m - 1 + k
    return (i // 12, i % 12 + 1)


def main():
    bad = []
    R = C.RATE_QTR
    end = datetime.date.fromisoformat(R["end"])
    q_end = (end.year, end.month)
    q_start = add_months(q_end, -2)
    cur = ("quarter", q_start, q_end)
    nxt = ("quarter", add_months(q_end, 1), add_months(q_end, 3))
    h_start = (end.year, 1 if end.month <= 6 else 7)
    half = ("half-year", h_start, add_months(h_start, 5))
    if end.month not in (3, 6, 9, 12) or (end + datetime.timedelta(days=1)).day != 1:
        bad.append(f"config.RATE_QTR end {R['end']} is not the last day of a quarter")
    for key in ("label", "span"):
        p = periods(R[key])
        if len(p) != 1 or p[0][:3] != cur:
            bad.append(f"config.RATE_QTR {key} {R[key]!r} is not the quarter ending {R['end']}")
    m = re.match(r"1 \w+ to (\d+) ", R["span"])
    if m and int(m.group(1)) != end.day:
        bad.append(f"config.RATE_QTR span {R['span']!r} does not end on {R['end']}")

    def label(p):
        (y1, m1), (y2, m2) = p[1], p[2]
        return f"{EN[m1 - 1]} {y1} to {EN[m2 - 1]} {y2}"

    def scan(where, text, allow_next):
        for p in periods(text):
            if p[:3] == cur or p[:3] == half or (allow_next and p[:3] == nxt):
                continue
            bad.append(f"{where}: {p[3]!r} ({p[0]} {label(p)}); config.RATE_QTR is {label(cur)}")

    # source files
    for f in SOURCES:
        path = os.path.join(SRC, f)
        if not os.path.exists(path):
            bad.append(f"no file {f} (update SOURCES in tests/rate_quarter.py)")
            continue
        for n, line in enumerate(open(path, encoding="utf-8"), 1):
            scan(f"{f}:{n}", line, True)

    # RFRB coupon period and the PPF next-quarter note
    import schemes_more
    import schemes_retire
    rf = schemes_more.RFRB["rate_for"]
    p = periods(rf)
    if len(p) != 1 or p[0][0] != "half-year":
        bad.append(f"tools/schemes_more.py RFRB rate_for {rf!r} is not a half-year (1 January or 1 July on)")
    elif p[0][:3] != half:
        bad.append(f"tools/schemes_more.py RFRB rate_for {rf!r} is not the half-year holding {R['label']} "
                   f"({label(half)})")
    nx = schemes_retire.PPF["next"]
    p = periods(nx)
    if len(p) != 1 or p[0][:3] != nxt:
        bad.append(f"tools/schemes_retire.py PPF next {nx!r} does not name the quarter after {R['label']} "
                   f"({label(nxt)})")
    d = re.search(r"by (\d{1,2}) (\w+) (\d{4})", nx)
    if not d or datetime.date(int(d.group(3)), month(d.group(2)), int(d.group(1))) != end:
        bad.append(f"tools/schemes_retire.py PPF next {nx!r} is not 'due by' the end of {R['label']} ({R['end']})")

    # STALE_TEXT rows
    with contextlib.redirect_stdout(io.StringIO()):  # build.py's import prints notes
        import build
    rows = {}
    for slug, what, last in build.STALE_TEXT:
        if slug in STALE_SLUGS:
            rows.setdefault(slug, []).append(last)
            if last != R["end"]:
                bad.append(f"build.py STALE_TEXT {slug} ends {last}, config.RATE_QTR ends {R['end']}")
            scan(f"build.py STALE_TEXT {slug}", what, True)
    for slug in STALE_SLUGS:
        if slug not in rows:
            bad.append(f"build.py STALE_TEXT has no {slug} row")

    # built pages
    want = f'data-rateq="{R["end"]}|{html.escape(R["label"])}"'
    note = f'data-from="{build.day_after(R["end"])}" hidden>These were the rates for {html.escape(R["label"])}. '
    pages = sorted(glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True))
    pages = [p for p in pages if "/_src/" not in p and "/node_modules/" not in p]
    if len(pages) < 100:
        bad.append(f"only {len(pages)} built pages under {SITE}: run python3 build.py first")
    n_rate = n_other = 0
    found = set()
    for path in pages:
        rel = os.path.relpath(os.path.dirname(path), SITE).replace(os.sep, "/")
        text = open(path, encoding="utf-8").read()
        if want not in text:
            bad.append(f"{rel}/: data-rateq is not {R['end']}|{R['label']}")
        lang = re.search(r'<html lang="([^"]*)"', text)
        other = bool(lang) and not lang.group(1).lower().startswith("en")
        rate = 'class="ratenote"' in text or rel in RATE_PAGES
        if rate:
            n_rate += 1
            found.add(rel)
            if note not in text:
                bad.append(f"{rel}/: the rate note does not read 'These were the rates for {R['label']}' "
                           f"from {build.day_after(R['end'])}")
            nexts = [p for p in periods(text) if p[:3] == nxt]
            if nexts and rel != "ppf-calculator":
                bad.append(f"{rel}/: names the next quarter ({label(nxt)}), only the PPF 'due by' note may")
            scan(rel + "/", text, rel == "ppf-calculator")
        elif other and rel.split("/")[-1] not in NOT_RATES:
            n_other += 1
            scan(rel + "/", text, False)
    for slug in RATE_PAGES:
        if slug not in found:
            bad.append(f"no built page {slug}/ (update RATE_PAGES in tests/rate_quarter.py)")
    for path, s in (("rbi-floating-rate-bonds-calculator", rf), ("ppf-calculator", nx)):
        f = os.path.join(SITE, path, "index.html")
        if os.path.exists(f) and html.escape(s, quote=False) not in open(f, encoding="utf-8").read() \
                and s not in open(f, encoding="utf-8").read():
            bad.append(f"{path}/ does not show {s!r}: rebuild")

    if bad:
        print("FAIL: rate quarter out of step with config.RATE_QTR:\n  " + "\n  ".join(bad))
        return 1
    print(f"Rate quarter {R['label']}: {len(SOURCES)} source files, {len(pages)} pages ({n_rate} rate pages, "
          f"{n_other} non-English) agree")
    return 0


if __name__ == "__main__":
    sys.exit(main())
