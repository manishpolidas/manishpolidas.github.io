"""Maithili page mai/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="पुरान बनाम नव व्यवस्था",
    title=f"पुरान बनाम नव कर व्यवस्था कैलकुलेटर, {Y} | {C.SITE_NAME}",
    desc=f"दरमाहा भरू आ देखू जे {Y} मे पुरान वा नव कर व्यवस्थामे कोन कतेक सस्त अछि, आ कतेक कटौती पर पुरान जीतैत अछि।",
    blurb="पुरान वा नव कर व्यवस्था: कोन अहाँक लेल कम कर बला अछि।")

E, W, P = {}, {}, []
