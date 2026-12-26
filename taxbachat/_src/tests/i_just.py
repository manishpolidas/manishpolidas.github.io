"""The "I just…" page (tools/i_just.py) as built.   python3 taxbachat/_src/tests/i_just.py   (build first)

- every link on the page resolves to a built file (query strings ignored), every #anchor to an id on the page;
- ids are unique; each situation (<section class="ij-s">) has a lower-case hyphenated anchor, a heading, 2 to 4 steps
  and at least two links to pages of this site, and every step has a link;
- the jump list links each situation once, in page order, with plain #anchors (works without JavaScript);
- every Ask link (ask/?q=...) names a curated question in tools/assistant.py;
- the page links the life events planner, what-changed-for-me, which-regime-quiz and the life-events Ask answer;
- the footer of the home page lists i-just/, and the page is in sitemap.xml and llms.txt."""
import html
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "taxbachat"
sys.path.insert(0, str(SITE / "_src"))
import config as C  # noqa: E402
from tools import assistant  # noqa: E402

QS = {x["q"]: x["id"] for x in assistant._QA}
errs = []
page = SITE / "i-just" / "index.html"
if not page.exists():
    sys.exit("i-just/index.html is not built: run build.py first")
s = page.read_text(encoding="utf-8")
main = s[s.find("<main"):s.find("</main>")]

all_ids = re.findall(r'\sid="([^"]+)"', s)
dup = sorted({i for i in all_ids if all_ids.count(i) > 1})
if dup:
    errs.append(f"ids used twice: {dup}")
ids = set(all_ids)


def resolves(u):
    u = html.unescape(u)
    if u.startswith("#"):
        return u[1:] in ids
    if u.startswith(("http://", "https://")):
        return True
    path = unquote(urlsplit(u).path)
    if not path.startswith(C.BASE):
        return False
    f = SITE / path[len(C.BASE):]
    return (f / "index.html").exists() if path.endswith("/") else f.exists()


asked = []
for m in re.finditer(r'\shref="([^"]+)"', s):
    u = html.unescape(m.group(1))
    if not resolves(u):
        errs.append(f"link does not resolve: {u}")
    if urlsplit(u).path == C.BASE + "ask/" and urlsplit(u).query:
        q = parse_qs(urlsplit(u).query).get("q", [""])[0]
        asked.append(QS.get(q))
        if q not in QS:
            errs.append(f"Ask link is not a curated question: {q!r}")

secs = re.findall(r'<section class="ij-s" id="([^"]+)" aria-labelledby="[^"]+"><h2 id="[^"]+">(.*?)</h2>(.*?)</section>',
                  main, re.S)
sits = [x for x in secs if x[0] != "more"]
if len(sits) < 12:
    errs.append(f"only {len(sits)} situations")
for aid, h, inner in sits:
    name = html.unescape(re.sub(r"<[^>]+>", "", h.split('<a class="ij-perm"')[0])).strip()
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", aid):
        errs.append(f"{name}: anchor {aid!r} is not lower-case words joined by hyphens")
    if not name:
        errs.append(f"{aid}: no heading")
    steps = re.findall(r"<li>(.*?)</li>", inner, re.S)
    if not 2 <= len(steps) <= 4:
        errs.append(f"{name}: {len(steps)} steps, want 2 to 4")
    for i, st in enumerate(steps, 1):
        if not re.search(rf'href="{re.escape(C.BASE)}[^"#]', st):
            errs.append(f"{name}: step {i} has no link")
    internal = [h for h in re.findall(r'href="([^"]+)"', inner) if h.startswith(C.BASE)]
    if len(internal) < 2:
        errs.append(f"{name}: {len(internal)} links, want at least 2")

nav = re.search(r'<nav aria-labelledby="ij-list">(.*?)</nav>', main, re.S)
jump = re.findall(r'href="#([^"]+)"', nav.group(1)) if nav else []
if jump != [a for a, _, _ in sits]:
    errs.append(f"jump list {jump} differs from the situations {[a for a, _, _ in sits]}")

for need in ("pro-life-events-plan/", "what-changed-for-me/", "which-regime-quiz/"):
    if f'href="{C.BASE}{need}"' not in main:
        errs.append(f"does not link {need}")
if "life-events" not in asked:
    errs.append("does not link the life-events Ask answer")

home = (SITE / "index.html").read_text(encoding="utf-8")
foot = home[home.find('aria-label="Every page"'):]
if f'href="{C.BASE}i-just/"' not in foot:
    errs.append("footer's Every page list has no i-just/")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sitemaps  # noqa: E402
if f"{C.SITE}/i-just/" not in sitemaps.text(SITE):
    errs.append("not in sitemap.xml")
if f"({C.SITE}/i-just/)" not in (SITE / "llms-full.txt").read_text(encoding="utf-8"):  # the full map (seo-links T3)
    errs.append("not in llms-full.txt")

for e in errs:
    print("FAIL", e)
print(f"i-just: {len(sits)} situations, {len(asked)} Ask links, {len(errs)} problems")
sys.exit(1 if errs else 0)
