"""Guide pages link onward.   python3 taxbachat/_src/tests/guide_links.py   (build first)
Every guide's <main> (nav and footer left out) links to at least one calculator or other guide and never to
itself, and each guide without a calculator button shows a "Related tools" line under the lede."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import build  # noqa: E402

SITE = HERE.parent
bad = []
for b in build.BR:
    s = (SITE / b["slug"] / "index.html").read_text(encoding="utf-8")
    m = re.search(r"<main\b.*?</main>", s, re.S)
    main = m.group(0) if m else ""
    hrefs = re.findall(r'href="/taxbachat/([a-z0-9-]+)/', main)
    if b["slug"] in hrefs:
        bad.append(f"{b['slug']}: links to itself")
    if not any(h in build.TOOLBY or h in build.BYSLUG for h in hrefs):
        bad.append(f"{b['slug']}: links to no calculator and no other guide")
    if b["slug"] in build.GUIDE_RELATED:
        rel = re.search(r'<p class="small torel">(.*?)</p>', main)
        got = re.findall(r'href="/taxbachat/([a-z0-9-]+)/', rel.group(1)) if rel else []
        if got != build.GUIDE_RELATED[b["slug"]]:
            bad.append(f"{b['slug']}: Related tools line missing or wrong ({got})")
for x in bad:
    print(x)
print(f"guide_links: {len(build.BR)} guides, {len(bad)} problems")
sys.exit(1 if bad else 0)
