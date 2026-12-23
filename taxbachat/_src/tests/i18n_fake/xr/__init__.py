"""Test language xr (right to left), for tests/i18n_build.py only (TB_I18N_TEST=1); see tests/i18n_build.py."""
from tools import i18n
from tools.i18n import engine
from tools.i18n import hi as H
from tools.i18n.hi import runtime, ui, words

ENABLED = True
STATUS = "draft"
LANG = i18n.get("xr")
SLUGS = ["hra-calculator", "gratuity-calculator"]
PAGES = {"hra-calculator": H.PAGES["hra-calculator"],
         "gratuity-calculator": dict(  # left in English on purpose: this page must stay below 0.97
             name="Gratuity calculator", title="Gratuity calculator test page | TaxBachat",
             desc="A test page left in English, so that its coverage is below the minimum and it is not published.",
             blurb="Gratuity on leaving a job", h1="Gratuity calculator", lede="Your gratuity and the tax on it.",
             small="Test text in English.", secs=[("How it is worked out", ["Fifteen days of wages for each year."])])}
EMPTY, CHROME = H.EMPTY, H.CHROME
TABLE = engine.Table(e_parts=[ui.E, H.CALC["hra-calculator"].E], w_parts=[words.W, H.CALC["hra-calculator"].W],
                     p_parts=[H.CALC["hra-calculator"].P, runtime.P])
