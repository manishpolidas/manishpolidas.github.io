"""Punjabi page pa/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS ਦੇਰੀ ਦਾ ਵਿਆਜ ਅਤੇ ਲੇਟ ਫ਼ੀਸ",
    title=f"TDS ਦੇਰੀ ਦਾ ਵਿਆਜ ਅਤੇ ਲੇਟ ਫ਼ੀਸ ਕੈਲਕੁਲੇਟਰ, ਪੰਜਾਬੀ ਵਿੱਚ | {C.SITE_NAME}",
    desc=f"TDS ਦੇਰ ਨਾਲ ਕੱਟਿਆ, ਕੱਟਿਆ ਹੀ ਨਹੀਂ ਜਾਂ ਦੇਰ ਨਾਲ ਜਮ੍ਹਾਂ ਕੀਤਾ? {_R1} ਅਤੇ {_R15} ਮਹੀਨੇ ਦਾ ਵਿਆਜ ਅਤੇ ਦੇਰ ਨਾਲ ਭਰੀ ਸਟੇਟਮੈਂਟ ਦੀ "
         f"{_FEE} ਰੋਜ਼ਾਨਾ ਫ਼ੀਸ, ਹਰ ਕਦਮ ਸਮੇਤ ਵੇਖੋ।",
    blurb=f"TDS ਦੇਰ ਨਾਲ ਕੱਟਣ ਜਾਂ ਜਮ੍ਹਾਂ ਕਰਨ 'ਤੇ {_R1} ਅਤੇ {_R15} ਮਹੀਨੇ ਦਾ ਵਿਆਜ, ਅਤੇ ਦੇਰ ਨਾਲ ਭਰੀ ਸਟੇਟਮੈਂਟ ਦੀ {_FEE} ਰੋਜ਼ਾਨਾ ਫ਼ੀਸ।",
    h1="TDS ਦੇਰੀ ਦਾ ਵਿਆਜ ਅਤੇ ਲੇਟ ਫ਼ੀਸ ਕੈਲਕੁਲੇਟਰ",
    lede="ਰੁਜ਼ਗਾਰਦਾਤਾ, ਕਾਰੋਬਾਰ, ਕਿਰਾਏ 'ਤੇ TDS ਕੱਟਣ ਵਾਲੇ ਕਿਰਾਏਦਾਰ ਜਾਂ ਜਾਇਦਾਦ ਖ਼ਰੀਦਣ ਵਾਲੇ ਲਈ। TDS ਦੀ ਰਕਮ, ਉਸ ਨੂੰ ਕੱਟਣ ਦੀ ਤਾਰੀਖ਼, "
         "ਤੁਸੀਂ ਕਦੋਂ ਕੱਟਿਆ ਅਤੇ ਕਦੋਂ ਜਮ੍ਹਾਂ ਕੀਤਾ, ਅਤੇ ਸਟੇਟਮੈਂਟ ਕਦੋਂ ਭਰੀ, ਇਹ ਭਰੋ। ਦੇਰੀ ਦੇ ਹਰ ਮਹੀਨੇ ਦਾ ਵਿਆਜ ਅਤੇ ਲੇਟ ਫ਼ੀਸ ਵੇਖੋ, ਹਿਸਾਬ ਦੇ "
         "ਹਰ ਕਦਮ ਸਮੇਤ।",
    small="1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ ਬਣਦੇ TDS ਲਈ, ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਤਹਿਤ, ਅਜਿਹੇ ਭੁਗਤਾਨਕਰਤਾ ਲਈ ਜੋ ਸਰਕਾਰੀ ਦਫ਼ਤਰ ਨਹੀਂ ਹੈ। TDS ਦੀ ਇੱਕ "
          "ਰਕਮ, ਇੱਕੋ ਵਾਰ ਵਿੱਚ ਜਮ੍ਹਾਂ। ਵਿਆਜ ਭਰੀ ਗਈ TDS ਰਕਮ 'ਤੇ, ਨੇੜਲੇ ਰੁਪਏ ਤੱਕ। ਇਹ ਇੱਕ ਕਾਰਜ-ਪੱਤਰ (worksheet) ਹੈ: ਮੰਗੀ ਜਾਣ ਵਾਲੀ "
          "ਰਕਮ TRACES 'ਤੇ TDS ਦੀ ਪ੍ਰੋਸੈਸਿੰਗ ਤੈਅ ਕਰਦੀ ਹੈ। " + SHORT,
    secs=[("ਕੀ ਲੱਗਦਾ ਹੈ, ਅਤੇ ਕਦੋਂ ਤੋਂ", [
        f"TDS ਕੱਟਿਆ ਨਹੀਂ, ਜਾਂ ਦੇਰ ਨਾਲ ਕੱਟਿਆ: ਜਿਸ ਤਾਰੀਖ਼ ਨੂੰ ਕੱਟਣਾ ਸੀ ਉਸ ਤੋਂ ਕੱਟਣ ਦੀ ਤਾਰੀਖ਼ ਤੱਕ, ਹਰ ਮਹੀਨੇ ਜਾਂ ਮਹੀਨੇ ਦੇ ਹਿੱਸੇ ਦਾ {_R1} ਵਿਆਜ "
        "(ਧਾਰਾ 398(3)(a)(i), ਪੁਰਾਣੀ 201(1A)(i))।",
        f"ਕੱਟਿਆ, ਪਰ ਦੇਰ ਨਾਲ ਜਮ੍ਹਾਂ ਕੀਤਾ: ਕੱਟਣ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ (ਜਮ੍ਹਾਂ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੋਂ ਨਹੀਂ) ਜਮ੍ਹਾਂ ਕਰਨ ਦੀ ਤਾਰੀਖ਼ ਤੱਕ, ਹਰ ਮਹੀਨੇ ਜਾਂ ਮਹੀਨੇ ਦੇ "
        f"ਹਿੱਸੇ ਦਾ {_R15} ਵਿਆਜ (ਧਾਰਾ 398(3)(a)(ii), ਪੁਰਾਣੀ 201(1A)(ii))।",
        f"ਸਟੇਟਮੈਂਟ ਦੇਰ ਨਾਲ ਭਰੀ: ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਦੇ ਅਗਲੇ ਦਿਨ ਤੋਂ ਭਰਨ ਦੇ ਦਿਨ ਤੱਕ {_FEE} ਰੋਜ਼ਾਨਾ, ਸਟੇਟਮੈਂਟ ਦੇ TDS ਤੱਕ ਸੀਮਤ (ਧਾਰਾ 427, ਪੁਰਾਣੀ 234E)।",
        "ਵਿਆਜ ਸਧਾਰਨ ਵਿਆਜ ਹੈ। ਇੱਕੋ TDS 'ਤੇ ਦੋਵੇਂ ਹਿੱਸੇ ਲੱਗ ਸਕਦੇ ਹਨ। ਵਿਆਜ ਸਟੇਟਮੈਂਟ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਭਰਨਾ ਪੈਂਦਾ ਹੈ (ਧਾਰਾ 398(3)(b)), "
        "ਅਤੇ ਫ਼ੀਸ ਵੀ (ਧਾਰਾ 427(2)(b))।"]),
          ("ਵਰਤੀਆਂ ਗਈਆਂ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ਾਂ", [
        "ਜਮ੍ਹਾਂ, Form 138, 140, 144: ਅਗਲੇ ਮਹੀਨੇ ਦੀ 7 ਤਾਰੀਖ਼ ਤੱਕ; ਮਾਰਚ ਵਿੱਚ ਕੱਟਿਆ TDS 30 ਅਪ੍ਰੈਲ ਤੱਕ (ਇਨਕਮ ਟੈਕਸ ਨਿਯਮ, 2026 ਦਾ ਨਿਯਮ 218(2))।",
        "ਜਮ੍ਹਾਂ ਅਤੇ ਸਟੇਟਮੈਂਟ, Form 141: ਕਟੌਤੀ ਦੇ ਮਹੀਨੇ ਦੇ ਖ਼ਤਮ ਹੋਣ ਤੋਂ 30 ਦਿਨਾਂ ਦੇ ਅੰਦਰ (ਨਿਯਮ 218(3) ਅਤੇ 219(5))।",
        "ਤਿਮਾਹੀ ਸਟੇਟਮੈਂਟ, Form 138, 140, 144: 31 ਜੁਲਾਈ (ਅਪ੍ਰੈਲ ਤੋਂ ਜੂਨ), 31 ਅਕਤੂਬਰ (ਜੁਲਾਈ ਤੋਂ ਸਤੰਬਰ), 31 ਜਨਵਰੀ (ਅਕਤੂਬਰ ਤੋਂ "
        "ਦਸੰਬਰ), 31 ਮਈ (ਜਨਵਰੀ ਤੋਂ ਮਾਰਚ) (ਨਿਯਮ 219(4))।",
        "ਦੇਰ ਨਾਲ ਕੱਟਿਆ ਹੋਵੇ ਤਾਂ ਜਮ੍ਹਾਂ ਅਤੇ ਸਟੇਟਮੈਂਟ ਦੀਆਂ ਤਾਰੀਖ਼ਾਂ ਉਸ ਮਹੀਨੇ ਤੋਂ ਚੱਲਦੀਆਂ ਹਨ ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਅਸਲ ਵਿੱਚ ਕੱਟਿਆ; ਕਦੇ ਨਾ ਕੱਟਿਆ ਹੋਵੇ ਤਾਂ ਉਸ ਮਹੀਨੇ ਤੋਂ "
        "ਜਿਸ ਵਿੱਚ TDS ਬਣਦਾ ਸੀ। ਤੁਹਾਡੀ ਸਟੇਟਮੈਂਟ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਵੱਖਰੀ ਰਹੀ ਹੋਵੇ, ਜਿਵੇਂ ਵਧਾਈ ਗਈ ਹੋਵੇ, ਤਾਂ ਉਹ ਭਰੋ।"]),
          ("ਮਹੀਨੇ ਕਿਵੇਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ", [
        "ਮਹੀਨੇ ਦਾ ਹਿੱਸਾ ਪੂਰਾ ਮਹੀਨਾ ਹੈ: ਧਾਰਾ 398(3)(a) ਵਿੱਚ “every month or part of a month” ਲਿਖਿਆ ਹੈ, ਅਤੇ ਨਿਯਮ 269(b) ਵਿੱਚ “any "
        "fraction of a month shall be deemed to be a full month”।",
        "ਕਿਹੜਾ ਮਹੀਨਾ, ਇਹ ਪਾਠ ਤੈਅ ਨਹੀਂ ਕਰਦਾ। ਇੱਕ ਪੜ੍ਹਤ ਵਿੱਚ ਮਿਆਦ ਜਿਨ੍ਹਾਂ ਕੈਲੰਡਰ ਮਹੀਨਿਆਂ ਨੂੰ ਛੂੰਹਦੀ ਹੈ ਉਹ ਸਾਰੇ ਗਿਣੇ ਜਾਂਦੇ ਹਨ: 31 ਮਈ ਨੂੰ ਬਣਦਾ, "
        "1 ਜੂਨ ਨੂੰ ਕੱਟਿਆ ਤਾਂ 2 ਮਹੀਨੇ। ਦੂਜੀ ਵਿੱਚ ਸ਼ੁਰੂ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਮਹੀਨੇ ਗਿਣੇ ਜਾਂਦੇ ਹਨ: 31 ਮਈ ਤੋਂ 1 ਜੂਨ 1 ਮਹੀਨਾ। ਇਹ ਪੰਨਾ ਕੈਲੰਡਰ ਮਹੀਨੇ "
        "ਲੈਂਦਾ ਹੈ, ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਦੂਜਾ ਨਾ ਚੁਣੋ, ਅਤੇ ਦੂਜੀ ਪੜ੍ਹਤ ਦਾ ਨਤੀਜਾ ਵੀ ਵਿਖਾਉਂਦਾ ਹੈ। ਆਪਣੇ ਅਕਾਊਂਟੈਂਟ ਜਾਂ TRACES ਦੇ ਡਿਫ਼ਾਲਟ ਸਾਰ ਨਾਲ "
        "ਜਾਂਚ ਲਓ।",
        "ਪੂਰਨ-ਅੰਕ: ਨਿਯਮ 269(c) “payable by the assessee” ਵਿਆਜ ਲਈ ਰਕਮ ਨੂੰ ₹100 ਦੇ ਗੁਣਜ ਤੱਕ ਹੇਠਾਂ ਕਰਦਾ ਹੈ। TDS ਦੀ ਪ੍ਰੋਸੈਸਿੰਗ "
        "ਭੁਗਤਾਨਕਰਤਾ 'ਤੇ ਇਸ ਨੂੰ ਲਾਉਂਦੀ ਹੈ ਜਾਂ ਨਹੀਂ, ਇਹ ਪੱਕਾ ਨਹੀਂ, ਇਸ ਲਈ ਪੰਨਾ ਪੂਰੀ ਰਕਮ 'ਤੇ ਹਿਸਾਬ ਲਾਉਂਦਾ ਹੈ ਅਤੇ ਵੱਖਰਾ ਹੋਵੇ ਤਾਂ ਪੂਰਨ-ਅੰਕ ਵਾਲਾ "
        "ਅੰਕੜਾ ਨੋਟ ਵਿੱਚ ਵਿਖਾਉਂਦਾ ਹੈ।",
        "ਸਟੇਟਮੈਂਟ ਦੇਰ ਨਾਲ ਭਰਨ 'ਤੇ ਟੈਕਸ ਅਧਿਕਾਰੀ (Assessing Officer) ₹10,000 ਤੋਂ ₹1,00,000 ਤੱਕ ਜੁਰਮਾਨਾ ਵੀ ਲਾ ਸਕਦਾ ਹੈ "
        "(ਧਾਰਾ 461, ਪੁਰਾਣੀ 271H); TDS, ਫ਼ੀਸ ਅਤੇ ਵਿਆਜ ਭਰ ਕੇ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਦੇ ਇੱਕ ਮਹੀਨੇ ਦੇ ਅੰਦਰ ਸਟੇਟਮੈਂਟ ਭਰ ਦਿਓ ਤਾਂ ਦੇਰੀ ਦਾ ਜੁਰਮਾਨਾ "
        "ਨਹੀਂ।",
        "1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ ਪਹਿਲਾਂ ਬਣਦੇ TDS (ਭੁਗਤਾਨ ਜਾਂ ਕ੍ਰੈਡਿਟ, ਜੋ ਪਹਿਲਾਂ ਹੋਵੇ, 31 ਮਾਰਚ 2026 ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ) 'ਤੇ 1961 ਦਾ ਐਕਟ ਲਾਗੂ ਹੈ "
        "(ਧਾਰਾਵਾਂ 201(1A) ਅਤੇ 234E)।"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "ਛੂਹੇ ਗਏ ਕੈਲੰਡਰ ਮਹੀਨੇ", "months from the start date": "ਸ਼ੁਰੂ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਗਿਣੇ ਮਹੀਨੇ",
    "calendar months": "ਕੈਲੰਡਰ ਮਹੀਨਿਆਂ", "months counted from the start date": "ਸ਼ੁਰੂ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਗਿਣੇ ਮਹੀਨਿਆਂ",
    "for deducting late": "ਦੇਰ ਨਾਲ ਕੱਟਣ ਦਾ", "for not deducting": "ਨਾ ਕੱਟਣ ਦਾ", "for depositing late": "ਦੇਰ ਨਾਲ ਜਮ੍ਹਾਂ ਕਰਨ ਦਾ",
    "late fee": "ਲੇਟ ਫ਼ੀਸ",
    ", the date you deducted it": " (ਜਿਸ ਦਿਨ ਤੁਸੀਂ ਕੱਟਿਆ)", ", the date you deposited it": " (ਜਿਸ ਦਿਨ ਤੁਸੀਂ ਜਮ੍ਹਾਂ ਕੀਤਾ)",
    ", the date of the payee’s return (398(3)(c))": " (ਪਾਉਣ ਵਾਲੇ ਦੀ ਰਿਟਰਨ ਦੀ ਤਾਰੀਖ਼, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS ਦੀ ਰਕਮ",
    "The tax that should have been deducted on this payment": "ਇਸ ਭੁਗਤਾਨ 'ਤੇ ਜਿੰਨਾ ਟੈਕਸ ਕੱਟਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਸੀ",
    "Date it should have been deducted": "ਜਿਸ ਤਾਰੀਖ਼ ਨੂੰ ਕੱਟਣਾ ਸੀ",
    "The date you paid or credited the amount, whichever came first": "ਜਿਸ ਦਿਨ ਤੁਸੀਂ ਰਕਮ ਦਿੱਤੀ ਜਾਂ ਖਾਤੇ ਵਿੱਚ ਪਾਈ, ਜੋ ਪਹਿਲਾਂ ਹੋਇਆ",
    "Did you deduct it?": "ਕੀ ਤੁਸੀਂ ਕੱਟਿਆ?", "Yes, late": "ਹਾਂ, ਦੇਰ ਨਾਲ", "Yes, on time": "ਹਾਂ, ਸਮੇਂ ਸਿਰ", "No, not deducted": "ਨਹੀਂ, ਨਹੀਂ ਕੱਟਿਆ",
    "Date you actually deducted it": "ਜਿਸ ਦਿਨ ਤੁਸੀਂ ਅਸਲ ਵਿੱਚ ਕੱਟਿਆ", "Only if you deducted it late": "ਸਿਰਫ਼ ਉਦੋਂ, ਜਦੋਂ ਤੁਸੀਂ ਦੇਰ ਨਾਲ ਕੱਟਿਆ",
    "Date you deposited it": "ਜਿਸ ਦਿਨ ਤੁਸੀਂ ਜਮ੍ਹਾਂ ਕੀਤਾ", "Or the day you plan to deposit it": "ਜਾਂ ਜਿਸ ਦਿਨ ਜਮ੍ਹਾਂ ਕਰਨ ਦਾ ਇਰਾਦਾ ਹੈ",
    "The statement": "ਸਟੇਟਮੈਂਟ", "Statement or return": "ਸਟੇਟਮੈਂਟ ਜਾਂ ਰਿਟਰਨ",
    "This also sets the deposit due date": "ਇਸੇ ਨਾਲ ਜਮ੍ਹਾਂ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਵੀ ਤੈਅ ਹੁੰਦੀ ਹੈ",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: ਤਿਮਾਹੀ ਸਟੇਟਮੈਂਟ, ਨਿਵਾਸੀਆਂ ਨੂੰ ਭੁਗਤਾਨ (ਪੁਰਾਣਾ 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: ਤਿਮਾਹੀ ਸਟੇਟਮੈਂਟ, ਤਨਖਾਹ (ਪੁਰਾਣਾ 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: ਤਿਮਾਹੀ ਸਟੇਟਮੈਂਟ, ਗ਼ੈਰ-ਨਿਵਾਸੀਆਂ ਨੂੰ ਭੁਗਤਾਨ (ਪੁਰਾਣਾ 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: ਚਲਾਨ-ਕਮ-ਸਟੇਟਮੈਂਟ, ਵਿਅਕਤੀ ਦਾ ਕਿਰਾਇਆ ਜਾਂ ਜਾਇਦਾਦ ਖ਼ਰੀਦ, 194M ਭੁਗਤਾਨ, ਕ੍ਰਿਪਟੋ",
    "Due date of the statement": "ਸਟੇਟਮੈਂਟ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼",
    "Blank: worked out from the Rules for the quarter or month of deduction": "ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਕਟੌਤੀ ਦੀ ਤਿਮਾਹੀ ਜਾਂ ਮਹੀਨੇ ਤੋਂ, ਨਿਯਮਾਂ ਦੇ ਹਿਸਾਬ ਨਾਲ ਕੱਢੀ ਜਾਂਦੀ ਹੈ",
    "Date you filed it": "ਜਿਸ ਦਿਨ ਤੁਸੀਂ ਭਰੀ",
    "Or the day you plan to file it. Blank: no late fee is worked out": "ਜਾਂ ਜਿਸ ਦਿਨ ਭਰਨ ਦਾ ਇਰਾਦਾ ਹੈ। ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਲੇਟ ਫ਼ੀਸ ਨਹੀਂ ਕੱਢੀ ਜਾਂਦੀ",
    "TDS in the whole statement": "ਪੂਰੀ ਸਟੇਟਮੈਂਟ ਦਾ TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "ਫ਼ੀਸ ਇਸ ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੋ ਸਕਦੀ। ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਉੱਪਰ ਦੀ TDS ਰਕਮ",
    "Counting months, and the payee’s own return": "ਮਹੀਨੇ ਕਿਵੇਂ ਗਿਣੀਏ, ਅਤੇ ਪਾਉਣ ਵਾਲੇ ਦੀ ਆਪਣੀ ਰਿਟਰਨ",
    "Count part of a month as": "ਮਹੀਨੇ ਦੇ ਹਿੱਸੇ ਨੂੰ ਕਿਵੇਂ ਗਿਣੀਏ",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ਐਕਟ “every month or part of a month” ਕਹਿੰਦਾ ਹੈ, ਪਰ ਇਹ ਨਹੀਂ ਕਿ ਕਿਹੜਾ ਮਹੀਨਾ। ਕੈਲੰਡਰ ਮਹੀਨਿਆਂ ਨਾਲ ਓਨਾ ਹੀ ਜਾਂ ਵੱਧ ਬਣਦਾ ਹੈ।",
    "Each calendar month touched": "ਛੂਹਿਆ ਗਿਆ ਹਰ ਕੈਲੰਡਰ ਮਹੀਨਾ", "Months from the start date": "ਸ਼ੁਰੂ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਮਹੀਨੇ",
    "Payee filed their return on": "ਪਾਉਣ ਵਾਲੇ ਨੇ ਰਿਟਰਨ ਇਸ ਦਿਨ ਭਰੀ",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "ਸਿਰਫ਼ ਉਦੋਂ, ਜਦੋਂ ਤੁਸੀਂ ਨਹੀਂ ਕੱਟਿਆ, ਅਤੇ ਪਾਉਣ ਵਾਲੇ ਨੇ ਰਿਟਰਨ ਭਰ ਕੇ ਇਹ ਆਮਦਨ ਗਿਣੀ ਅਤੇ ਟੈਕਸ ਭਰਿਆ, ਅਤੇ ਅਕਾਊਂਟੈਂਟ Form 149 ਵਿੱਚ ਇਸ ਦਾ ਸਰਟੀਫ਼ਿਕੇਟ ਦਿੰਦਾ ਹੈ",
    "Interest and fee on this TDS": "ਇਸ TDS 'ਤੇ ਵਿਆਜ ਅਤੇ ਫ਼ੀਸ",
    "Keep a TDS ledger for the year": "ਸਾਲ ਭਰ ਦਾ TDS ਖਾਤਾ ਰੱਖੋ", "Check the TDS rate and limit": "TDS ਦੀ ਦਰ ਅਤੇ ਹੱਦ ਵੇਖੋ",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "ਦਰਾਂ ਲੋਡ ਨਹੀਂ ਹੋਈਆਂ। ਪੰਨਾ ਮੁੜ ਖੋਲ੍ਹੋ।",
    "Enter the TDS amount and the date it should have been deducted.": "TDS ਦੀ ਰਕਮ ਅਤੇ ਉਸ ਨੂੰ ਕੱਟਣ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ।",
    "The TDS amount can’t be below zero.": "TDS ਦੀ ਰਕਮ ਸਿਫ਼ਰ ਤੋਂ ਘੱਟ ਨਹੀਂ ਹੋ ਸਕਦੀ।",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS ਕੱਟਣ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ: ਜਿਸ ਦਿਨ ਤੁਸੀਂ ਰਕਮ ਦਿੱਤੀ ਜਾਂ ਖਾਤੇ ਵਿੱਚ ਪਾਈ, ਜੋ ਪਹਿਲਾਂ ਹੋਇਆ।",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "ਜਿਸ ਦਿਨ ਤੁਸੀਂ ਅਸਲ ਵਿੱਚ TDS ਕੱਟਿਆ ਉਹ ਤਾਰੀਖ਼ ਭਰੋ, ਜਾਂ “ਹਾਂ, ਸਮੇਂ ਸਿਰ” ਜਾਂ “ਨਹੀਂ, ਨਹੀਂ ਕੱਟਿਆ” ਚੁਣੋ।",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "ਕੱਟਣ ਦੀ ਤਾਰੀਖ਼ ਉਸ ਤਾਰੀਖ਼ ਤੋਂ ਪਹਿਲਾਂ ਨਹੀਂ ਹੋ ਸਕਦੀ ਜਿਸ ਦਿਨ ਕੱਟਣਾ ਸੀ। ਪਹਿਲਾਂ ਕੱਟ ਲਿਆ ਹੋਵੇ ਤਾਂ “ਹਾਂ, ਸਮੇਂ ਸਿਰ” ਚੁਣੋ।",
    "Enter the date you deposited the TDS, or the day you plan to.": "ਜਿਸ ਦਿਨ ਤੁਸੀਂ TDS ਜਮ੍ਹਾਂ ਕੀਤਾ, ਜਾਂ ਜਿਸ ਦਿਨ ਜਮ੍ਹਾਂ ਕਰਨ ਦਾ ਇਰਾਦਾ ਹੈ, ਉਹ ਭਰੋ।",
    "The deposit date can’t be before the date you deducted the TDS.": "ਜਮ੍ਹਾਂ ਦੀ ਤਾਰੀਖ਼ TDS ਕੱਟਣ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਪਹਿਲਾਂ ਨਹੀਂ ਹੋ ਸਕਦੀ।",
    "The deposit date can’t be before the date the TDS should have been deducted.": "ਜਮ੍ਹਾਂ ਦੀ ਤਾਰੀਖ਼ ਉਸ ਤਾਰੀਖ਼ ਤੋਂ ਪਹਿਲਾਂ ਨਹੀਂ ਹੋ ਸਕਦੀ ਜਿਸ ਦਿਨ TDS ਕੱਟਣਾ ਸੀ।",
    "No interest or fee <em>on these dates</em>": "<em>ਇਨ੍ਹਾਂ ਤਾਰੀਖ਼ਾਂ 'ਤੇ</em> ਕੋਈ ਵਿਆਜ ਜਾਂ ਫ਼ੀਸ ਨਹੀਂ",
    "No interest or fee on these dates": "ਇਨ੍ਹਾਂ ਤਾਰੀਖ਼ਾਂ 'ਤੇ ਕੋਈ ਵਿਆਜ ਜਾਂ ਫ਼ੀਸ ਨਹੀਂ",
    "No interest or fee on these dates.": "ਇਨ੍ਹਾਂ ਤਾਰੀਖ਼ਾਂ 'ਤੇ ਕੋਈ ਵਿਆਜ ਜਾਂ ਫ਼ੀਸ ਨਹੀਂ।",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS ਸਮੇਂ ਸਿਰ ਕੱਟਿਆ ਅਤੇ ਜਮ੍ਹਾਂ ਕੀਤਾ ਗਿਆ, ਅਤੇ ਸਟੇਟਮੈਂਟ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੱਕ ਭਰੀ ਗਈ।",
    "TDS deducted and deposited on time.": "TDS ਸਮੇਂ ਸਿਰ ਕੱਟਿਆ ਅਤੇ ਜਮ੍ਹਾਂ ਕੀਤਾ ਗਿਆ।",
    "Late statement fee": "ਦੇਰ ਨਾਲ ਭਰੀ ਸਟੇਟਮੈਂਟ ਦੀ ਫ਼ੀਸ", "Days late": "ਕਿੰਨੇ ਦਿਨ ਦੇਰ", "Not entered": "ਨਹੀਂ ਭਰਿਆ",
    "Deposit was due by": "ਜਮ੍ਹਾਂ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼", "Statement was due by": "ਸਟੇਟਮੈਂਟ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "ਸਟੇਟਮੈਂਟ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਵਿਆਜ ਭਰੋ (ਧਾਰਾ 398(3)(b))। ਕੋਈ ਲੇਟ ਫ਼ੀਸ ਵੇਖਣ ਲਈ ਭਰਨ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ।",
    "Should have been deducted on": "ਕੱਟਣਾ ਸੀ ਇਸ ਦਿਨ", "The date of payment or credit, whichever came first": "ਭੁਗਤਾਨ ਜਾਂ ਕ੍ਰੈਡਿਟ ਦੀ ਤਾਰੀਖ਼, ਜੋ ਪਹਿਲਾਂ ਹੋਵੇ",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "ਦੇਰ ਨਾਲ ਕੱਟਣ ਦਾ ਵਿਆਜ, 398(3)(a)(i), ਪੁਰਾਣੀ 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "ਨਾ ਕੱਟਣ ਦਾ ਵਿਆਜ, 398(3)(a)(i), ਪੁਰਾਣੀ 201(1A)",
    "Deducted on time, so nothing is charged": "ਸਮੇਂ ਸਿਰ ਕੱਟਿਆ, ਇਸ ਲਈ ਕੁਝ ਨਹੀਂ ਲੱਗਦਾ",
    "Deposit due date": "ਜਮ੍ਹਾਂ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼",
    "The 7th of the next month after you deducted it (rule 218)": "ਜਿਸ ਮਹੀਨੇ ਤੁਸੀਂ ਕੱਟਿਆ, ਉਸ ਦੇ ਅਗਲੇ ਮਹੀਨੇ ਦੀ 7 ਤਾਰੀਖ਼ (ਨਿਯਮ 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "ਜਿਸ ਮਹੀਨੇ TDS ਬਣਦਾ ਸੀ, ਉਸ ਦੇ ਅਗਲੇ ਮਹੀਨੇ ਦੀ 7 ਤਾਰੀਖ਼ (ਨਿਯਮ 218)",
    "30 April, for March after you deducted it (rule 218)": "ਮਾਰਚ ਵਿੱਚ ਕੱਟੇ TDS ਲਈ 30 ਅਪ੍ਰੈਲ (ਨਿਯਮ 218)",
    "30 April, for March after the TDS fell due (rule 218)": "ਮਾਰਚ ਵਿੱਚ ਬਣਦੇ TDS ਲਈ 30 ਅਪ੍ਰੈਲ (ਨਿਯਮ 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "ਜਿਸ ਮਹੀਨੇ ਤੁਸੀਂ ਕੱਟਿਆ, ਉਸ ਦੇ ਖ਼ਤਮ ਹੋਣ ਤੋਂ 30 ਦਿਨ (ਨਿਯਮ 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "ਜਿਸ ਮਹੀਨੇ TDS ਬਣਦਾ ਸੀ, ਉਸ ਦੇ ਖ਼ਤਮ ਹੋਣ ਤੋਂ 30 ਦਿਨ (ਨਿਯਮ 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "ਦੇਰ ਨਾਲ ਜਮ੍ਹਾਂ ਕਰਨ ਦਾ ਵਿਆਜ, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "ਦੇਰ ਨਾਲ ਜਮ੍ਹਾਂ ਕਰਨ ਦਾ ਵਿਆਜ, 398(3)(a)(ii), ਪੁਰਾਣੀ 201(1A)",
    "Nothing was deducted, so this part does not apply": "ਕੁਝ ਕੱਟਿਆ ਹੀ ਨਹੀਂ ਗਿਆ, ਇਸ ਲਈ ਇਹ ਹਿੱਸਾ ਲਾਗੂ ਨਹੀਂ",
    "Statement due date": "ਸਟੇਟਮੈਂਟ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: ਮਹੀਨਾ ਖ਼ਤਮ ਹੋਣ ਤੋਂ 30 ਦਿਨ (ਨਿਯਮ 219(5))",
    "Late fee, section 427, old 234E": "ਲੇਟ ਫ਼ੀਸ, ਧਾਰਾ 427, ਪੁਰਾਣੀ 234E",
    "Enter the date you filed or plan to file to work it out": "ਇਸ ਨੂੰ ਕੱਢਣ ਲਈ ਭਰਨ ਦੀ ਤਾਰੀਖ਼, ਜਾਂ ਜਿਸ ਦਿਨ ਭਰਨ ਦਾ ਇਰਾਦਾ ਹੈ, ਭਰੋ",
    "Interest and fee in all": "ਕੁੱਲ ਵਿਆਜ ਅਤੇ ਫ਼ੀਸ",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% ਪਾਉਣ ਵਾਲੇ ਦੀ ਰਿਟਰਨ ਤੱਕ ਤਾਂ ਹੀ ਚੱਲਦਾ ਹੈ ਜਦੋਂ ਤੁਹਾਨੂੰ ਡਿਫ਼ਾਲਟਰ (in default) ਨਾ ਮੰਨਿਆ ਜਾਵੇ: ਪਾਉਣ ਵਾਲੇ ਨੇ ਆਮਦਨ ਗਿਣੀ, ਟੈਕਸ ਭਰਿਆ, ਅਤੇ ਅਕਾਊਂਟੈਂਟ "
        "Form 149 ਵਿੱਚ ਇਸ ਦਾ ਸਰਟੀਫ਼ਿਕੇਟ ਦਿੰਦਾ ਹੈ (ਧਾਰਾ 398(2))।",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "ਐਕਟ 1% ਨੂੰ ਉਸ ਤਾਰੀਖ਼ ਤੱਕ ਚਲਾਉਂਦਾ ਹੈ ਜਦੋਂ ਟੈਕਸ “is deducted”। ਜਿੱਥੇ ਕਦੇ ਕੱਟਿਆ ਹੀ ਨਹੀਂ ਗਿਆ, ਅਸੀਂ ਜਮ੍ਹਾਂ ਕਰਨ ਦੀ ਤਾਰੀਖ਼ ਤੱਕ ਗਿਣਦੇ ਹਾਂ। ਇਹ ਪੜ੍ਹਤ "
        "ਪੱਕੀ ਨਹੀਂ; ਪਾਉਣ ਵਾਲੇ ਨੇ ਰਿਟਰਨ ਭਰ ਕੇ ਟੈਕਸ ਚੁਕਾ ਦਿੱਤਾ ਹੋਵੇ, ਤਾਂ ਪਾਉਣ ਵਾਲੇ ਦੀ ਰਿਟਰਨ ਵਾਲਾ ਚੋਣਵਾਂ ਖਾਨਾ ਵੇਖੋ।",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "ਸਟੇਟਮੈਂਟ ਦੀ ਤਾਰੀਖ਼ ਉਸ ਮਹੀਨੇ ਤੋਂ ਚੱਲਦੀ ਹੈ ਜਿਸ ਵਿੱਚ TDS ਬਣਦਾ ਸੀ। ਤੁਹਾਡੀ ਸਟੇਟਮੈਂਟ ਕਿਸੇ ਹੋਰ ਤਾਰੀਖ਼ ਤੱਕ ਬਣਦੀ ਸੀ, ਤਾਂ ਉਹ ਭਰੋ।",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "ਵਿਆਜ ਅਤੇ ਫ਼ੀਸ: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1। ਮਹੀਨੇ ਗਿਣਨ ਦਾ ਤਰੀਕਾ: $2।"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 ਅਤੇ $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "ਦੇਰ ਨਾਲ ਕੱਟਣਾ, $1 ਮਹੀਨਾ"),
    (r"^Depositing late, " + RATE + r" a month$", "ਦੇਰ ਨਾਲ ਜਮ੍ਹਾਂ ਕਰਨਾ, $1 ਮਹੀਨਾ"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>ਜੁਰਮਾਨੇ ਦਾ ਜੋਖਮ।</b> $1 ਤੋਂ ਇੱਕ ਮਹੀਨੇ ਤੋਂ ਵੱਧ ਬਾਅਦ ਭਰੀ, ਇਸ ਲਈ ਟੈਕਸ ਅਧਿਕਾਰੀ (Assessing Officer) $2 ਤੋਂ $3 ਤੱਕ ਦਾ ਜੁਰਮਾਨਾ ਵੀ "
     "ਲਾ ਸਕਦਾ ਹੈ (ਧਾਰਾ 461, ਪੁਰਾਣੀ 271H)।"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>ਦੇਰੀ ਦਾ ਕੋਈ ਜੁਰਮਾਨਾ ਨਹੀਂ</b>, ਜੇ TDS, ਫ਼ੀਸ ਅਤੇ ਵਿਆਜ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਚੁਕਾ ਦਿੱਤੇ ਜਾਣ ਅਤੇ ਤੁਸੀਂ $1 ਤੱਕ ਭਰ ਦਿਓ (ਧਾਰਾ 461(2))।"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 ਤੋਂ $2$3 ਤੱਕ: $4 ($5)। $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 ਨੂੰ ਜਮ੍ਹਾਂ ਕੀਤਾ, ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੱਕ, ਇਸ ਲਈ ਕੁਝ ਨਹੀਂ ਲੱਗਦਾ"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 ਨੂੰ ਜਮ੍ਹਾਂ ਕੀਤਾ, ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੋਂ ਬਾਅਦ, ਇਸ ਲਈ ਵਿਆਜ ਕੱਟਣ ਦੀ ਤਾਰੀਖ਼ $2 ਤੋਂ ਚੱਲਦਾ ਹੈ: $3 ($4)। $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: ਤਿਮਾਹੀ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ (ਨਿਯਮ 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 ਨੂੰ ਭਰੀ, ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੱਕ, ਇਸ ਲਈ ਕੋਈ ਫ਼ੀਸ ਨਹੀਂ"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 ਤੋਂ $2 ਤੱਕ: $3 × $4 = $5, ਕੱਟੇ ਜਾਣਯੋਗ ਟੈਕਸ $6 ਤੱਕ ਸੀਮਤ"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 ਤੋਂ $2 ਤੱਕ: $3 × $4 = $5, $6 ਦੀ ਹੱਦ ਦੇ ਅੰਦਰ"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>ਗਿਣਨ ਦਾ ਦੂਜਾ ਤਰੀਕਾ।</b> $1 ਨਾਲ ਵਿਆਜ $3 ਦੀ ਥਾਂ $2 ਬਣਦਾ ਹੈ ($4), ਕੁੱਲ $5। ਐਕਟ ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਕਿਹੜਾ ਮਹੀਨਾ ਮਤਲਬ ਹੈ।"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 'ਤੇ $1, $4 'ਤੇ $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 'ਤੇ $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "ਜੇ TDS ਨੂੰ ਪਹਿਲਾਂ $1 ਤੱਕ ਹੇਠਾਂ ਪੂਰਨ-ਅੰਕ ਕੀਤਾ ਜਾਵੇ (ਨਿਯਮ 269(c); TDS ਦੇ ਵਿਆਜ ਲਈ ਪੱਕਾ ਨਹੀਂ), ਤਾਂ ਵਿਆਜ $2 ਬਣਦਾ ਹੈ।"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "ਜਮ੍ਹਾਂ ਅਤੇ ਸਟੇਟਮੈਂਟ ਦੀਆਂ ਤਾਰੀਖ਼ਾਂ $1 ਤੋਂ ਚੱਲਦੀਆਂ ਹਨ, ਜਿਸ ਮਹੀਨੇ ਤੁਸੀਂ ਕੱਟਿਆ। ਉਸ ਭੁਗਤਾਨ ਦੀ ਸਟੇਟਮੈਂਟ ਕਿਸੇ ਹੋਰ ਤਾਰੀਖ਼ ਤੱਕ ਬਣਦੀ ਸੀ, ਤਾਂ ਉਹ ਭਰੋ।"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "ਪੂਰੀ ਸਟੇਟਮੈਂਟ ਦਾ TDS ਇਸ TDS ਤੋਂ ਘੱਟ ਨਹੀਂ ਹੋ ਸਕਦਾ, ਇਸ ਲਈ ਹੱਦ $1 ਹੈ।"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "ਇਹ ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਤਹਿਤ $1 ਤੋਂ ਬਣਦੇ TDS ਲਈ ਹੈ। ਜਿੱਥੇ ਭੁਗਤਾਨ ਜਾਂ ਕ੍ਰੈਡਿਟ 31 ਮਾਰਚ 2026 ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਹੋਇਆ, ਉੱਥੇ 1961 ਦਾ ਐਕਟ ਲਾਗੂ ਹੈ (ਧਾਰਾਵਾਂ 201(1A) ਅਤੇ 234E)।"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS ਦੇਰੀ ਦਾ ਵਿਆਜ ਅਤੇ ਫ਼ੀਸ: $1 (ਦੇਰ ਨਾਲ ਕੱਟਣ ਦਾ $2, ਦੇਰ ਨਾਲ ਜਮ੍ਹਾਂ ਕਰਨ ਦਾ $3, ਲੇਟ ਫ਼ੀਸ $4)। TaxBachat 'ਤੇ ਕੱਢਿਆ ਗਿਆ; ਸਲਾਹ ਨਹੀਂ।"),
]
