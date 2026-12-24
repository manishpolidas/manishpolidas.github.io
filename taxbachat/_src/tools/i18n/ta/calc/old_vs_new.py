"""Tamil page ta/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name='பழைய முறை vs புதிய முறை',
    title=f"பழைய vs புதிய வரி முறை கால்குலேட்டர், {Y} | {C.SITE_NAME}",
    desc=f"சம்பளத்தை உள்ளிட்டு, {Y}-இல் பழைய, புதிய வரி முறைகளில் எது எவ்வளவு குறைவு, எவ்வளவு கழிவுகள் இருந்தால் பழைய முறை வெல்லும் என்று பாருங்கள்.",
    blurb='பழைய அல்லது புதிய வரி முறை: உங்களுக்கு எதில் வரி குறைவு.')

E, W, P = {}, {}, []
