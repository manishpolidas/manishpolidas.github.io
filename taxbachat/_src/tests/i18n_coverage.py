"""Coverage of every built language, read from the built site (build first):
   python3 taxbachat/_src/tests/i18n_coverage.py [--lang <code>] [--all]
For each language built (tools/i18n built(): enabled in LANGS and ENABLED in its package), one line per page in its
scope (tools/i18n/site.py scope()): the share of its visible text that is in the language (tools/i18n/engine.py
audit(), header, menu and footer included, plus the title and description; text the build left in English is marked
<span lang="en-IN" data-i18n-miss> and counts as untranslated) and whether it was published. Fails when
- a published page is below the language's gate (site.min_coverage(), 0.97 by default),
- a page of its scope is not published (with --all; otherwise it is listed only: the build holds it back by design),
- a text of site.RUNTIME_KEYS (what the shared scripts write) has no entry in the language's table,
- a page loads assets/i18n/<code>/<key>.js that is not there, or the common table is missing.
--all: list every page (default: a summary per language, the lowest five and every page held back)."""
import argparse
import html
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1]
SITE = SRC.parent
sys.path.insert(0, str(SRC))
from tools import i18n  # noqa: E402
from tools.i18n import engine, site  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--lang", action="append", default=[])
ap.add_argument("--all", action="store_true")
a = ap.parse_args()
codes = [c for c in site.codes() if not a.lang or c in a.lang]
bad = [c for c in a.lang if c not in site.codes()]
if bad:
    sys.exit(f"Not a built language: {', '.join(bad)} (built: {', '.join(site.codes())})")

MISS = re.compile(r'<span lang="en-IN" data-i18n-miss>(.*?)</span>', re.S)
fails = []


def page_cov(code, h):
    body = re.search(r"<body>(.*)</body>", h, re.S).group(1)
    nmiss = len(MISS.findall(body))
    _, ok, n, _ = engine.audit(body, site.keep(code), mark=False)
    n += nmiss
    for rx in (r"<title>(.*?)</title>", r'<meta name="description" content="([^"]*)"'):
        m = re.search(rx, h, re.S)
        s = html.unescape(m.group(1)) if m else ""
        if s and any(c.isalpha() for c in s) and not engine.neutral(s, site.keep(code)):
            ok, n = ok + engine.native(s), n + 1
    return 1.0 if not n else ok / n, nmiss


for code in codes:
    gate, rows = site.min_coverage(code), []
    T = site.table(code)
    for k in site.RUNTIME_KEYS:
        if T.tr(k) == k:
            fails.append(f"{code}: no table entry for {k!r} (written by the shared scripts; add it to ui.py)")
    if not (SITE / "assets" / "i18n" / f"{code}.js").is_file():
        fails.append(f"{code}: assets/i18n/{code}.js not built")
    for en_rel in site.scope(code):
        f = SITE / code / en_rel / "index.html"
        if not f.is_file():
            rows.append((en_rel, None, 0, False))
            if a.all:
                fails.append(f"{code}/{en_rel}: not published")
            continue
        h = f.read_text("utf-8")
        cov, nmiss = page_cov(code, h)
        rows.append((en_rel, cov, nmiss, True))
        if cov < gate:
            fails.append(f"{code}/{en_rel}: published at coverage {cov:.3f}, below {gate:.2f}")
        for u in re.findall(r'src="[^"]*?assets/(i18n/[^"?]+)', h):
            if not (SITE / "assets" / u).is_file():
                fails.append(f"{code}/{en_rel}: loads assets/{u}, which is not built")
    pub = [r for r in rows if r[3]]
    low = sorted(pub, key=lambda r: r[1])
    print(f"i18n coverage {code} ({i18n.get(code)['name']}, {getattr(site.pkg(code), 'STATUS', 'draft')}): {len(pub)} of "
          f"{len(rows)} pages published, gate {gate:.2f}" + (f", lowest {low[0][1]:.3f} {code}/{low[0][0]}" if low else ""))
    for en_rel, cov, nmiss, p in (rows if a.all else low[:5] + [r for r in rows if not r[3]]):
        print(f"  {code}/{en_rel:<52} " + (f"{cov:.3f}  {nmiss} left in English" if p else "not published"))
if not codes:
    print("i18n coverage: no built language")
for x in fails:
    print("FAIL " + x)
print(f"i18n coverage: {len(codes)} language(s), {len(fails)} problem(s)")
sys.exit(1 if fails else 0)
