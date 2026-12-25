"""Kashmiri page ks/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="پرون بمقابلہٕ نۆو نظام",
    title=f"پرون بمقابلہٕ نۆو ٹیکس نظام کیلکولیٹر، {Y} | {C.SITE_NAME}",
    desc=f"تنخواہ درج کٔرِو تہٕ ؤچھِو {Y} منٛز پرون یا نۆو ٹیکس نظام کُس کوٗتاہ سستہٕ چھُ، تہٕ کوٚتٕج کٹوتی پؠٹھ پرون جیٚنان چھُ۔",
    blurb="پرون یا نۆو ٹیکس نظام: تُہٕنٛدِ خٲطرٕ کٔمِس منٛز چھُ کم ٹیکس۔")

E, W, P = {}, {}, []
