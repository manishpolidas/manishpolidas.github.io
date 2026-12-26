"""The about page as the site's trust page (E-E-A-T).   python3 taxbachat/_src/tests/seo_eeat.py   (build first)

- about/ has a section with id="corrections" that links the GitHub issues page, and links what we are still checking,
  what's new and privacy from <main>; it says the site is not the Income Tax Department, information not advice,
  no advertising, no tracking, no affiliate income; it has at least ABOUT_MIN words in <main>; it names no email
  address (the owner adds a contact by hand: see the TODO in build.py build_about()).
- the Organization's correctionsPolicy is the #corrections section of the about page (seo.CORRECTIONS_URL).
- the English home page links about/ from <main>, and every built page with a footer links about/ from it.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "taxbachat"
sys.path.insert(0, str(ROOT / "taxbachat" / "_src"))
import config as C  # noqa: E402
import seo  # noqa: E402

ABOUT_MIN = 600
errs = []


def main_of(h):
    m = re.search(r"<main\b.*?</main>", h, re.S)
    return m.group(0) if m else ""


about = (SITE / "about" / "index.html").read_text(encoding="utf-8")
m = main_of(about)
text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)\b.*?</\1>", " ", m, flags=re.S)))
if len(text.split()) < ABOUT_MIN:
    errs.append(f"about/: {len(text.split())} words in <main>, under {ABOUT_MIN}")
sec = re.search(r'<section id="corrections">.*?</section>', m, re.S)
if not sec:
    errs.append('about/: no <section id="corrections">')
elif "github.com/manishpolidas/manishpolidas.github.io/issues" not in sec.group(0):
    errs.append("about/#corrections does not link the GitHub issues page")
for rel in ("verification-status/", "whats-new/", "privacy/"):
    if f'href="{C.BASE}{rel}"' not in m:
        errs.append(f"about/ does not link {rel} from <main>")
for phrase in ("not the Income Tax Department", "not tax advice", "No advertising", "no affiliate income",
               "No analytics and no tracking"):
    if phrase not in text:
        errs.append(f"about/ does not say “{phrase}”")
if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text):
    errs.append("about/ names an email address: the owner adds a contact by hand")
if seo.ORG.get("correctionsPolicy") != seo.ABOUT_URL + "#corrections":
    errs.append("seo.ORG correctionsPolicy is not about/#corrections")

if f'href="{C.BASE}about/"' not in main_of((SITE / "index.html").read_text(encoding="utf-8")):
    errs.append("home: <main> does not link about/")
n = 0
for p in SITE.rglob("index.html"):
    if "_src" in p.parts:
        continue
    h = p.read_text(encoding="utf-8")
    f = re.search(r"<footer\b.*?</footer>", h, re.S)
    if not f:
        continue
    n += 1
    if f'href="{C.BASE}about/"' not in f.group(0):
        errs.append(f"{p.relative_to(SITE)}: footer does not link about/")

for e in errs[:40]:
    print("FAIL", e)
print(f"seo_eeat: about page, home link and {n} footers checked, {len(errs)} problems")
sys.exit(1 if errs else 0)
