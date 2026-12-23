"""Test language xx (left to right), for tests/i18n_build.py only (TB_I18N_TEST=1); see tests/i18n_build.py."""
from tools import i18n
from tools.i18n import engine
from tools.i18n import hi as H

ENABLED = True
STATUS = "draft"
LANG = i18n.get("xx")
SLUGS = ["old-vs-new", "hra-calculator"]
PAGES = {s: H.PAGES[s] for s in SLUGS}
EMPTY, CHROME = H.EMPTY, H.CHROME
# Any other text with a Latin letter (not JSON) becomes Greek, so it counts as translated.
CATCH = [(r"^(?![\[{])[\s\S]*[A-Za-z][\s\S]*$", "Ξέστ")]
TABLE = engine.Table(e_parts=[H.TABLE.E], w_parts=[H.TABLE.W], p_parts=[H.TABLE.P, CATCH])
