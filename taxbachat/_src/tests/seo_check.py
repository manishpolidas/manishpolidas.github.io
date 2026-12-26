"""SEO checks on the built site.   python3 taxbachat/_src/tests/seo_check.py   (build first)

JSON-LD parses; FAQ answers in it equal the visible answers as shown today (less seo.GENERIC_ANSWERS), India time (read here with a separate regex pass, not the
builder's parser); one FAQPage per page; titles at most 60 characters and unique; descriptions 70 to 160;
canonical and og tags agree with title and description; sitemap lists every page with a lastmod.
"""
import datetime
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "taxbachat"
sys.path.insert(0, str(ROOT / "taxbachat" / "_src"))
import config as C  # noqa: E402
import seo  # noqa: E402  (GENERIC_ANSWERS: answers left out of the FAQPage markup on purpose)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sitemaps  # noqa: E402


def text(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s)).split())


TODAY = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=330)).date().isoformat()
DATED = re.compile(r'<(span|p|b|em|i|small|strong)\b([^>]*\bdata-(?:until|from)="[^"]*"[^>]*)>(.*?)</\1>', re.S)


def as_shown(s, today=TODAY):
    """Dated text as site.js dated() leaves it on `today` (India time): [data-until] gone after its day, [data-from]
    absent before its day. The FAQPage markup carries the text shown on the build date."""
    def keep(m):
        a = dict(re.findall(r'(data-until|data-from)="([^"]*)"', m.group(2)))
        u, f = a.get("data-until"), a.get("data-from")
        return "" if (u and today > u) or (f and today < f) else m.group(0)
    return DATED.sub(keep, s)


def visible_faq(s):
    s = as_shown(s)
    out = []
    for blk in re.findall(r'<div class="[^"]*\bfaq\b[^"]*">(.*?)</div>', s, re.S):
        out += [(text(q), text(a)) for q, a in re.findall(r"<details><summary>(.*?)</summary>(.*?)</details>", blk, re.S)]
    for blk in re.findall(r'<dl class="qa">(.*?)</dl>', s, re.S):
        out += [(text(q), text(a)) for q, a in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", blk, re.S)]
    seen, res = set(), []
    for q, a in out:
        if q and a and q not in seen:
            seen.add(q)
            res.append((q, a))
    return res


def check():
    errs, titles = [], {}
    smap = sitemaps.text(SITE)  # the index and one sitemap per language
    locs = dict(re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", smap))
    pages = [f for f in sorted(SITE.rglob("index.html")) if "_src" not in f.parts]
    for f in pages:
        rel = f.relative_to(SITE).parent.as_posix()
        rel = "" if rel == "." else rel + "/"
        url = C.SITE + "/" + rel
        s = f.read_text(encoding="utf-8")
        w = rel or "home"
        t = html.unescape(re.search(r"<title>(.*?)</title>", s).group(1))
        d = html.unescape(re.search(r'<meta name="description" content="(.*?)">', s).group(1))
        if len(t) > 60:
            errs.append(f"{w}: title is {len(t)} characters")
        if not 70 <= len(d) <= 160:
            errs.append(f"{w}: description is {len(d)} characters")
        noindex = re.search(r'<meta name="robots" content="[^"]*noindex', s)   # offline fallbacks are never search results
        if t in titles and not noindex:
            errs.append(f"{w}: title repeats {titles[t]}")
        if not noindex:
            titles[t] = w
        for prop, want in (("og:title", t), ("og:description", d), ("og:url", url)):
            m = re.search(rf'<meta property="{prop}" content="(.*?)">', s)
            if not m or html.unescape(m.group(1)) != want:
                errs.append(f"{w}: {prop} differs from the page")
        if f'<link rel="canonical" href="{url}">' not in s:
            errs.append(f"{w}: canonical is not {url}")
        if not rel.startswith("embed/") and not rel.startswith("offline/") and not re.fullmatch(r"\d{4}-\d\d-\d\d", locs.get(url, "")):
            errs.append(f"{w}: not in the sitemap with a lastmod")
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        nodes = []
        for b in blocks:
            try:
                j = json.loads(b.replace("<\\/", "</"))
            except ValueError as e:
                errs.append(f"{w}: JSON-LD does not parse ({e})")
                continue
            nodes += j["@graph"] if "@graph" in j else [j]
        kinds = [n.get("@type") for n in nodes]
        if kinds.count("FAQPage") > 1:
            errs.append(f"{w}: more than one FAQPage")
        shown = [x for x in visible_faq(s) if x[1] not in seo.GENERIC_ANSWERS]  # template answers stay off the markup
        faq = [n for n in nodes if n.get("@type") == "FAQPage"]
        got = [(q["name"], q["acceptedAnswer"]["text"]) for n in faq for q in n["mainEntity"]]
        if got != shown:
            errs.append(f"{w}: FAQ markup {len(got)} vs visible {len(shown)} or the text differs")
        if 'data-tool="' in s and "WebApplication" not in kinds:
            errs.append(f"{w}: tool page without WebApplication")
        for n in nodes:
            if n.get("@type") == "WebApplication" and not (
                    n.get("applicationCategory") == "FinanceApplication" and n["offers"]["price"] == "0"
                    and n["offers"]["priceCurrency"] == "INR" and n.get("isAccessibleForFree") is True
                    and n.get("operatingSystem") == "Any"):
                errs.append(f"{w}: WebApplication fields")
            if n.get("@type") == "Article" and not re.fullmatch(r"\d{4}-\d\d-\d\d", n.get("dateModified", "")):
                errs.append(f"{w}: Article without dateModified")
        if '<nav class="crumb"' in s and "BreadcrumbList" not in kinds:
            errs.append(f"{w}: breadcrumb without BreadcrumbList")
        if (re.search(r'<h1[^>]*>', s) and 'id="questions"' in s and "Article" not in kinds):
            errs.append(f"{w}: break page without Article")
    for u in locs:
        rel = u[len(C.SITE) + 1:]
        if not (SITE / rel / "index.html").exists():
            errs.append(f"sitemap lists {u}, which is not built")
    robots = ROOT / "robots.txt"
    if not robots.exists() or f"Sitemap: {C.SITE}/sitemap.xml" not in robots.read_text():
        errs.append("robots.txt at the site root must point to the sitemap")
    return errs, len(pages)


if __name__ == "__main__":
    errs, n = check()
    for e in errs[:60]:
        print("ERR", e)
    print(f"{n} pages checked for SEO, {len(errs)} problems")
    sys.exit(1 if errs else 0)
