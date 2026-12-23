"""Shim: the Hindi calculator pages at hi/<slug>/ are built by tools/i18n/hi/pages.py, from PAGE in
tools/i18n/hi/calc/<slug>.py. build.py loads this module for pages(); see tools/i18n/README.md."""
from tools import _hi_ui as H  # noqa: F401  (tools/whats_new.py reads calc_hi.H.SLUGS)
from tools.i18n.hi import EMPTY, PAGES, SHORT  # noqa: F401
from tools.i18n.hi.pages import pages, tools  # noqa: F401
