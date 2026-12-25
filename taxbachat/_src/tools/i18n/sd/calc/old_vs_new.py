"""Sindhi page hi/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="پراڻو بمقابلي نئون نظام",
    title=f"پراڻو بمقابلي نئون ٽيڪس نظام ڪيلڪيوليٽر، {Y} | {C.SITE_NAME}",
    desc=f"پگهار وجهو ۽ ڏسو ته {Y} ۾ پراڻي يا نئين ٽيڪس نظام مان ڪهڙو ڪيترو سستو آهي، ۽ ڪيتري ڪٽوتي تي پراڻو کٽي ٿو.",
    blurb="پراڻو يا نئون ٽيڪس نظام: توهان لاءِ ڪهڙو گهٽ ٽيڪس وارو آهي.")

E, W, P = {}, {}, []
