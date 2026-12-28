"""Punjabi page pa/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.pa.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ਅਗਾਊਂ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    title=f"ਅਗਾਊਂ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ ਪੰਜਾਬੀ ਵਿੱਚ, {Y} | {C.SITE_NAME}",
    desc="ਸਾਲ ਦਾ ਟੈਕਸ ਭਰੋ ਅਤੇ ਵੇਖੋ ਕਿ ਅਗਾਊਂ ਟੈਕਸ (advance tax) ਦੀ ਹਰ ਕਿਸ਼ਤ ਕਦੋਂ ਅਤੇ ਕਿੰਨੀ ਭਰਨੀ ਹੈ, ਅਤੇ ਦੇਰ ਹੋਣ 'ਤੇ 234C ਦਾ ਵਿਆਜ ਕਿੰਨਾ ਬਣੇਗਾ।",
    blurb="ਅਗਾਊਂ ਟੈਕਸ ਦੀ ਹਰ ਕਿਸ਼ਤ, ਉਸ ਦੀ ਤਾਰੀਖ਼ ਅਤੇ ਦੇਰ ਹੋਣ 'ਤੇ ਵਿਆਜ।",
    h1="ਅਗਾਊਂ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    lede="ਸਾਲ ਦਾ ਆਪਣਾ ਟੈਕਸ ਭਰੋ, ਜਾਂ ਆਮਦਨ ਤੋਂ ਕੱਢੋ, ਅਤੇ ਵੇਖੋ ਕਿ ਅਗਾਊਂ ਟੈਕਸ ਦੀ ਹਰ ਕਿਸ਼ਤ ਕਦੋਂ ਅਤੇ ਕਿੰਨੀ ਭਰਨੀ ਹੈ, ਹੁਣ ਤੱਕ ਦਾ ਭੁਗਤਾਨ ਕਿੰਨਾ ਹੈ, ਅਤੇ ਦੇਰ ਹੋਣ 'ਤੇ ਵਿਆਜ ਕਿੰਨਾ ਬਣੇਗਾ।",
    small="ਇਹ ਮੰਨ ਕੇ ਚੱਲਿਆ ਗਿਆ ਹੈ ਕਿ ਸਾਲ ਦੇ ਟੈਕਸ ਦਾ ਤੁਹਾਡਾ ਅੰਦਾਜ਼ਾ ਸਹੀ ਹੈ; ਆਮਦਨ ਬਦਲੇ ਤਾਂ ਮੁੜ ਕੱਢੋ ਅਤੇ ਅਗਲੀ ਕਿਸ਼ਤ ਬਦਲ ਲਓ। " + SHORT,
    secs=[("ਕਿਸ਼ਤਾਂ ਅਤੇ ਤਾਰੀਖ਼ਾਂ", [
        "ਜਿਨ੍ਹਾਂ ਦਾ TDS ਅਤੇ TCS ਤੋਂ ਬਾਅਦ ਸਾਲ ਦਾ ਟੈਕਸ ₹10,000 ਜਾਂ ਵੱਧ ਬਣਦਾ ਹੈ, ਉਨ੍ਹਾਂ ਨੂੰ ਅਗਾਊਂ ਟੈਕਸ ਭਰਨਾ ਪੈਂਦਾ ਹੈ।",
        "ਕਿਸ਼ਤਾਂ 15 ਜੂਨ (15%), 15 ਸਤੰਬਰ (45%), 15 ਦਸੰਬਰ (75%) ਅਤੇ 15 ਮਾਰਚ (100%) ਤੱਕ ਹਨ।",
        "60 ਸਾਲ ਜਾਂ ਉੱਪਰ ਦੇ ਨਿਵਾਸੀ ਜਿਨ੍ਹਾਂ ਦੀ ਕੋਈ ਕਾਰੋਬਾਰੀ ਆਮਦਨ ਨਹੀਂ, ਉਨ੍ਹਾਂ ਨੂੰ ਅਗਾਊਂ ਟੈਕਸ ਨਹੀਂ ਭਰਨਾ ਪੈਂਦਾ।",
        "ਅਨੁਮਾਨਿਤ (presumptive) ਆਮਦਨ ਵਾਲੇ ਪੂਰਾ ਅਗਾਊਂ ਟੈਕਸ 15 ਮਾਰਚ ਤੱਕ ਇੱਕੋ ਵਾਰ ਵਿੱਚ ਭਰ ਸਕਦੇ ਹਨ।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "ਆਮਦਨ ਟੈਕਸ ਦੇ ਈ-ਫ਼ਾਈਲਿੰਗ ਪੋਰਟਲ 'ਤੇ ਈ-ਪੇ ਟੈਕਸ (e-Pay Tax) ਖੋਲ੍ਹੋ।",
    "Pay, then keep the challan: you enter it in your return.":
        "ਭਰੋ, ਫਿਰ ਚਲਾਨ ਸਾਂਭ ਕੇ ਰੱਖੋ: ਉਹ ਤੁਸੀਂ ਰਿਟਰਨ ਵਿੱਚ ਭਰੋਗੇ।",
    "300, self-assessment tax":
        "300, ਸਵੈ-ਮੁਲਾਂਕਣ ਟੈਕਸ (self-assessment tax)",
    "100, advance tax":
        "100, ਅਗਾਊਂ ਟੈਕਸ (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 ਕਿਵੇਂ ਭਰੀਏ"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "ਚਲਾਨ ITNS 280N, ਟੈਕਸ ਸਾਲ $1 ਅਤੇ ਮਾਈਨਰ ਹੈੱਡ (minor head) $2 ਚੁਣੋ।"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "ਚਲਾਨ ITNS 280N, ਟੈਕਸ ਸਾਲ $1 ਅਤੇ ਮਾਈਨਰ ਹੈੱਡ (minor head) $2 ਚੁਣੋ। ਵਿਆਜ ਦੇ $3 ਜੋੜੋ: ਕੁੱਲ $4।"),
]
