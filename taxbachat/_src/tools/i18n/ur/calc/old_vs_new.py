"""Urdu page hi/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="پرانا بمقابلہ نیا نظام",
    title=f"پرانا بمقابلہ نیا ٹیکس نظام کیلکولیٹر، {Y} | {C.SITE_NAME}",
    desc=f"تنخواہ درج کریں اور دیکھیں کہ {Y} میں پرانے یا نئے ٹیکس نظام میں سے کون سا کتنا سستا ہے، اور کتنی کٹوتی پر پرانا جیتتا ہے۔",
    blurb="پرانا یا نیا ٹیکس نظام: کون سا آپ کے لیے کم ٹیکس والا ہے۔")

E, W, P = {}, {}, []
