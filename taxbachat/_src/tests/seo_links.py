"""Internal links, crawl hygiene and the agent maps (seo-links).   python3 taxbachat/_src/tests/seo_links.py   (build first)

On the built English site (sitemap-en.xml):
- every indexable page has at least one inbound content link: a link inside the <main> of another built page (the
  header menu and the footer do not count);
- every "income tax on a salary" page (tools/salary_pages.py) has at least SALARY_MIN inbound content links, and the
  salary hub income-tax-on-salary/ is in the menu and the footer;
- the calculators that take a salary and the home page carry the "Tax on a common salary" strip;
- deadline-widget/ is linked from agent/, calculators/, a deadline page and the footer; verification-status/ from
  about/ and the footer;
- a break page links its .md in the head (<link rel="alternate" type="text/markdown">), not in the body;
- a hub's sitemap lastmod is the latest lastmod among the pages its <main> links to (non-hub pages, and hubs below it),
  never the build date (build.py hub_lastmod());
- llms.txt is a short map under LLMS_MAX bytes that links llms-full.txt, which lists every page;
- professional-tax-deduction and hra-exemption have a "By state" section; every mainland state page links a neighbour;
- for/donors/ and topics/giving/ link each other and open with different words.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "taxbachat"
sys.path.insert(0, str(ROOT / "taxbachat" / "_src"))
import config as C  # noqa: E402

SALARY_MIN = 5
LLMS_MAX = 60_000
SALARY_RE = re.compile(r"income-tax-on-[0-9-]+-(?:lakh|crore)-salary/")
HUB_RE = re.compile(r"(?:all|calculators|guides|topics|states)/|(?:calculators|topics|for|states|deadlines)/[a-z0-9-]+/")
errs = []


def err(m):
    errs.append(m)


def page_of(rel):
    return SITE / rel / "index.html"


def main_of(h):
    m = re.search(r"<main\b.*</main>", h, re.S)
    return m.group(0) if m else ""


def rels_in(text):
    out = set()
    for href in re.findall(r'href="([^"#?]*)', text):
        if href.startswith(C.SITE + "/"):
            href = C.BASE + href[len(C.SITE) + 1:]
        if href.startswith(C.BASE):
            out.add(href[len(C.BASE):])
    return out


sm = (SITE / "sitemap-en.xml").read_text(encoding="utf-8")
LAST = {u[len(C.SITE) + 1:]: m for u, m in re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", sm)}
pages = list(LAST)

# Inbound content links, from every built page (any language) to each English page.
inbound = defaultdict(set)
for f in SITE.rglob("index.html"):
    if "_src" in f.parts:
        continue
    src = f.parent.relative_to(SITE).as_posix() + "/"
    src = "" if src == "./" else src
    for r in rels_in(main_of(f.read_text(encoding="utf-8"))):
        if r != src:
            inbound[r].add(src)

for r in pages:
    h = page_of(r).read_text(encoding="utf-8")
    if 'name="robots" content="noindex' in h:
        continue
    if not inbound[r]:
        err(f"{r or 'home'}: no inbound content link (only the menu or footer links it)")

salary = [r for r in pages if SALARY_RE.fullmatch(r)]
if len(salary) < 20:
    err(f"only {len(salary)} salary pages found")
for r in salary:
    if len(inbound[r]) < SALARY_MIN:
        err(f"{r}: {len(inbound[r])} inbound content links, want at least {SALARY_MIN}")

home = page_of("").read_text(encoding="utf-8")
head_menu = home[home.find("<header"):home.find("</header>")]
foot = home[home.find("<footer"):home.find("</footer>")]
for rel, where in (("income-tax-on-salary/", "menu"), ("income-tax-on-salary/", "footer"), ("deadline-widget/", "footer"),
                   ("verification-status/", "footer")):
    if f'href="{C.BASE}{rel}"' not in (head_menu if where == "menu" else foot):
        err(f"{rel} not in the {where}")

for rel in ("", "income-tax-calculator/", "old-vs-new/", "in-hand-salary-calculator/", "income-tax-slab-calculator/"):
    m = main_of(page_of(rel).read_text(encoding="utf-8"))
    n = len([x for x in rels_in(m) if SALARY_RE.fullmatch(x)])
    if "Tax on a common salary" not in m or n < 7 or f'href="{C.BASE}income-tax-on-salary/"' not in m:
        err(f"{rel or 'home'}: no 'Tax on a common salary' strip with the salary pages and the hub ({n} salary links)")

for src, dst in (("agent/", "deadline-widget/"), ("calculators/", "deadline-widget/"), ("deadlines/31-march/", "deadline-widget/"),
                 ("about/", "verification-status/")):
    if dst not in rels_in(main_of(page_of(src).read_text(encoding="utf-8"))):
        err(f"{src} does not link {dst}")

# Break pages: the Markdown file is an alternate in the head, not a link in the body.
nb = 0
for md in SITE.glob("*.md"):
    slug = md.stem
    p = page_of(slug + "/")
    if not p.exists():
        continue
    nb += 1
    h = p.read_text(encoding="utf-8")
    hd = h[:h.find("</head>")]
    if f'<link rel="alternate" type="text/markdown" href="{C.BASE}{slug}.md">' not in hd:
        err(f"{slug}/: no <link rel=alternate type=text/markdown> to {slug}.md in the head")
    if f'href="{C.BASE}{slug}.md"' in h[h.find("<body"):]:
        err(f"{slug}/: links {slug}.md in the body")
if nb < 100:
    err(f"only {nb} break pages with a .md found")

# Hub lastmod: the latest among the pages its <main> links to.
hubs = [r for r in pages if r == "" or HUB_RE.fullmatch(r)]
for r in hubs:
    links = rels_in(main_of(page_of(r).read_text(encoding="utf-8"))) - {r}
    ds = [LAST[x] for x in links if x in LAST and (x not in hubs or (r and x.startswith(r)))]
    if ds and LAST[r] != max(ds):
        err(f"{r or 'home'}: lastmod {LAST[r]}, but the latest page it lists is {max(ds)}")

# llms.txt and llms-full.txt
short = (SITE / "llms.txt").read_bytes()
if len(short) >= LLMS_MAX:
    err(f"llms.txt is {len(short)} bytes; keep it under {LLMS_MAX} (the full map is llms-full.txt)")
if f"]({C.SITE}/llms-full.txt)".encode() not in short:
    err("llms.txt does not link llms-full.txt")
full = (SITE / "llms-full.txt").read_text(encoding="utf-8") if (SITE / "llms-full.txt").exists() else ""
for r in salary + ["states/", "income-tax-on-salary/"]:
    if f"]({C.SITE}/{r})" not in full:
        err(f"llms-full.txt does not list {r}")

# State pages and the breaks they change
for slug in ("professional-tax-deduction", "hra-exemption"):
    m = main_of(page_of(slug + "/").read_text(encoding="utf-8"))
    if 'id="by-state"' not in m or len([x for x in rels_in(m) if x.startswith("states/") and x != "states/"]) < 5:
        err(f"{slug}/: no By state section linking the states")
islands = {"andaman-and-nicobar-islands/", "lakshadweep/"}
for r in pages:
    if r.startswith("states/") and r != "states/" and r[len("states/"):] not in islands:
        m = main_of(page_of(r).read_text(encoding="utf-8"))
        if not any(x.startswith("states/") and x not in ("states/", r) for x in rels_in(m)):
            err(f"{r}: links no neighbouring state")

# for/donors and topics/giving: distinct, and cross-linked
if (SITE / "for/donors/index.html").exists() and (SITE / "topics/giving/index.html").exists():
    a = main_of(page_of("for/donors/").read_text(encoding="utf-8"))
    b = main_of(page_of("topics/giving/").read_text(encoding="utf-8"))
    if "topics/giving/" not in rels_in(a) or "for/donors/" not in rels_in(b):
        err("for/donors/ and topics/giving/ do not link each other")
    pa, pb = re.findall(r'<div class="prose"><p>(.*?)</p>', a), re.findall(r'<div class="prose"><p>(.*?)</p>', b)
    if not pa or not pb or pa[0] == pb[0]:
        err("for/donors/ and topics/giving/ need their own intros")

for e in errs:
    print("ERR", e)
print(f"seo_links: {len(pages)} English pages, {len(salary)} salary pages, {len(hubs)} hubs, {nb} break pages: "
      f"{len(errs)} problems")
sys.exit(1 if errs else 0)
