"""More SEO checks on the built site, beside seo_check.py.   python3 taxbachat/_src/tests/seo_new.py   (build first)

Every built page, the new calculators, checklist and break pages included:
- <title> of 15 to 60 characters and <meta name="description"> present once each; no two pages share a description;
  title and description differ; no "None", "{", "?,", a double-escaped entity or empty bits left from a template.
- no description is cut mid-sentence with "…": give a long break `line` a `meta` in data/*.py, and any other page a
  `desc` of 70 to 160 characters where it is built (tools/*.py, or build.py for topics and states).
- canonical present once, absolute, under the site, ending in "/".
- og:title, og:description, og:url, og:type present once each.
- hreflang: codes are LANGS tags (tools/i18n), each alternate URL is built, each page lists itself, an x-default is given, and every page it names
  lists it back under the same code (English and Hindi calculator pairs, the language guides).
- JSON-LD: parses; every node has a known @type; BreadcrumbList items run 1..n with absolute built URLs and the last
  one is this page; Article and WebApplication url equal the canonical; WebApplication only on pages with a calculator (inputs in <main>); FAQPage
  has questions; at most one of each of Article, WebApplication and BreadcrumbList.
- sitemap.xml (an index of sitemap-<code>.xml, one per language): no URL twice, every URL built, every page in it
  (embed/ and offline/ excepted).
- llms.txt (short map) and llms-full.txt (full map): every link resolves to a built file; no URL twice in either; every
  break, calculator and listed page is linked from llms-full.txt. (Size and the link to llms-full.txt: tests/seo_links.py.)
- (R62) every JSON-LD block declares "@context": "https://schema.org".
- (R62) every URL is in exactly one sitemap file: sitemap-<code>.xml for a page under a built language's folder (hi/...),
  sitemap-en.xml for the rest (as build.py build_sitemap()); a noindex page is in none.
- (R62) no thin pages: an indexed page needs THIN_MIN words of text in <main> (scripts, styles and form controls left
  out), or an entry with a reason in tests/seo_thin_ok.json (an app page that draws its content in the browser, a hub
  of links). An entry that is no longer thin is listed as a note, not an error.
"""
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "taxbachat"
sys.path.insert(0, str(ROOT / "taxbachat" / "_src"))
import config as C  # noqa: E402
import validate  # noqa: E402
from tools import i18n  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sitemaps  # noqa: E402

BREAK_SLUGS = {b["slug"] for _, b in validate.load(validate.BREAK_MODULES)}

KNOWN = {"WebSite", "Organization", "Article", "WebApplication", "BreadcrumbList", "FAQPage", "ListItem", "Question",
         "Answer", "Offer", "WebPage", "CollectionPage", "ItemList", "HowTo", "HowToStep", "Dataset", "DataDownload",
         "DefinedTermSet", "DefinedTerm"}
SKIP_LISTS = ("embed/", "offline/")
THIN_MIN = 120  # words of main text (R62)
THIN_OK = json.loads((Path(__file__).resolve().parent / "seo_thin_ok.json").read_text(encoding="utf-8"))
NOTES = []


def main_words(s):
    """Words of text in <main>, without scripts, styles, templates and form controls."""
    a, b = s.find("<main"), s.find("</main>")
    m = s[a:b] if a >= 0 else ""
    m = re.sub(r"<(script|style|template|noscript)\b.*?</\1>", " ", m, flags=re.S)
    m = re.sub(r"<(input|select|textarea|button)\b[^>]*>", " ", m)
    return len(re.findall(r"\w+", html.unescape(re.sub(r"<[^>]+>", " ", m))))


def built(url):
    """The file a site URL is served from, or None if it is not under the site."""
    if not url.startswith(C.SITE + "/"):
        return None
    rel = url[len(C.SITE) + 1:].split("#")[0]
    p = SITE / rel
    return p / "index.html" if (rel == "" or rel.endswith("/")) else p


def metas(s, attr, name):
    return [html.unescape(m) for m in re.findall(rf'<meta {attr}="{re.escape(name)}" content="(.*?)">', s)]


def walk(n):
    if isinstance(n, dict):
        yield n
        for v in n.values():
            yield from walk(v)
    elif isinstance(n, list):
        for v in n:
            yield from walk(v)


