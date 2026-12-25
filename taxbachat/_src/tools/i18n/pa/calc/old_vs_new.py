"""Punjabi page pa/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="ਪੁਰਾਣੀ ਬਨਾਮ ਨਵੀਂ ਪ੍ਰਣਾਲੀ",
    title=f"ਪੁਰਾਣੀ ਬਨਾਮ ਨਵੀਂ ਟੈਕਸ ਪ੍ਰਣਾਲੀ ਕੈਲਕੁਲੇਟਰ, {Y} | {C.SITE_NAME}",
    desc=f"ਤਨਖਾਹ ਭਰੋ ਅਤੇ ਵੇਖੋ ਕਿ {Y} ਵਿੱਚ ਪੁਰਾਣੀ ਜਾਂ ਨਵੀਂ ਟੈਕਸ ਪ੍ਰਣਾਲੀ ਵਿੱਚੋਂ ਕਿਹੜੀ ਕਿੰਨੀ ਸਸਤੀ ਹੈ, ਅਤੇ ਕਿੰਨੀ ਕਟੌਤੀ 'ਤੇ ਪੁਰਾਣੀ ਜਿੱਤਦੀ ਹੈ।",
    blurb="ਪੁਰਾਣੀ ਜਾਂ ਨਵੀਂ ਟੈਕਸ ਪ੍ਰਣਾਲੀ: ਕਿਹੜੀ ਤੁਹਾਡੇ ਲਈ ਘੱਟ ਟੈਕਸ ਵਾਲੀ ਹੈ।")

E, W, P = {}, {}, []
