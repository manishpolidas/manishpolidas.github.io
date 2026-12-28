"""Punjabi page pa/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.pa.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 ਮਾਰਚ ਤੋਂ ਪਹਿਲਾਂ ਟੈਕਸ ਬੱਚਤ",
    title=f"31 ਮਾਰਚ ਤੋਂ ਪਹਿਲਾਂ 80C ਅਤੇ ਟੈਕਸ ਬੱਚਤ, ਪੰਜਾਬੀ ਵਿੱਚ | {C.SITE_NAME}",
    desc="ਵੇਖੋ ਕਿ 80C, 80D ਅਤੇ NPS ਵਿੱਚ ਹਾਲੇ ਕਿੰਨੀ ਗੁੰਜਾਇਸ਼ ਬਾਕੀ ਹੈ, ਨਾ ਭਰਨ ਨਾਲ ਕਿੰਨਾ ਟੈਕਸ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਭਰਨਾ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਫ਼ਾਇਦੇਮੰਦ ਹੈ ਜਾਂ ਨਹੀਂ।",
    blurb="80C, 80D ਅਤੇ NPS ਵਿੱਚ ਬਾਕੀ ਗੁੰਜਾਇਸ਼, ਅਤੇ ਨਾ ਭਰਨ ਨਾਲ ਟੈਕਸ ਦਾ ਨੁਕਸਾਨ।",
    h1="31 ਮਾਰਚ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਟੈਕਸ ਬੱਚਤ (80C ਸਮੇਤ)",
    lede=f"ਟੈਕਸ ਸਾਲ {Y} ਲਈ ਜੋ ਪਹਿਲਾਂ ਹੀ ਲਾ ਚੁੱਕੇ ਹੋ ਉਹ ਭਰੋ। ਇਹ ਪੰਨਾ ਹਰ ਹੱਦ ਵਿੱਚ ਬਾਕੀ ਗੁੰਜਾਇਸ਼, ਹਰ ਖਾਲੀ ਥਾਂ ਤੋਂ ਟੈਕਸ ਦਾ ਨੁਕਸਾਨ, ਅਤੇ ਇਹ ਵਿਖਾਉਂਦਾ ਹੈ ਕਿ ਇਨ੍ਹਾਂ ਨੂੰ ਭਰਨ ਨਾਲ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਸੱਚਮੁੱਚ ਫ਼ਾਇਦੇ ਵਿੱਚ ਆਉਂਦੀ ਹੈ ਜਾਂ ਨਹੀਂ।",
    small=f"ਤਨਖਾਹ ਦੀ ਆਮਦਨ ਵਾਲੇ ਨਿਵਾਸੀ ਵਿਅਕਤੀ ਲਈ, ਟੈਕਸ ਸਾਲ {Y}। ਗਿਣਤੀ ਤੁਹਾਡੇ ਡਿਵਾਈਸ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਹੁੰਦੀ ਹੈ। " + SHORT,
    secs=[("ਧਿਆਨ ਰੱਖੋ", [
        "80C ਦੀ ਹੱਦ ₹1.5 ਲੱਖ ਹੈ ਅਤੇ ਉਸ ਵਿੱਚ EPF, PPF, ELSS, ਜੀਵਨ ਬੀਮਾ, ਬੱਚਿਆਂ ਦੀ ਟਿਊਸ਼ਨ ਫ਼ੀਸ ਅਤੇ ਹੋਮ ਲੋਨ ਦੀ ਮੂਲ ਰਕਮ ਗਿਣੀ ਜਾਂਦੀ ਹੈ। 80D ਅਤੇ NPS ਦੀ ਗੁੰਜਾਇਸ਼ ਵੱਖਰੀ ਹੈ।",
        "ਇਹ ਸਾਰੀਆਂ ਕਟੌਤੀਆਂ ਸਿਰਫ਼ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਮਿਲਦੀਆਂ ਹਨ। ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਸਸਤੀ ਹੋਵੇ ਤਾਂ ਸਿਰਫ਼ ਟੈਕਸ ਬਚਾਉਣ ਲਈ ਨਿਵੇਸ਼ ਕਰਨ ਦਾ ਕੋਈ ਫ਼ਾਇਦਾ ਨਹੀਂ।",
        "ਸਿਰਫ਼ ਟੈਕਸ ਲਈ ਅਜਿਹਾ ਨਿਵੇਸ਼ ਨਾ ਕਰੋ ਜਿਸ ਦਾ ਲੌਕ-ਇਨ ਤੁਸੀਂ ਝੱਲ ਨਾ ਸਕੋ।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, ਹੋਮ ਲੋਨ, ਸਿਹਤ ਪ੍ਰੀਮੀਅਮ, NPS, ਉਮਰ। ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਜਵਾਬ ਬਦਲ ਸਕਦਾ ਹੈ",
})
