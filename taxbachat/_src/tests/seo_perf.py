"""Page-speed rules (seo-perf), on the built site. Build first.

    python3 taxbachat/_src/tests/seo_perf.py

PX1  The rupee sign (U+20B9) is in no web font's unicode-range: it is drawn by the size-adjusted fallback (Fb), so no
     page fetches a latin-ext Barlow file for it, and no page preloads a latin-ext file.
PX2  The looks (skins) are not in the render-blocking site.css: each is assets/skins/<name>.css, and every page that
     links site.css has the head script that writes the saved look's link right after it.
PX7  sw.js precaches no language's common table (assets/i18n/<code>.js); it names each in LANG_TABLES instead.
PX10 The old Hindi-only runtime (assets/hi.js, 2.7 MB) is not published.
"""
import json
import os
import re
import sys

TESTS = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(TESTS)
SITE = os.path.dirname(SRC)
bad = []


def read(rel):
    with open(os.path.join(SITE, rel), encoding="utf-8") as f:
        return f.read()


def ranges(spec):
    out = []
    for part in spec.split(","):
        part = part.strip().upper().replace("U+", "")
        a, _, b = part.partition("-")
        out.append((int(a, 16), int(b or a, 16)))
    return out


# PX1
css = read("assets/site.css")
faces = re.findall(r"@font-face\{([^}]*)\}", css)
for f in faces:
    m = re.search(r"unicode-range:([^;}]+)", f)
    if m and any(a <= 0x20B9 <= b for a, b in ranges(m.group(1))):
        bad.append("site.css: a font face covers ₹ (U+20B9): " + re.search(r"url\(([^)]+)\)", f).group(1))
if not any("local(Arial)" in f and "size-adjust" in f for f in faces):
    bad.append("site.css: the size-adjusted fallback face (Fb) is gone")

# PX2
skins = sorted(n[:-4] for n in os.listdir(os.path.join(SRC, "static/skins")) if n.endswith(".css"))
for k in skins:
    if f":root[data-skin={k}]{{" in css:
        bad.append(f"site.css still carries the {k} look's rules")
    if not os.path.exists(os.path.join(SITE, "assets/skins", k + ".css")):
        bad.append(f"assets/skins/{k}.css is not built")
pages = 0
for root, dirs, files in os.walk(SITE):
    if root == SITE:
        dirs[:] = [d for d in dirs if d not in ("_src", "assets")]
    if "index.html" not in files:
        continue
    h = open(os.path.join(root, "index.html"), encoding="utf-8").read()
    rel = os.path.relpath(root, SITE)
    if "assets/site.css?v=" not in h:
        continue
    pages += 1
    if re.search(r'rel="preload"[^>]*latin-ext', h):
        bad.append(rel + ": preloads a latin-ext font")
    if not re.search(r'assets/site\.css\?v=[0-9a-f]+"><script>var TB_SKINV="[0-9a-f]+";', h):
        bad.append(rel + ": no skin loader right after the site.css link")
    if len(bad) > 40:
        break

# PX7
sw = read("sw.js")
shell = json.loads(re.search(r"var SHELL = (\[[\s\S]*?\]);", sw).group(1))
langs = json.loads(re.search(r"var LANGS = (\[[^\]]*\]);", sw).group(1))
tables = json.loads(re.search(r"var LANG_TABLES = (\{[\s\S]*?\});", sw).group(1))
for u in shell:
    if re.search(r"/assets/i18n/[a-z]{2,3}\.js", u):
        bad.append("sw.js precaches a language table: " + u)
for c in langs:
    if c not in tables:
        bad.append("sw.js LANG_TABLES has no table for " + c)

# PX10
if os.path.exists(os.path.join(SITE, "assets/hi.js")):
    bad.append("assets/hi.js is published")

if bad:
    print("FAIL seo_perf\n  " + "\n  ".join(bad[:60]))
    sys.exit(1)
print(f"seo_perf: ok ({pages} pages: no ₹ in a web font's range, no latin-ext preload, skins out of site.css, "
      f"no language table in the SW shell, assets/hi.js not published)")