def check():
    errs = []
    pages = {}
    for f in sorted(SITE.rglob("index.html")):
        if "_src" in f.parts:
            continue
        rel = f.relative_to(SITE).parent.as_posix()
        rel = "" if rel == "." else rel + "/"
        pages[C.SITE + "/" + rel] = f.read_text(encoding="utf-8")

    descs, alts = {}, {}
    for url, s in pages.items():
        w = url[len(C.SITE) + 1:] or "home"
        head = s.split("</head>", 1)[0]
        ts = re.findall(r"<title>(.*?)</title>", head, re.S)
        ds = metas(head, "name", "description")
        if len(ts) != 1 or len(ds) != 1:
            errs.append(f"{w}: {len(ts)} <title> and {len(ds)} descriptions")
            continue
        t, d = html.unescape(ts[0]), ds[0]
        if len(t) < 15:
            errs.append(f"{w}: title is only {len(t)} characters")
        if t.strip() == d.strip():
            errs.append(f"{w}: description is the title")
        for label, v in (("title", t), ("description", d)):
            if re.search(r"\bNone\b|\{|\}|\s[,.]|^\s|\s$|  |\?,|,,|\.\.(?!\.)|&[a-z#0-9]+;", v):
                errs.append(f"{w}: {label} looks unfinished: {v!r}")
        if not re.search(r'<meta name="robots" content="[^"]*noindex', head):   # a noindex page (offline fallbacks) is never a search result
            descs.setdefault(d, []).append(w)
        if d.rstrip().endswith("…"):
            fix = ("add a meta of 70 to 160 characters to the break" if w.rstrip("/") in BREAK_SLUGS else
                   "give the page a desc of 70 to 160 characters at its source in tools/*.py or build.py")
            errs.append(f"{w}: description is cut mid-sentence ({fix}): {d!r}")

        cans = re.findall(r'<link rel="canonical" href="(.*?)">', head)
        if len(cans) != 1 or not cans[0].startswith(C.SITE + "/") or not cans[0].endswith("/"):
            errs.append(f"{w}: canonical {cans}")
        for p in ("og:title", "og:description", "og:url", "og:type"):
            if len(metas(head, "property", p)) != 1:
                errs.append(f"{w}: {p} appears {len(metas(head, 'property', p))} times")

        a = re.findall(r'<link rel="alternate" hreflang="(.*?)" href="(.*?)">', head)
        if a:
            alts[url] = dict(a)
            if len(alts[url]) != len(a):
                errs.append(f"{w}: an hreflang code appears twice")
            if url not in alts[url].values():
                errs.append(f"{w}: hreflang links do not include the page itself")
            if "x-default" not in alts[url]:
                errs.append(f"{w}: hreflang without x-default")
            for code, u in a:
                if code != "x-default" and code not in i18n.BY_TAG:  # BCP 47 tags from tools/i18n LANGS
                    errs.append(f"{w}: hreflang code {code!r}")
                if u not in pages:
                    errs.append(f"{w}: hreflang {code} points to {u}, which is not built")

        nodes = []
        for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try:
                top = json.loads(b.replace("<\\/", "</"))
                nodes += list(walk(top))
                if not isinstance(top, dict) or top.get("@context") != "https://schema.org":
                    errs.append(f"{w}: JSON-LD block without @context https://schema.org")
            except ValueError as e:
                errs.append(f"{w}: JSON-LD does not parse ({e})")

        if "noindex" not in head:  # thin pages (R62)
            n = main_words(s)
            key = url[len(C.SITE) + 1:] or "/"
            if n < THIN_MIN and key not in THIN_OK:
                errs.append(f"{w}: thin page, {n} words of text in <main> (at least {THIN_MIN}, or list it with a reason in tests/seo_thin_ok.json)")
            elif n >= THIN_MIN and key in THIN_OK:
                NOTES.append(f"{key} has {n} words now: its entry in tests/seo_thin_ok.json can go")
        typed = [n for n in nodes if "@type" in n]
        kinds = Counter(n["@type"] for n in typed)
        for k in kinds:
            if k not in KNOWN:
                errs.append(f"{w}: JSON-LD @type {k!r} is not one this site uses")
        for k in ("Article", "WebApplication", "BreadcrumbList"):
            if kinds[k] > 1:
                errs.append(f"{w}: {kinds[k]} {k} nodes")
        main = s[s.find("<main"):s.find("</main>")]
        if kinds["WebApplication"] and 'data-tool="' not in s and "<input" not in main and "<select" not in main:
            errs.append(f"{w}: WebApplication on a page without a calculator")
        for n in typed:
            if n["@type"] in ("Article", "WebApplication") and n.get("url") != url:
                errs.append(f"{w}: {n['@type']} url {n.get('url')} is not the page")
            if n["@type"] == "Article" and not n.get("headline"):
                errs.append(f"{w}: Article without headline")
            if n["@type"] == "FAQPage" and not n.get("mainEntity"):
                errs.append(f"{w}: FAQPage without questions")
            if n["@type"] == "BreadcrumbList":
                items = n.get("itemListElement", [])
                if [i.get("position") for i in items] != list(range(1, len(items) + 1)):
                    errs.append(f"{w}: breadcrumb positions are not 1..{len(items)}")
                for i in items:
                    it = i.get("item")
                    it = it.get("@id") if isinstance(it, dict) else it
                    if it is not None and it not in pages:
                        errs.append(f"{w}: breadcrumb item {it} is not a built page")
                    if not i.get("name"):
                        errs.append(f"{w}: breadcrumb item without a name")
                last = items[-1].get("item") if items else None
                last = last.get("@id") if isinstance(last, dict) else last
                if items and last not in (None, url):
                    errs.append(f"{w}: last breadcrumb is {last}, not the page")

    for d, ws in descs.items():
        if len(ws) > 1:
            errs.append(f"description shared by {', '.join(ws)}: {d[:70]}")

    for url, a in alts.items():
        w = url[len(C.SITE) + 1:] or "home"
        mine = [c for c, u in a.items() if u == url and c != "x-default"]
        for code, u in a.items():
            if code == "x-default" or u == url or u not in pages:
                continue
            back = alts.get(u)
            if not back:
                errs.append(f"{w}: hreflang {code} -> {u[len(C.SITE) + 1:]}, which has no hreflang links back")
            elif not any(back.get(c) == url for c in mine):
                errs.append(f"{w}: {u[len(C.SITE) + 1:]} does not link back with hreflang {mine}")
            elif back.get("x-default") != a.get("x-default"):
                errs.append(f"{w}: x-default differs from {u[len(C.SITE) + 1:]}")

    in_file = {}
    for f in sitemaps.files(SITE):
        if not f.exists():
            errs.append(f"sitemap.xml names {f.name}, which is not built")
            continue
        for u in re.findall(r"<loc>(.*?)</loc>", f.read_text(encoding="utf-8")):
            in_file.setdefault(u, []).append(f.name)
    tag_code = {l["tag"]: l["code"] for l in i18n.LANGS}
    files = {f.name for f in sitemaps.files(SITE)}
    for url, s in pages.items():  # exactly one sitemap, the page's language's; noindex pages in none (R62)
        w = url[len(C.SITE) + 1:] or "home"
        got = in_file.get(url, [])
        if "noindex" in s.split("</head>", 1)[0]:
            if got:
                errs.append(f"{w}: noindex page is in {', '.join(got)}")
            continue
        seg = url[len(C.SITE) + 1:].split("/", 1)[0]  # hi/... -> sitemap-hi.xml once that language is built
        want = f"sitemap-{seg}.xml" if seg in tag_code.values() and f"sitemap-{seg}.xml" in files else "sitemap-en.xml"
        if len(got) > 1:
            errs.append(f"{w}: in {len(got)} sitemaps ({', '.join(got)})")
        elif got and got[0] not in (want, "sitemap.xml"):  # sitemap.xml: a single plain urlset, no languages
            errs.append(f"{w}: in {got[0]}, expected {want}")
    smap = sitemaps.text(SITE)
    locs = re.findall(r"<loc>(.*?)</loc>", smap)
    for u, n in Counter(locs).items():
        if n > 1:
            errs.append(f"sitemap lists {u} {n} times")
    for u in locs:
        f = built(u)
        if f is None or not f.exists():
            errs.append(f"sitemap: {u} is not built (404)")
    for url in pages:
        rel = url[len(C.SITE) + 1:]
        if url not in locs and not rel.startswith(SKIP_LISTS):
            errs.append(f"{rel or 'home'}: not in sitemap.xml")

    # llms.txt is the short map and llms-full.txt the full one (seo-links T3): both resolve; the full one lists every page.
    for name in ("llms.txt", "llms-full.txt"):
        links = re.findall(r"\]\((https?://[^)\s]+)\)", (SITE / name).read_text(encoding="utf-8"))
        for u, n in Counter(links).items():
            if n > 1:
                errs.append(f"{name} links {u} {n} times")
        for u in links:
            f = built(u)
            if f is None or not f.exists():
                errs.append(f"{name}: {u} is not built (404)")
    linked = set(links)
    for url in pages:
        rel = url[len(C.SITE) + 1:]
        if rel.startswith(SKIP_LISTS) or rel == "":
            continue
        if url not in linked and C.SITE + "/" + rel.rstrip("/") + ".md" not in linked:
            errs.append(f"{rel}: not linked from llms-full.txt")
    return errs, len(pages)


if __name__ == "__main__":
    errs, n = check()
    # ---- BEGIN seo-titles: titles, descriptions, H1s and FAQ questions (tests/seo_titles.py)
    import seo_titles  # noqa: E402
    errs += seo_titles.check()
    NOTES.extend(seo_titles.WARN[:5] + ([f"... and {len(seo_titles.WARN) - 5} more seo_titles warnings"] if len(seo_titles.WARN) > 5 else []))
    # ---- END seo-titles
    for e in errs[:80]:
        print("ERR", e)
    for e in NOTES:
        print("NOTE", e)
    if len(errs) > 80:
        print(f"... and {len(errs) - 80} more")
    print(f"{n} pages checked (titles, descriptions, hreflang, JSON-LD, sitemap, llms.txt, thin pages), {len(errs)} problems")
    sys.exit(1 if errs else 0)
