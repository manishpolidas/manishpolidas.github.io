"""Nepali page hi/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="पुरानो बनाम नयाँ व्यवस्था",
    title=f"पुरानो बनाम नयाँ कर व्यवस्था क्याल्कुलेटर, {Y} | {C.SITE_NAME}",
    desc=f"तलब हाल्नुहोस् र हेर्नुहोस् कि {Y} मा पुरानो वा नयाँ कर व्यवस्थामध्ये कुन कति सस्तो छ, र कति कटौतीमा पुरानो जित्छ।",
    blurb="पुरानो वा नयाँ कर व्यवस्था: तपाईंका लागि कुनमा कम कर लाग्छ।")

E, W, P = {}, {}, []
