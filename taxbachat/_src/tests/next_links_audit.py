"""Audits the site's onward links.   python3 taxbachat/_src/tests/next_links_audit.py   (build first)

links.py checks that every href's file exists and that same-page #anchors exist; guide_links.py that each guide
links onward and not to itself; next_links.js the "What next" block in a browser. This adds what none of them does:
  1. anchors on other pages: /taxbachat/x/#y needs id="y" on x (links.py only checks that x exists);
  2. onward blocks (a calculator's "What next", a guide's button, "Related tools", GUIDE_NEXT line, "Work out your
     own figure", "Related breaks", "Tax breaks this touches", "Related calculators", "Next steps"): no link to
     the page itself, and the link's words fit where it goes (at least one key word of the label appears in the
     target's title, h1, description or calculator name/blurb);
  3. every calculator in tools.json has at least 2 links in from the <main> of other English pages, leaving out
     pages that list every calculator or a group of them (home, calculators/ hubs, A to Z), the what's-new log and
     the automatic "More calculators like this" cards;
  4. build.GUIDE_CALC / GUIDE_RELATED / GUIDE_NEXT and each tool's next=[...] name pages that are built;
  5. every URL in llms.txt and the sitemaps is built;
  6. page links written into scripts (quoted "slug/" or "/taxbachat/slug/#id" in assets/**/*.js and inline
     <script> data, such as Ask's answer links) go to built pages and ids.
Fine cases are listed with a reason in tests/next_links_audit_ok.json (keys: anchors, labels, orphans, scripts).
Exits 1 on any problem not listed there, or on a listed case that no longer happens (so the list stays short)."""
import html
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "tests"))
import build  # noqa: E402
import sitemaps  # noqa: E402

SITE = HERE.parent
BASE = build.C.BASE  # "/taxbachat/"
OK = json.loads((HERE / "tests" / "next_links_audit_ok.json").read_text(encoding="utf-8"))
for k in ("anchors", "labels", "orphans", "scripts"):
    OK.setdefault(k, {})
    assert all(str(v).strip() for v in OK[k].values()), f"next_links_audit_ok.json: every {k} entry needs a reason"

TOOLS = json.loads((SITE / "tools.json").read_text(encoding="utf-8"))["tools"]
TOOL = {t["slug"]: t for t in TOOLS}

# ---- the built pages -------------------------------------------------------------------------------------------
PAGES = {}  # "slug/" or "hi/slug/" or "" -> html
for f in sorted(SITE.rglob("index.html")):
    if "_src" in f.parts:
        continue
    rel = f.parent.relative_to(SITE).as_posix()
    PAGES["" if rel == "." else rel + "/"] = f.read_text(encoding="utf-8")


def ids(rel, _c={}):
    if rel not in _c:
        _c[rel] = set(re.findall(r'\sid="([^"]+)"', PAGES[rel]))
    return _c[rel]


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", " ", s))


def about(rel, _c={}):
    """What a page says it is: title, h1, meta description, and for a calculator its name and blurb."""
    if rel not in _c:
        s = PAGES[rel]
        bits = [re.search(r"<title>(.*?)</title>", s, re.S), re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S),
                re.search(r'<meta name="description" content="([^"]*)"', s)]
        out = " ".join(text(m.group(1)) for m in bits if m)
        t = TOOL.get(rel.rstrip("/").split("/")[-1])
        if t:
            out += " " + t["name"] + " " + t["blurb"] + " " + " ".join(t.get("keywords") or [])
        _c[rel] = out
    return _c[rel]


def target(href, src):
    """(page rel, anchor) for an internal link, or None for an outside or non-page link."""
    u = html.unescape(href)
    if u.startswith("#"):
        return src, u[1:]
    if u.startswith(("http:", "https:", "mailto:", "tel:", "javascript:", "data:")):
        return None
    p = urlsplit(u)
    path = unquote(p.path)
    if not path.startswith(BASE):
        return None
    rel = path[len(BASE):]
    if rel and not rel.endswith("/"):
        return None  # a file (.md, .json, .js, .css, .svg ...): links.py checks it exists
    return rel, p.fragment


problems = []
used = defaultdict(set)


def flag(kind, key, msg):
    if key in OK[kind]:
        used[kind].add(key)
    else:
        problems.append(msg)


