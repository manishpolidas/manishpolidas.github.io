"""What's new page.   python3 taxbachat/_src/tests/whats_new.py   (build first)

- whats-new/index.html is built, with at least one dated section, and its sections run newest first;
- every link in the page body resolves to a built file (or is an https link);
- whats-new/feed.xml parses, has one entry per section, newest first;
- the footer of the home page and the /changes/ page link to it;
- no internal words (round, agent, FIXME, cross-check) in the page text.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "taxbachat"
sys.path.insert(0, str(SITE / "_src"))
import config as C  # noqa: E402

fails = []


def check(ok, msg):
    if not ok:
        fails.append(msg)


def resolve(href):
    """True if a site link points at a built file."""
    if href.startswith(("https://", "mailto:")):
        return True
    path = href.split("#")[0].split("?")[0]
    if not path.startswith(C.BASE):
        return False
    rel = path[len(C.BASE):]
    f = SITE / rel
    return (f / "index.html").exists() if (rel == "" or rel.endswith("/")) else f.exists()


page = SITE / "whats-new" / "index.html"
check(page.exists(), "whats-new/index.html not built")
if page.exists():
    h = page.read_text(encoding="utf-8")
    main = re.search(r"<main.*?</main>", h, re.S).group(0)
    days = re.findall(r'<section class="wn-d" id="d(\d{4}-\d\d-\d\d)">', main)
    check(len(days) >= 3, f"only {len(days)} dated sections")
    check(days == sorted(days, reverse=True), f"sections not newest first: {days}")
    check(len(set(days)) == len(days), "a date appears twice")
    for href in re.findall(r'href="([^"]+)"', main):
        check(resolve(href), f"link does not resolve: {href}")
    text = re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", "", main, flags=re.S))
    text = re.sub(r"Loan recovery agent|Recovery agents?|AI agents?", " ", text, flags=re.I)   # public words, not our build process
    for w in (r"\bround\s*\d", r"\bagents?\b", "FIXME", r"cross-?check"):
        check(not re.search(w, text, re.I), f"internal word in page: {w}")
    check("New calculators" in main and "New tax breaks" in main, "no calculator or break lists")

    feed = SITE / "whats-new" / "feed.xml"
    check(feed.exists(), "whats-new/feed.xml not built")
    if feed.exists():
        ns = {"a": "http://www.w3.org/2005/Atom"}
        es = ET.parse(feed).getroot().findall("a:entry", ns)
        fd = [e.find("a:published", ns).text[:10] for e in es]
        check(fd == days, f"feed entries {fd[:3]}… do not match the page {days[:3]}…")

for rel in ("index.html", "changes/index.html"):
    f = SITE / rel
    check(f.exists() and f'href="{C.BASE}whats-new/"' in f.read_text(encoding="utf-8"), f"{rel} does not link to whats-new/")

for m in fails:
    print("FAIL", m)
print(f"whats_new: {'ok' if not fails else str(len(fails)) + ' failed'}")
sys.exit(1 if fails else 0)
