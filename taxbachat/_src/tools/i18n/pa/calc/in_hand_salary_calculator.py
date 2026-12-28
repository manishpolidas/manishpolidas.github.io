"""Punjabi page pa/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.pa.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ਹੱਥ ਆਉਣ ਵਾਲੀ ਤਨਖਾਹ",
    title=f"ਇਨ-ਹੈਂਡ ਤਨਖਾਹ ਕੈਲਕੁਲੇਟਰ ਪੰਜਾਬੀ ਵਿੱਚ, {Y} | {C.SITE_NAME}",
    desc="ਸਾਲਾਨਾ CTC ਭਰੋ ਅਤੇ ਵੇਖੋ ਕਿ PF, ਪੇਸ਼ੇਵਰ ਟੈਕਸ ਅਤੇ ਇਨਕਮ ਟੈਕਸ ਕੱਟਣ ਤੋਂ ਬਾਅਦ ਹਰ ਮਹੀਨੇ ਬੈਂਕ ਖਾਤੇ ਵਿੱਚ ਕਿੰਨਾ ਆਵੇਗਾ, ਦੋਹਾਂ ਟੈਕਸ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ।",
    blurb="ਸਾਲਾਨਾ CTC ਤੋਂ ਹਰ ਮਹੀਨੇ ਹੱਥ ਆਉਣ ਵਾਲੀ ਤਨਖਾਹ, ਦੋਹਾਂ ਟੈਕਸ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ।",
    h1="ਇਨ-ਹੈਂਡ ਤਨਖਾਹ ਕੈਲਕੁਲੇਟਰ",
    lede="ਆਪਣਾ ਸਾਲਾਨਾ CTC ਭਰੋ, ਅਤੇ ਵੇਖੋ ਕਿ PF, ਪੇਸ਼ੇਵਰ ਟੈਕਸ ਅਤੇ ਇਨਕਮ ਟੈਕਸ ਕੱਟਣ ਤੋਂ ਬਾਅਦ ਹਰ ਮਹੀਨੇ ਤੁਹਾਡੇ ਬੈਂਕ ਖਾਤੇ ਵਿੱਚ ਕਿੰਨਾ ਆਵੇਗਾ, ਨਵੀਂ ਅਤੇ ਪੁਰਾਣੀ, ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ।",
    small="ਤੁਹਾਡਾ ਟੈਕਸ ਸਾਲ ਦੇ ਟੈਕਸ ਨੂੰ 12 ਮਹੀਨਿਆਂ ਵਿੱਚ ਬਰਾਬਰ ਵੰਡ ਕੇ ਕੱਢਿਆ ਗਿਆ ਹੈ, ਸਿਰਫ਼ ਪੱਕੀ ਤਨਖਾਹ 'ਤੇ। ਇਹ ਮੰਨਿਆ ਗਿਆ ਹੈ ਕਿ ਤੁਸੀਂ ਨਿਵਾਸੀ ਹੋ, 60 ਤੋਂ ਘੱਟ ਉਮਰ ਦੇ ਹੋ, ਅਤੇ ਇਸ ਨੌਕਰੀ ਤੋਂ ਇਲਾਵਾ ਕੋਈ ਆਮਦਨ ਨਹੀਂ। " + SHORT,
    secs=[("ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ", [
        "CTC ਉਹ ਕੁੱਲ ਰਕਮ ਹੈ ਜੋ ਕੰਪਨੀ ਤੁਹਾਡੇ 'ਤੇ ਸਾਲ ਭਰ ਵਿੱਚ ਖ਼ਰਚ ਕਰਦੀ ਹੈ। ਇਸ ਵਿੱਚ ਰੁਜ਼ਗਾਰਦਾਤਾ ਦਾ PF ਅਤੇ ਗ੍ਰੈਚੁਇਟੀ ਵੀ ਹੋ ਸਕਦੀ ਹੈ, ਜੋ ਤੁਹਾਡੇ ਹੱਥ ਵਿੱਚ ਨਹੀਂ ਆਉਂਦੀ।",
        "ਪੱਕੀ ਤਨਖਾਹ ਵਿੱਚੋਂ ਤੁਹਾਡਾ ਆਪਣਾ PF, ਪੇਸ਼ੇਵਰ ਟੈਕਸ ਅਤੇ ਇਨਕਮ ਟੈਕਸ (TDS) ਘਟਦਾ ਹੈ, ਅਤੇ ਜੋ ਬਚੇ ਉਹ ਮਹੀਨੇ ਦੀ ਇਨ-ਹੈਂਡ ਤਨਖਾਹ ਹੈ।",
        "ਪਰਿਵਰਤਨਸ਼ੀਲ ਤਨਖਾਹ (ਬੋਨਸ, ਇਨਸੈਂਟਿਵ) ਮਹੀਨੇ ਦੇ ਅੰਕੜੇ ਵਿੱਚ ਨਹੀਂ ਗਿਣੀ ਜਾਂਦੀ; ਉਹ ਮਿਲਣ 'ਤੇ ਉੱਪਰੋਂ ਆਉਂਦੀ ਹੈ।",
        "ਆਖ਼ਰੀ ਗੱਲ ਤੁਹਾਡੀ ਤਨਖਾਹ ਪਰਚੀ (payslip) ਦੀ ਹੈ: ਰੁਜ਼ਗਾਰਦਾਤਾ ਕੁਝ ਮਹੀਨਿਆਂ ਵਿੱਚ ਵੱਧ TDS ਕੱਟ ਸਕਦੇ ਹਨ।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "ਬਦਲਵੀਂ ਤਨਖਾਹ, ਮੂਲ ਤਨਖਾਹ, PF, ਕਿਰਾਇਆ ਜਾਂ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ। ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੁਝ ਵੀ ਲਾਗੂ ਹੋਵੇ ਤਾਂ ਖੋਲ੍ਹੋ",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "ਮੇਰੀ ਤਨਖਾਹ ਪਰਚੀ (payslip) ਨਾਲ ਮਿਲਾਓ",
})