# ---- 1. anchors on other pages -----------------------------------------------------------------------------------
nanchor = 0
for src, s in PAGES.items():
    for m in re.finditer(r'\shref="([^"]+)"', s):
        t = target(m.group(1), src)
        if not t or not t[1] or t[0] == src:
            continue  # same-page anchors: links.py
        nanchor += 1
        rel, frag = t
        if rel not in PAGES:
            problems.append(f"{src or '/'}: {m.group(1)} goes to a page that is not built")
        elif frag not in ids(rel) and not frag.startswith(("q=", "s=")):
            flag("anchors", f"{rel}#{frag}", f"{src or '/'}: {m.group(1)}: no id=\"{frag}\" on {rel}")

# ---- 2. onward blocks: labels and self-links -------------------------------------------------------------------
STOP = set("""a an and are as at be by can do does for from get has have how i if in into is it its it's of on or
our out so than that the their them then there these they this to up was what when where which who whose why will
with you your yours more next now see also any all much many own one two after before about over under not no yes
just than other lets let's work works working figure check checked find here page tool calculator calculators guide
guides break breaks tax taxes taxed taxable income year years 2026 27 2026-27 2025 new old full""".split())


def words(s):
    return [w for w in re.findall(r"[a-z0-9]+", html.unescape(s).lower().replace("’", "'")) if w not in STOP and len(w) > 2]


