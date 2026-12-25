"""Konkani page kok/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="पोरणी विरुद्ध नवी पद्दत",
    title=f"पोरणी विरुद्ध नवी कर पद्दत कॅल्क्युलेटर, {Y} | {C.SITE_NAME}",
    desc=f"पगार घालात आनी {Y} त पोरणी वा नवी कर पद्दत, खंयची कितली स्वस्त, आनी कितल्या वजावटीचेर पोरणी जिखता तें पळयात.",
    blurb="पोरणी वा नवी कर पद्दत: तुमकां खंयच्या पद्दतींत उणो कर.")

E, W, P = {}, {}, []
