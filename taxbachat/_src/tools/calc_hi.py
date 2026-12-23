"""Shim: the Hindi calculator pages at hi/<slug>/ are built by tools/i18n/site.py (from PAGE in
tools/i18n/hi/calc/<slug>.py) when build.py builds their English page; see tools/i18n/README.md. This module has no
pages() any more; tools/whats_new.py and tools/languages.py read SLUGS and PAGES through it."""
from tools import _hi_ui as H  # noqa: F401  (tools/whats_new.py reads calc_hi.H.SLUGS)
from tools.i18n.hi import EMPTY, PAGES, SHORT  # noqa: F401


def tools(ui):  # build.py's load_tools() asks every tools/*.py for its calculators
    return []
