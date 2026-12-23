"""Shim: the Hindi table now lives in tools/i18n/hi (words.py, ui.py, runtime.py, calc/<slug>.py), merged by
tools/i18n/engine.py. This module re-exports it for build.py and older callers; see tools/i18n/README.md."""
from tools.i18n.engine import ATTR, RUN, SEG  # noqa: F401
from tools.i18n.hi import (E, LANG_NAME, P, SLUGS, TABLE, W, add_season, alts, hi_date, switch_en,  # noqa: F401
                           table_json, tr, tr_html)
from tools.i18n.hi.words import MONTHS_HI, STATES  # noqa: F401
from tools.i18n.rx import A, D, MONTHS  # noqa: F401
