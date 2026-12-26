"""Titles, descriptions, H1s and FAQ questions (seo-titles).   python3 taxbachat/_src/tests/seo_titles.py   (build first)

Run on its own and from tests/seo_new.py. Checks:
- OP-2 seo.fit_title(): fixtures in English and a language cut at a clause, drop "(AY ...)" first, and never end in a
  small word, "section", "old", a bare number or an open bracket; brackets balance. On the built site every title
  (English and language pages) passes seo.title_bad_end(), except NATURAL endings below (whole names, not cuts).
- OP-1 English calculator and break pages: "FY <year>" in the title or description, and the year line under the H1
  linking the tax year converter; pages about last year (2025-26) name it "FY 2025-26 (AY 2026-27)" in title and H1,
  and "FY 2025-26" in the description.
- OP-3 a break whose old section is one people search for (build.searched_code) has it in its title or description;
  no title ends "what it saves in <year>".
- OP-4 no English break page asks the six bare questions ("Does it work in the new regime?"); the FAQPage questions
  are the visible ones.
- OP-6 (warning only) a calculator's description names it.
- OP-7 the regime, slab and advance tax pages have distinct titles; the old-vs-new H1 names the calculator and year.
- OP-11/12/14 home title has the open-break count and "income tax"; no year twice in a title; no Title Case titles;
  the About title; the calculators hub count equals its cards, each a built page, and the home page gives the same.
- OP-5 the data sheet of a break is a <dl> (no h2 labels) and the footer has no h2.
"""
import html
import json
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1]
SITE = SRC.parent
sys.path.insert(0, str(SRC))
import config as C  # noqa: E402
import seo  # noqa: E402

NATURAL = ("pays for", "live in")  # whole break names that end on a preposition, as people say them
WARN = []
# common words that are capitalised only in a Title Case title ("Vehicle Loan Offer Comparison")
TITLE_CASE = {"Calculator", "Checker", "Loan", "Tax", "Cost", "Comparison", "Transfer", "Balance", "Prepayment",
              "Foreclosure", "Planner", "Finder", "Effective", "Income", "Deduction", "Return", "And", "For", "Of"}


def pages():
    langs = {p.name for p in SITE.iterdir() if p.is_dir() and (p / "index.html").exists() and len(p.name) <= 3}
    for f in sorted(SITE.rglob("index.html")):
        if "_src" in f.parts:
            continue
        rel = f.relative_to(SITE).parent.as_posix()
        rel = "" if rel == "." else rel + "/"
        top = rel.split("/")[0]
        yield rel, (top if top in langs and rel != "" and not rel.startswith(("offline/", "embed/")) else "en"), f.read_text(encoding="utf-8")


def head(s):
    h = s.split("</head>", 1)[0]
    t = html.unescape(re.search(r"<title>(.*?)</title>", h, re.S).group(1))
    d = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', h).group(1))
    m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    return t, d, (" ".join(html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).split()) if m else "")


def unit():
    errs = []
    cases = [
        "Long-term holding periods: 12 months for shares, 24 months for anything else | TaxBachat",
        "Lower TDS certificate calculator: Form 128, section 395 (old 197), 2026-27 | TaxBachat",
        "Freelancer rate calculator: the hourly, daily and monthly rate to charge, FY 2026-27 | TaxBachat",
        "A house you use for your own business or profession isn’t taxed as house property | TaxBachat",
        "Indexation or 12.5% on land and buildings bought before 23 July 2024 | TaxBachat",
        "Property owned before April 2001: use its 2001 value as your cost | TaxBachat",
        "Company losses after a share sale or partner exit: section 79 (old section 79) | TaxBachat",
        "ভারতীয় শেয়ার ও মিউচুয়াল ফান্ডে NRI-এর কর: কর, TDS আর রিটার্ন, তালিকাভুক্ত ও তালিকাবহির্ভূত | TaxBachat",
    ]
    for c in cases:
        t = seo.fit_title(c)
        if len(t) > seo.TITLE_MAX or seo.title_bad_end(t):
            errs.append(f"fit_title({c!r}) = {t!r}: {seo.title_bad_end(t) or 'too long'}")
    t = seo.fit_title(f"Old vs new tax regime calculator, {C.FY_AY} | {C.SITE_NAME}")
    if C.AY_OLD in t or C.FY_LABEL not in t:
        errs.append(f"fit_title should drop the (AY ...) first: {t!r}")
    # seo-titles-data: a bare current year in a calculator's or break's description gets its FY label, but not
    # "tax year <year>", "AY <year>" or the end of a range
    y = C.TAX_YEAR
    for src, want in ((f"Alternate minimum tax for {y} under section 206(2): adjusted total income.", f"for {C.FY_LABEL} under"),
                      (f"The Cost Inflation Index, 2001-02 to {y}.", f"2001-02 to {y}."),
                      (f"Under the 2025 Act from tax year {y}.", f"tax year {y}."),
                      (f"Your tax in {C.prev_year()} and {y} side by side.", f"and {y} side")):
        if want not in seo.year_desc(src, "tool"):
            errs.append(f"year_desc({src!r}) = {seo.year_desc(src, 'tool')!r}: want {want!r}")
    t = seo.fit_title(f"HRA calculator, {C.FY_AY} | {C.SITE_NAME}")
    if C.FY_AY not in t:
        errs.append(f"fit_title dropped a year label that fits: {t!r}")
    return errs


