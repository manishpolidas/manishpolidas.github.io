"""Hindi page hi/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="पुरानी बनाम नई व्यवस्था",
    title=f"पुरानी बनाम नई कर व्यवस्था कैलकुलेटर, वित्त वर्ष {Y} | {C.SITE_NAME}",
    desc=f"वेतन डालें और देखें कि {Y} में पुरानी या नई कर व्यवस्था में कौन सी कितनी सस्ती है, और कितनी कटौती पर पुरानी जीतती है।",
    blurb="पुरानी या नई कर व्यवस्था: कौन सी आपके लिए कम कर वाली है।")

E, W, P = {}, {}, []
