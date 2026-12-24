"""Telugu page te/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="పాత vs కొత్త విధానం",
    title=f"పాత vs కొత్త పన్ను విధానం కాలిక్యులేటర్, {Y} | {C.SITE_NAME}",
    desc=f"జీతం నమోదు చేసి, {Y} లో పాత, కొత్త పన్ను విధానాల్లో ఏది ఎంత చౌకో, ఎంత మినహాయింపు దాటితే పాత విధానం లాభమో చూడండి.",
    blurb="పాత లేదా కొత్త పన్ను విధానం: మీకు ఏది తక్కువ పన్ను.")

E, W, P = {}, {}, []
