"""Sanskrit page sa/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="पुरातनव्यवस्था उत नूतनव्यवस्था",
    title=f"पुरातन-नूतन-करव्यवस्था-तुलनागणकम्, {Y} | {C.SITE_NAME}",
    desc=f"वेतनं लिखतु पश्यतु च {Y} वर्षे पुरातन-नूतनकरव्यवस्थयोः कतमा कियत् न्यूनव्यया, कियति कर्तने पुरातनी विजयते च।",
    blurb="पुरातनी उत नूतनी करव्यवस्था: कतमा भवतः कृते न्यूनकरा।")

E, W, P = {}, {}, []
