"""Dogri page doi/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="परानी बनाम नमीं व्यवस्था",
    title=f"परानी बनाम नमीं टैक्स व्यवस्था कैलकुलेटर, {Y} | {C.SITE_NAME}",
    desc=f"तनखाह पाओ ते दिक्खो जे {Y} च परानी जां नमीं टैक्स व्यवस्था च केह्ड़ी किन्नी सस्ती ऐ, ते किन्नी कटौती पर परानी जित्तदी ऐ।",
    blurb="परानी जां नमीं टैक्स व्यवस्था: केह्ड़ी तुंदे आस्तै घट्ट टैक्स आह्ली ऐ।")

E, W, P = {}, {}, []
