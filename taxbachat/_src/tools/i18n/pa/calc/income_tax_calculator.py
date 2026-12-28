"""Punjabi page pa/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.pa.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ਇਨਕਮ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    title=f"ਇਨਕਮ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ ਪੰਜਾਬੀ ਵਿੱਚ, {Y} | {C.SITE_NAME}",
    desc="ਤਨਖਾਹ ਅਤੇ ਹੋਰ ਆਮਦਨ ਭਰੋ: ਪੁਰਾਣੀ ਅਤੇ ਨਵੀਂ, ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਤੁਹਾਡਾ ਟੈਕਸ, ਕਿਹੜੀ ਸਸਤੀ ਹੈ ਅਤੇ TDS ਤੋਂ ਬਾਅਦ ਕਿੰਨਾ ਭਰਨਾ ਬਾਕੀ ਹੈ।",
    blurb="ਹਰ ਤਰ੍ਹਾਂ ਦੀ ਆਮਦਨ ਤੋਂ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਤੁਹਾਡਾ ਟੈਕਸ, ਅਤੇ ਹਾਲੇ ਕਿੰਨਾ ਭਰਨਾ ਬਾਕੀ ਹੈ।",
    h1="ਇਨਕਮ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    lede="ਆਪਣੀ ਤਨਖਾਹ ਅਤੇ ਬਾਕੀ ਆਮਦਨ ਭਰੋ, ਅਤੇ ਸਾਲ ਦਾ ਟੈਕਸ ਨਵੀਂ ਅਤੇ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਨਾਲ-ਨਾਲ ਵੇਖੋ: ਕਿਹੜੀ ਸਸਤੀ ਹੈ, ਕਿਉਂ, ਅਤੇ TDS ਤੋਂ ਬਾਅਦ ਹਾਲੇ ਕਿੰਨਾ ਭਰਨਾ ਬਾਕੀ ਹੈ। 2023-24 ਤੋਂ 2026-27 ਤੱਕ ਲਈ।",
    small="ਇੱਕ ਵਿਅਕਤੀ ਲਈ, ਪੂਰੇ ਸਾਲ ਦੇ ਅੰਕੜਿਆਂ ਨਾਲ। ਪੂੰਜੀ ਲਾਭ ਇਸ ਸਾਲ ਦੇ ਘਾਟਿਆਂ ਤੋਂ ਬਾਅਦ ਦੇ ਹਨ। ਦੇਰ ਨਾਲ ਭਰਨ ਦਾ ਵਿਆਜ, ਅੱਗੇ ਲਿਜਾਏ ਗਏ ਘਾਟੇ ਅਤੇ ਖੇਤੀ ਦੀ ਆਮਦਨ ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ। " + SHORT,
    secs=[("ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ", [
        "ਤੁਹਾਡੇ ਭਰੇ ਅੰਕੜਿਆਂ ਤੋਂ ਟੈਕਸ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਨਿਕਲਦਾ ਹੈ, ਅਤੇ ਜਿਸ ਵਿੱਚ ਘੱਟ ਹੋਵੇ ਉਹ ਸਭ ਤੋਂ ਉੱਪਰ ਦਿਸਦੀ ਹੈ।",
        "ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ₹75,000 ਦੀ ਮਿਆਰੀ ਕਟੌਤੀ ਅਤੇ ₹12 ਲੱਖ ਤੱਕ ਦੀ ਟੈਕਸਯੋਗ ਆਮਦਨ 'ਤੇ ਛੋਟ (rebate) ਮਿਲਦੀ ਹੈ; HRA ਅਤੇ 80C ਵਰਗੀਆਂ ਬਹੁਤੀਆਂ ਕਟੌਤੀਆਂ ਨਹੀਂ ਮਿਲਦੀਆਂ।",
        "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ HRA, 80C, 80D ਅਤੇ ਹੋਮ ਲੋਨ ਦਾ ਵਿਆਜ ਵਰਗੀਆਂ ਕਟੌਤੀਆਂ ਮਿਲਦੀਆਂ ਹਨ।",
        "ਹੇਠਾਂ ਦੇ ਹਿਸਾਬ ਵਿੱਚ ਹਰ ਕਦਮ ਦਿਸਦਾ ਹੈ, ਤਾਂ ਜੋ ਤੁਸੀਂ ਆਪਣੇ Form 16 ਨਾਲ ਮਿਲਾਨ ਕਰ ਸਕੋ।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "ਰੁਜ਼ਗਾਰਦਾਤਾ 12 ਮਹੀਨਿਆਂ ਵਿੱਚ ਵੰਡੇ, ਤਾਂ ਹਰ ਮਹੀਨੇ ਲਗਭਗ ਇੰਨਾ TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "ਰੁਜ਼ਗਾਰਦਾਤਾ 12 ਮਹੀਨਿਆਂ ਵਿੱਚ ਵੰਡੇ, ਤਾਂ ਹਰ ਮਹੀਨੇ ਲਗਭਗ ਇੰਨਾ TDS (ਅਤੇ ਤੁਸੀਂ ਉਸ ਨੂੰ ਦੱਸਿਆ ਹੈ ਕਿ ਤੁਹਾਨੂੰ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਚਾਹੀਦੀ ਹੈ)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "ਤੁਹਾਡੀ ਉਮਰ 60 ਜਾਂ ਵੱਧ ਹੈ, ਤੁਸੀਂ ਗ਼ੈਰ-ਨਿਵਾਸੀ ਹੋ, ਜਾਂ ਕੋਈ ਹੋਰ ਸਾਲ ਚਾਹੀਦਾ ਹੈ, ਤਾਂ ਖੋਲ੍ਹੋ",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "ਆਪਣੀ ਸ਼ੇਅਰ ਵਿਕਰੀ ਤੋਂ ਕੱਢੋ",
    "Use this in the income tax calculator":
        "ਇਸ ਨੂੰ ਇਨਕਮ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ ਵਿੱਚ ਵਰਤੋ",
    "Filled in from the other calculator.":
        "ਦੂਜੇ ਕੈਲਕੁਲੇਟਰ ਤੋਂ ਭਰਿਆ ਗਿਆ।",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "ਇਸ ਖਾਨੇ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਇੱਕ ਅੰਕੜਾ ਸੀ, ਇਸ ਲਈ ਅਸੀਂ ਉਸ ਨੂੰ ਰਹਿਣ ਦਿੱਤਾ। ਇਹ ਲਾਭ ਆਪ ਜੋੜੋ:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 ਵਾਪਸ ਲੈਣ ਲਈ $1 ਤੱਕ ਰਿਟਰਨ ਭਰੋ।"),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "ਹੋਰ ਕੁਝ ਨਹੀਂ ਭਰਨਾ। $1 ਤੱਕ ਰਿਟਰਨ ਭਰੋ।"),
]
