"""seo-perf PX9: what site.js leaves to assets/site-extra.js stays out of it.   python3 taxbachat/_src/tests/seo_px9.py   (build first)

static/site.js runs on every page; the look/theme picker's actions, the save-refused notice, the "Available offline" note,
the "Install app" button and drawing the share card are in static/site-extra.js, loaded by TB.extra() on first use of
the menu, the look picker or the theme switch, or once the page is idle. Checks:
- static/site.js does not hold the moved code, and static/site-extra.js does;
- the built assets/site.js names site-extra.js once, with the version (md5) of the built assets/site-extra.js;
- sw.js saves site-extra.js with the shell (a page's own save, from its HTML, would miss a script added by a script),
  so the look picker and the offline note work offline;
- the head script still applies a saved theme and look before paint (no move of THEME_JS or the skin stylesheet).
Browser checks of the same: tests/skins.js (picker), tests/offline.js (the offline note), tests/run.js engage (card).
"""
import hashlib
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1]
SITE = SRC.parent

# (what, a pattern that marks it) for each piece that moved
MOVED = [
    ("TB.setSkin saving the look", r'localStorage\.setItem\("tb-skin"'),
    ("TB.setTheme saving the theme", r'localStorage\.setItem\("tb-theme"'),
    ("the save-refused notice", r'n\.id = "tb-notice"'),
    ("the Available offline note", r"Available offline: this page is saved"),
    ("the Install app button", r'b\.textContent = "Install app"'),
    ("drawing the share card", r"CARD\.draw = function"),
    ("the share card dialog", r'm\.id = "eg-modal"'),
]


def main():
    errs = []
    core = (SRC / "static/site.js").read_text("utf-8")
    extra = (SRC / "static/site-extra.js").read_text("utf-8")
    for what, pat in MOVED:
        if re.search(pat, core):
            errs.append(f"static/site.js holds {what} again; it belongs in static/site-extra.js")
        if not re.search(pat, extra):
            errs.append(f"static/site-extra.js no longer holds {what}")
    try:
        built = (SITE / "assets/site.js").read_text("utf-8")
        bx = (SITE / "assets/site-extra.js").read_bytes()
        sw = (SITE / "sw.js").read_text("utf-8")
        head = (SITE / "index.html").read_text("utf-8").split("</head>")[0]
    except OSError as e:
        print(f"FAIL seo_px9: site not built ({e}); run python3 build.py first")
        return 1
    v = hashlib.md5(bx).hexdigest()[:8]
    refs = re.findall(r'"site-extra\.js(\?v=[0-9a-f]+)?"', built)
    if refs != [f"?v={v}"]:
        errs.append(f"assets/site.js must name site-extra.js once with ?v={v}; found {refs}")
    if not re.search(r'"[^"]*assets/site-extra\.js\?v=' + v + '"', sw):
        errs.append("sw.js does not save assets/site-extra.js (current version) with the shell")
    if 'localStorage.getItem("tb-theme")' not in head or 'localStorage.getItem("tb-skin")' not in head or "TB_SKINV" not in head:
        errs.append("the home page <head> no longer applies a saved theme and look before paint")
    print(f"seo_px9: site.js {len(core.encode())} bytes, site-extra.js {len(extra.encode())} bytes (lazy)")
    if errs:
        print("FAIL seo_px9\n  " + "\n  ".join(errs))
        return 1
    print("seo_px9: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
