"""Checks every link and in-page anchor in the built site.   python3 taxbachat/_src/tests/links.py
Build first. Prints broken links and the outside sites linked to; exits 1 if anything is broken."""
import html
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "taxbachat"
bad, pages, links, hosts = [], 0, 0, set()
for f in sorted(SITE.rglob("*.html")):
    if "_src" in f.parts:
        continue
    pages += 1
    s = f.read_text(encoding="utf-8")
    ids = set(re.findall(r'\sid="([^"]+)"', s))
    seen = set()  # a field that shares an id with the menu or the result panel reads and writes the wrong element
    for i in re.findall(r'<[a-z][^>]*?\sid="([^"]+)"', re.sub(r"<script.*?</script>", "", s, flags=re.S)):
        if i in seen:
            bad.append((f.relative_to(ROOT).as_posix(), "duplicate id " + i))
        seen.add(i)
    for m in re.finditer(r'\s(?:href|src)="([^"]+)"', s):
        u = html.unescape(m.group(1))
        links += 1
        if u.startswith("#"):
            if u[1:] and u[1:] not in ids:
                bad.append((f.relative_to(ROOT).as_posix(), u))
            continue
        if u.startswith(("http://", "https://", "mailto:", "tel:")):
            hosts.add(urlsplit(u).netloc)
            continue
        path = unquote(urlsplit(u).path)
        if not path.startswith("/taxbachat/"):
            bad.append((f.relative_to(ROOT).as_posix(), u))
            continue
        t = ROOT / path.lstrip("/")
        if path.endswith("/"):
            t = t / "index.html"
        if not t.exists():
            bad.append((f.relative_to(ROOT).as_posix(), u))
print(f"{pages} pages, {links} links checked")
print("outside sites:", ", ".join(sorted(hosts)))
for b in bad[:40]:
    print("BROKEN", *b)
print(len(bad), "broken")
sys.exit(1 if bad else 0)
