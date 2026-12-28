"""Punjabi page pa/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.pa.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA ਕੈਲਕੁਲੇਟਰ",
    title=f"HRA ਕੈਲਕੁਲੇਟਰ ਪੰਜਾਬੀ ਵਿੱਚ, {Y} | {C.SITE_NAME}",
    desc="ਮਕਾਨ ਕਿਰਾਇਆ ਭੱਤੇ (HRA) ਦਾ ਟੈਕਸ-ਮੁਕਤ ਹਿੱਸਾ ਕੱਢੋ: ਤਿੰਨ ਹੱਦਾਂ ਵਿੱਚੋਂ ਜੋ ਸਭ ਤੋਂ ਘੱਟ ਹੋਵੇ, ਅਤੇ ਪੁਰਾਣੀ ਅਤੇ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਉਸ ਦਾ ਅਸਰ।",
    blurb="ਮਕਾਨ ਕਿਰਾਇਆ ਭੱਤੇ (HRA) ਦਾ ਟੈਕਸ-ਮੁਕਤ ਹਿੱਸਾ, ਅਤੇ ਉਸ ਨਾਲ ਕਿੰਨਾ ਟੈਕਸ ਬਚਦਾ ਹੈ।",
    h1="HRA ਕੈਲਕੁਲੇਟਰ",
    lede="ਮੂਲ ਤਨਖਾਹ, HRA ਅਤੇ ਕਿਰਾਇਆ ਭਰੋ, ਅਤੇ ਵੇਖੋ ਕਿ ਤੁਹਾਡੇ ਮਕਾਨ ਕਿਰਾਇਆ ਭੱਤੇ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਟੈਕਸ-ਮੁਕਤ ਹੈ, ਅਤੇ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਇਸ ਨਾਲ ਕਿੰਨਾ ਟੈਕਸ ਬਚਦਾ ਹੈ।",
    small="ਇਹ ਮੰਨ ਕੇ ਚੱਲਿਆ ਗਿਆ ਹੈ ਕਿ ਤਨਖਾਹ, HRA ਅਤੇ ਕਿਰਾਇਆ ਤੁਹਾਡੇ ਦਿੱਤੇ ਮਹੀਨਿਆਂ ਵਿੱਚ ਬਰਾਬਰ ਵੰਡੇ ਹੋਏ ਹਨ, ਅਤੇ ਤੁਸੀਂ ਨਿਵਾਸੀ ਹੋ। " + SHORT,
    secs=[("ਤਿੰਨ ਹੱਦਾਂ", [
        "ਟੈਕਸ-ਮੁਕਤ HRA ਇਨ੍ਹਾਂ ਤਿੰਨਾਂ ਵਿੱਚੋਂ ਸਭ ਤੋਂ ਘੱਟ ਹੁੰਦਾ ਹੈ: ਤੁਹਾਨੂੰ ਮਿਲਿਆ ਹੋਇਆ HRA; ਕਿਰਾਇਆ ਘਟਾਓ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA ਦਾ 10%; ਅਤੇ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA ਦਾ 50% (ਮੁੰਬਈ, ਦਿੱਲੀ, ਕੋਲਕਾਤਾ, ਚੇਨਈ, ਬੈਂਗਲੁਰੂ, ਹੈਦਰਾਬਾਦ, ਪੁਣੇ, ਅਹਿਮਦਾਬਾਦ ਵਿੱਚ) ਜਾਂ 40% (ਬਾਕੀ ਥਾਵਾਂ 'ਤੇ)।",
        "HRA ਦੀ ਇਹ ਛੋਟ ਸਿਰਫ਼ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਮਿਲਦੀ ਹੈ।",
        "ਸਾਲ ਵਿੱਚ ₹1 ਲੱਖ ਤੋਂ ਉੱਪਰ ਦਾ ਕਿਰਾਇਆ ਹੋਵੇ ਤਾਂ ਰੁਜ਼ਗਾਰਦਾਤਾ ਨੂੰ ਮਕਾਨ ਮਾਲਕ ਦਾ PAN ਦੇਣਾ ਪੈਂਦਾ ਹੈ।",
        "ਕਿਰਾਇਆ ਸਮਝੌਤਾ (rent agreement) ਅਤੇ ਕਿਰਾਏ ਦੀਆਂ ਰਸੀਦਾਂ ਜਾਂ ਬੈਂਕ ਰਿਕਾਰਡ ਸਾਂਭ ਕੇ ਰੱਖੋ।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "ਪੁਰਾਣੀ ਅਤੇ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਦੀ ਤੁਲਨਾ ਕਰੋ",
    "Needs your gross salary":
        "ਤੁਹਾਡੀ ਕੁੱਲ ਤਨਖਾਹ ਚਾਹੀਦੀ ਹੈ",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, ਬਦਲਿਆ ਜਾਂ ਸਾਲ ਦੇ ਕੁਝ ਹਿੱਸੇ ਦਾ ਕਿਰਾਇਆ, ਅਤੇ ਮਕਾਨ ਮਾਲਕ ਕੌਣ ਹੈ, ਸਬੂਤਾਂ ਦੀ ਸੂਚੀ ਲਈ",
})
