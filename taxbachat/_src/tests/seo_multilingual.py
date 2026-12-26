"""Multilingual SEO checks on the built site.   python3 taxbachat/_src/tests/seo_multilingual.py   (build first)

- (L8) every built page has <meta charset="utf-8"> in its first 1024 bytes, and no data-langs attribute on <html>
  (the picker's list is <script type="application/json" id="tb-langs"> in <head>).
- (L3, L4) every built language has its own page at /<code>/ (tools/languages.py: a guide or a home): <html lang> is
  the language's tag (dir="rtl" for a right-to-left script), it is in sitemap-<code>.xml, its hreflang cluster lists
  every language's page at /<code>/ plus languages/ (en-IN, x-default), and languages/ links each one.
- (L2) each of those pages links every calculator of its language at /<code>/<slug>/ (the published ones).
- (L3, L5) every other page under /<code>/ has the language's page as breadcrumb level 2 (visible and in JSON-LD).
- (L9) a translated calculator's link to its English page is in the language, with the English page's name in
  <span lang="en-IN">; "English page: full explanation" is gone.
- (OP-13) the Hindi titles of the main calculators say "वित्त वर्ष <tax year>", and the income tax calculator's says
  "आयकर (इनकम टैक्स)".
"""
import json
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1]
OUT = SRC.parent
sys.path.insert(0, str(SRC))
import config as C  # noqa: E402
from tools import i18n  # noqa: E402
from tools.i18n import site as I18N  # noqa: E402

errs = []


def check(ok, msg):
    if not ok:
        errs.append(msg)


def read(rel):
    f = OUT / rel / "index.html"
    return f.read_text(encoding="utf-8") if f.exists() else None


B, S = C.BASE, C.SITE
pages = {}
for f in OUT.rglob("index.html"):
    rel = f.relative_to(OUT).parent.as_posix()
    if rel.startswith("_src"):
        continue
    pages["" if rel == "." else rel + "/"] = f

# ---- L8: charset early, no data-langs on <html>
for rel, f in pages.items():
    raw = f.read_bytes()
    check(b'<meta charset="utf-8">' in raw[:1024], f"{rel}: <meta charset> not in the first 1024 bytes")
    check(not re.search(rb"<html [^>]*data-langs=", raw[:4096]), f"{rel}: data-langs on <html>")

codes = I18N.codes()
own = {c: I18N.guide_rel(c) for c in codes}
sitemap = {c: (OUT / f"sitemap-{c}.xml").read_text(encoding="utf-8") for c in codes if (OUT / f"sitemap-{c}.xml").exists()}
idx = read("languages/") or ""
check(idx, "languages/ not built")
for c in codes:
    L, rel = i18n.get(c), own[c]
    s = read(rel)
    if s is None:
        errs.append(f"{c}: no page at /{rel}")
        continue
    want = f'<html lang="{L["tag"]}"' + (' dir="rtl"' if L["dir"] == "rtl" else "")
    check(s.startswith("<!DOCTYPE html>" + want), f"{rel}: root tag is not {want}")
    check(f"<loc>{S}/{rel}</loc>" in sitemap.get(c, ""), f"{rel} not in sitemap-{c}.xml")
    head = s.split("</head>", 1)[0]
    alts = dict(re.findall(r'<link rel="alternate" hreflang="(.*?)" href="(.*?)">', head))
    for c2 in codes:
        if I18N.guide_rel(c2) == f"{c2}/" and not any("" in r for _, r in I18N.mirrors(c2)):
            check(alts.get(i18n.get(c2)["tag"]) == f"{S}/{I18N.guide_rel(c2)}", f"{rel}: hreflang {c2} missing")
    check(alts.get("en-IN") == f"{S}/languages/" and alts.get("x-default") == f"{S}/languages/", f"{rel}: en-IN/x-default not languages/")
    check(f'href="{B}{rel}"' in idx, f"languages/ does not link {rel}")
    # L2: the language's calculators, at its own URLs
    body = s.split("<main", 1)[-1]
    for slug in I18N.pkg(c).SLUGS:
        if read(f"{c}/{slug}/") is not None:
            check(f'href="{B}{c}/{slug}/"' in body, f"{rel}: no link to {c}/{slug}/")

# ---- L3, L5, L9 on every page in a language
CRUMB = re.compile(r'<nav class="crumb"[^>]*>(.*?)</nav>', re.S)
for rel, f in pages.items():
    c = rel.split("/")[0]
    if c not in codes or rel == own[c]:
        continue
    s = f.read_text(encoding="utf-8")
    m = CRUMB.search(s)
    if m:
        hrefs = re.findall(r'<a href="([^"]*)"', m.group(1))
        check(len(hrefs) >= 2 and hrefs[1] == B + own[c], f"{rel}: breadcrumb level 2 is {hrefs[1:2]}, want {B + own[c]}")
        ld = re.search(r'"@type":"BreadcrumbList","itemListElement":(\[.*?\])\}', s)
        if ld:
            items = json.loads(ld.group(1))
            check(len(items) >= 2 and items[1]["item"] == f"{S}/{own[c]}", f"{rel}: JSON-LD breadcrumb level 2 is not /{own[c]}")
    check("English page: full explanation" not in s, f"{rel}: untranslated 'English page: full explanation'")
    slug = rel[len(c) + 1:-1]
    if slug in I18N.pkg(c).SLUGS:
        a = re.search(r'<a hreflang="en-IN" href="' + re.escape(f"{B}{slug}/") + r'">(.*?)</a>', s, re.S)
        check(a and re.search(r'<span lang="en-IN">[^<]*[A-Za-z][^<]*</span>$', a.group(1)), f"{rel}: English-page link without the English name in <span lang=en-IN>")
        if a and c in I18N.EN_PAGE:
            check(a.group(1).startswith(I18N.EN_PAGE[c] + ":"), f"{rel}: English-page link not in the language")

# ---- OP-13: Hindi titles
if "hi" in codes:
    for slug in ("old-vs-new", "income-tax-calculator", "hra-calculator", "in-hand-salary-calculator",
                 "advance-tax-calculator", "senior-citizen-tax-calculator"):
        s = read(f"hi/{slug}/") or ""
        t = (re.search(r"<title>(.*?)</title>", s) or [None, ""])[1]
        check(f"वित्त वर्ष {C.TAX_YEAR}" in t, f"hi/{slug}/: title {t!r} lacks वित्त वर्ष {C.TAX_YEAR}")
    t = (re.search(r"<title>(.*?)</title>", read("hi/income-tax-calculator/") or "") or [None, ""])[1]
    check("आयकर (इनकम टैक्स)" in t, f"hi/income-tax-calculator/: title {t!r} lacks आयकर (इनकम टैक्स)")

for e in errs[:80]:
    print("ERR", e)
print(f"seo multilingual: {len(pages)} pages, {len(codes)} languages, {len(errs)} problems")
sys.exit(1 if errs else 0)
