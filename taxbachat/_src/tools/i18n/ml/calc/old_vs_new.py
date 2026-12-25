"""Malayalam page ml/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="പഴയതോ പുതിയതോ നികുതി രീതി",
    title=f"പഴയ-പുതിയ നികുതി രീതി കാൽക്കുലേറ്റർ, {Y} | {C.SITE_NAME}",
    desc=f"ശമ്പളം നൽകി, {Y}-ൽ പഴയതോ പുതിയതോ ആയ നികുതി രീതിയിൽ ഏതാണ് എത്ര ചെലവ് കുറഞ്ഞത്, എത്ര കിഴിവ് കടന്നാൽ പഴയത് ലാഭകരമാകും എന്നിവ കാണുക.",
    blurb="പഴയതോ പുതിയതോ നികുതി രീതി: നിങ്ങൾക്ക് നികുതി കുറവ് ഏതിലാണ്.")

E, W, P = {}, {}, []