def stem(w):
    for suf in ("ings", "ing", "ies", "ers", "ed", "es", "er", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= (3 if suf == "s" else 4):
            return w[: -len(suf)]
    return w


def fits(label, rel):
    have = {stem(w) for w in words(about(rel))}
    have |= {w[:5] for w in have if len(w) >= 5}
    keys = [stem(w) for w in words(label)]
    return not keys or any(k in have or (len(k) >= 5 and k[:5] in have) for k in keys)


BLOCKS = [  # (name, regex for the block's html)
    ("What next", r'<p class="nx" id="tnext"[^>]*>.*?</p>'),
    ("guide button", r'<p class="tocalc">.*?</p>'),
    ("guide next line", r'<p class="small tonext">.*?</p>'),
    ("Related tools", r'<p class="small torel">.*?</p>'),
    ("Work out your own figure", r'<p class="small calcs">.*?</p>'),
    ("Related breaks", r'<h2>Related breaks</h2>.*?</(?:div|section|ul)>'),
    ("Tax breaks this touches", r'<section class="sp trel">.*?</section>'),
    ("Related/Next steps", r'<h[23][^>]*>(?:Related calculators|Related tools|Related|Next steps)</h[23]>.*?</(?:section|ul|div)>'),
]
nblock = nlabel = 0
for src, s in PAGES.items():
    for name, rx in BLOCKS:
        for bm in re.finditer(rx, s, re.S):
            nblock += 1
            for am in re.finditer(r'<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>', bm.group(0), re.S):
                t = target(am.group(1), src)
                if not t:
                    continue
                rel = t[0]
                nlabel += 1
                if rel == src:
                    problems.append(f"{src}: {name} links to the page itself ({am.group(1)})")
                    continue
                if rel not in PAGES:
                    continue  # reported by 1 / links.py
                label = text(re.sub(r'<span class="(?:upto|m)[^"]*">.*?</span>', "", am.group(2)))
                label = re.sub(r"\s+", " ", label).strip()
                if name == "guide button":
                    label = re.sub(r"^Work out your\s+", "", label)
                if not fits(label, rel):
                    flag("labels", f"{src}|{am.group(1)}",
                         f"{src}: {name} link \"{label}\" -> {rel} (\"{about(rel)[:90]}\") shares no key word")

# ---- 3. calculators with fewer than 2 links in -------------------------------------------------------------------
# Left out: pages that list every calculator or a whole group of them, the what's-new log, and the language versions
# (hi/, ta/ ...), which repeat an English page's links.
HUBS = {"", "a-to-z/", "guides/", "tools/", "sitemap/", "search/", "my/", "whats-new/"}
inbound = defaultdict(set)
for src, s in PAGES.items():
    if src in HUBS or src.startswith("calculators/") or re.match(r"[a-z]{2}/", src):
        continue
    m = re.search(r"<main\b.*?</main>", s, re.S)
    main = re.sub(r'<section class="sp tnear">.*?</section>', "", m.group(0) if m else "", flags=re.S)
    for h in re.findall(r'href="' + re.escape(BASE) + r'([a-z0-9-]+)/', main):
        if h in TOOL and h != src.rstrip("/").split("/")[-1]:
            inbound[h].add(src)
for t in TOOLS:
    srcs = {x for x in inbound[t["slug"]] if x.rstrip("/").split("/")[-1] != t["slug"]}
    if len(srcs) < 2:
        flag("orphans", t["slug"], f"orphan: {t['slug']} has {len(srcs)} link(s) in from other pages' content "
                                   f"({', '.join(sorted(srcs)) or 'none'})")

# ---- 4. build tables name built pages ----------------------------------------------------------------------------
def built(path, who):
    rel, _, frag = path.partition("#")
    if rel not in PAGES:
        problems.append(f"{who}: {path} is not built")
    elif frag and frag not in ids(rel):
        flag("anchors", f"{rel}#{frag}", f"{who}: {path}: no id=\"{frag}\" on {rel}")


for g, (t, _) in build.GUIDE_CALC.items():
    built(g + "/", "GUIDE_CALC key")
    built(t + "/", f"GUIDE_CALC[{g}]")
for g, ts in build.GUIDE_RELATED.items():
    built(g + "/", "GUIDE_RELATED key")
    for t in ts:
        built(t + "/", f"GUIDE_RELATED[{g}]")
for g, (p, _) in build.GUIDE_NEXT.items():
    built(g + "/", "GUIDE_NEXT key")
    built(p, f"GUIDE_NEXT[{g}]")
for t in build.TOOLS:
    for slug, *_ in t.get("next") or []:
        built(slug + "/", f"{t['slug']} next")

# ---- 5. llms.txt and sitemaps ------------------------------------------------------------------------------------
SITEURL = build.C.SITE.rstrip("/") + "/"
urls = [(f, u) for f in ("llms.txt", "llms-full.txt")  # llms-full.txt: the full map (seo-links T3)
        for u in re.findall(r"\]\((https?://[^)\s]+)\)", (SITE / f).read_text(encoding="utf-8"))]
urls += [("sitemap", u) for u in re.findall(r"<loc>(.*?)</loc>", sitemaps.text(SITE))]
for where, u in urls:
    if not u.startswith(SITEURL):
        problems.append(f"{where}: {u} is not on this site")
        continue
    rel = unquote(urlsplit(u).path)[len(BASE):]
    f = SITE / rel / "index.html" if (not rel or rel.endswith("/")) else SITE / rel
    if not f.exists():
        problems.append(f"{where}: {u} is not built")

# ---- 6. page links inside scripts --------------------------------------------------------------------------------
LIT = r"""["'`]((?:/taxbachat/)?[a-z0-9]+(?:-[a-z0-9]+)*/(?:#[A-Za-z0-9_-]+)?)["'`]"""
nlit = 0
scripts = [(f.relative_to(SITE).as_posix(), f.read_text(encoding="utf-8", errors="replace"))
           for f in sorted((SITE / "assets").rglob("*.js"))]
scripts += [(rel or "/", "\n".join(re.findall(r"<script\b[^>]*>(.*?)</script>", s, re.S))) for rel, s in PAGES.items()]
seen = set()
for where, js in scripts:
    for m in re.finditer(LIT, js):
        lit = m.group(1)
        rel, _, frag = (lit[len(BASE):] if lit.startswith(BASE) else lit).partition("#")
        if rel.startswith(("assets/", "t/", "vendor/")) or (where, lit) in seen:
            continue
        seen.add((where, lit))
        nlit += 1
        if rel not in PAGES:
            flag("scripts", f"{where}|{lit}", f"{where}: script links to {lit}, which is not built")
        elif frag and frag not in ids(rel):
            flag("anchors", f"{rel}#{frag}", f"{where}: script links to {lit}: no id=\"{frag}\" on {rel}")

for k in ("anchors", "labels", "orphans", "scripts"):
    for key in sorted(set(OK[k]) - used[k]):
        problems.append(f"next_links_audit_ok.json {k}: {key} no longer happens; take it off the list")

for p in problems:
    print(p)
print(f"next_links_audit: {len(PAGES)} pages, {nanchor} links to other pages' anchors, {nblock} onward blocks with "
      f"{nlabel} links, {len(TOOLS)} calculators, {len(urls)} llms.txt/sitemap URLs, "
      f"{nlit} page links in scripts; {len(problems)} problems")
sys.exit(1 if problems else 0)