def check():
    errs = unit()
    sys.path.insert(0, str(SRC))
    import build  # noqa: E402  (module level only loads the data; main() builds)
    breaks = dict(build.BYSLUG)
    tools = {t["slug"]: t for t in build.TOOLS}
    py = C.prev_year()
    bare_q = {"Does it work in the new regime?", "Who is it for?", "Who does it?", "Where is it in the law?",
              "What is the deadline?", f"How much can it save in {C.TAX_YEAR}?"}
    titles = {}
    for rel, lang, s in pages():
        t, d, h1 = head(s)
        titles[rel] = t
        w = rel or "home"
        bad = seo.title_bad_end(t)
        if bad and not t.removesuffix(" | " + C.SITE_NAME).endswith(NATURAL):
            errs.append(f"{w}: title {t!r} {bad} (OP-2)")
        if lang != "en":
            continue
        if re.search(rf"{C.TAX_YEAR}\D.*\b{C.TAX_YEAR}\b", t.replace(C.FY_AY, C.FY_LABEL)):
            errs.append(f"{w}: the year twice in the title: {t!r} (OP-12)")
        caps = set(re.findall(r"(?<!^)(?<!: )\b[A-Z][a-z]+", t.removesuffix(" | " + C.SITE_NAME))) & TITLE_CASE
        if len(caps) >= 2:
            errs.append(f"{w}: Title Case title {t!r}; use sentence case (OP-12)")
        slug = rel[:-1]
        if slug in breaks or slug in tools:
            prev = py in slug
            want = C.fy(py) if prev else C.FY_LABEL
            if want not in t and want not in d:
                room = (len(t.removesuffix(" | " + C.SITE_NAME)) + len(", " + want) <= seo.TITLE_MAX
                        or (not re.search(r"\b20\d\d-\d\d\b", d) and len(d + f" For {want}.") <= seo.DESC_MAX))
                (errs if room else WARN).append(f"{w}: neither title nor description says {want}"
                                                + (" (OP-1)" if room else " (OP-1: no room; give it a shorter meta or name)"))
            if 'class="small yrline"' not in s or f'href="{C.BASE}tax-year-converter/"' not in s.split('class="small yrline"', 1)[-1][:600]:
                errs.append(f"{w}: no year line under the H1 (OP-1)")
            if prev and (C.fy_ay(py) not in t or C.fy_ay(py) not in h1):
                errs.append(f"{w}: title and H1 must name {C.fy_ay(py)}: {t!r} / {h1!r} (OP-1)")
        if slug in breaks:
            b = breaks[slug]
            if b.get("seo_meta") and not d.startswith(build.curly(" ".join(b["seo_meta"].split()))[:60]):
                errs.append(f"{w}: description {d!r} is not its seo_meta (seo-titles-data)")
            code = build.searched_code(b)
            if code and not (build.has_code(t, code) or build.has_code(d, code)):
                errs.append(f"{w}: section {code} is in neither title nor description (OP-3)")
            if re.search(r"what it saves in \d{4}-\d{2}", t):
                errs.append(f"{w}: title {t!r} (OP-3)")
            qs = [" ".join(html.unescape(re.sub(r"<[^>]+>", "", q)).split()) for q in re.findall(r"<dt>(.*?)</dt>", s.split('<dl class="qa">', 1)[-1].split("</dl>", 1)[0], re.S)]
            if bare_q & set(qs):
                errs.append(f"{w}: FAQ question without its subject: {sorted(bare_q & set(qs))} (OP-4)")
            ld = [n for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
                  for n in json.loads(blk.replace("<\\/", "</")).get("@graph", [])]
            names = [q["name"] for n in ld if n.get("@type") == "FAQPage" for q in n["mainEntity"]]
            if names and not set(names) <= set(qs):
                errs.append(f"{w}: FAQPage questions differ from the visible ones (OP-4)")
            facts = s.split('<dl class="facts">', 1)[-1].split("</dl>", 1)[0] if '<dl class="facts">' in s else ""
            if not facts or "<h2" in facts or "<dt>" not in facts:
                errs.append(f"{w}: data sheet is not a <dl class=\"facts\"> of dt/dd (OP-5)")
        if slug in tools:
            name = tools[slug]["name"]
            # the name as written, or with its bare year labelled FY by seo.fy_bare_desc() ("GST due dates FY 2026-27")
            if not name.endswith("?") and not any(x.lower() in d.lower() for x in (name, seo.fy_bare_desc(name))):
                WARN.append(f"{w}: description does not name the calculator ({name}) (OP-6)")
        if "<footer" in s and "<h2" in s.split("<footer", 1)[1]:
            errs.append(f"{w}: h2 in the footer (OP-5)")
    group = ["old-vs-new/", "choose-the-cheaper-regime/", "regime-breakeven-finder/", "which-regime-quiz/",
             "income-tax-slab-calculator/", "income-tax-calculator/", "advance-tax/", "advance-tax-calculator/"]
    got = [titles.get(r, "") for r in group]
    if len(set(got)) != len(got) or "" in got:
        errs.append(f"OP-7 titles not distinct: {got}")
    t_ovn, _, h1 = head((SITE / "old-vs-new" / "index.html").read_text(encoding="utf-8"))
    if h1 != f"Old vs new tax regime calculator, {C.FY_LABEL}":
        errs.append(f"old-vs-new H1 is {h1!r} (OP-7)")
    for slug in ("advance-tax", "advance-tax-calculator"):
        if "advance tax" not in titles.get(slug + "/", "").lower():
            errs.append(f"{slug}: title does not say advance tax (OP-7)")
    home = (SITE / "index.html").read_text(encoding="utf-8")
    t, d, h1 = head(home)
    n_open = sum(1 for b in json.loads((SITE / "breaks.json").read_text(encoding="utf-8"))["breaks"] if b.get("status") == "open")
    if f"all {n_open} " not in t.lower() or "income tax" not in t.lower() or "income tax" not in h1.lower() or C.FY_LABEL not in h1:
        errs.append(f"home title {t!r} / H1 {h1!r} should say income tax, the {n_open} open breaks and {C.FY_LABEL} (OP-11)")
    if titles.get("about/") != f"About {C.SITE_NAME} and how we check our figures":
        errs.append(f"about/ title is {titles.get('about/')!r} (OP-12)")
    hub = (SITE / "calculators" / "index.html").read_text(encoding="utf-8")
    m = re.search(r'<p class="lede">(\d+) calculators', hub)
    cards = set(re.findall(r'<a href="[^"]*" data-s="([^"]+)"', hub))
    if not m or int(m.group(1)) != len(cards):
        errs.append(f"calculators hub says {m and m.group(1)} calculators but has {len(cards)} cards (OP-14)")
    for c in cards:
        if not (SITE / c / "index.html").exists():
            errs.append(f"calculators hub card {c} has no page (OP-14)")
    hm = re.search(r"(\d+) free calculators", home)
    if not hm or int(hm.group(1)) != len(cards):
        errs.append(f"home says {hm and hm.group(1)} calculators, the hub has {len(cards)} (OP-14)")
    return errs


if __name__ == "__main__":
    errs = check()
    for e in errs[:80]:
        print("ERR", e)
    for w in WARN[:15]:
        print("WARN", w)
    if len(WARN) > 15:
        print(f"WARN ... and {len(WARN) - 15} more")
    print(f"seo_titles: {len(errs)} problems, {len(WARN)} warnings")
    sys.exit(1 if errs else 0)
