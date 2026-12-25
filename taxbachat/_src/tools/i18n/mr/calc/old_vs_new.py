"""Marathi page mr/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="जुनी विरुद्ध नवीन करप्रणाली",
    title=f"जुनी विरुद्ध नवीन करप्रणाली कॅल्क्युलेटर, {Y} | {C.SITE_NAME}",
    desc=f"पगार भरा आणि पाहा की {Y} मध्ये जुनी की नवीन करप्रणाली किती स्वस्त आहे, आणि किती वजावटीवर जुनी फायद्याची ठरते.",
    blurb="जुनी की नवीन करप्रणाली: तुमच्यासाठी कमी कराची कोणती.")

E, W, P = {}, {}, []
