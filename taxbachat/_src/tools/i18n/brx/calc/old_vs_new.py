"""Bodo page brx/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="गोजाम आरो गोदान बेबस्था",
    title=f"गोजाम आरो गोदान खाजना बेबस्था कैलकुलेटर, {Y} | {C.SITE_NAME}",
    desc=f"दरमाहा लिर आरो नाय {Y} आव गोजाम एबा गोदान खाजना बेबस्थानि गेजेराव माबेयाव बेसेबां खाजना खम, आरो बेसेबां डिडाकसनाव गोजामआ देरहायो।",
    blurb="गोजाम एबा गोदान खाजना बेबस्था: माबेयाव नोंथांनि खाजना खम।")

E, W, P = {}, {}, []
