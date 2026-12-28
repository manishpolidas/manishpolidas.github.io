"""Punjabi page pa/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "ਤੁਹਾਡਾ ਰੁਜ਼ਗਾਰਦਾਤਾ TDS ਵੱਖਰੇ ਢੰਗ ਨਾਲ ਕੱਟ ਸਕਦਾ ਹੈ।"

PAGE = dict(
    name="ਗ੍ਰੈਚੁਇਟੀ ਕੈਲਕੁਲੇਟਰ",
    title=f"ਗ੍ਰੈਚੁਇਟੀ ਕੈਲਕੁਲੇਟਰ ਪੰਜਾਬੀ ਵਿੱਚ, {Y} | {C.SITE_NAME}",
    desc="ਨੌਕਰੀ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਤਾਰੀਖ਼, ਆਖ਼ਰੀ ਕੰਮਕਾਜੀ ਦਿਨ ਅਤੇ ਤਨਖਾਹ ਭਰੋ: ਤੁਹਾਡੀ ਗ੍ਰੈਚੁਇਟੀ ਕਿੰਨੀ ਬਣਦੀ ਹੈ, ਉਸ ਵਿੱਚੋਂ ਕਿੰਨੀ ਟੈਕਸ-ਮੁਕਤ ਹੈ ਅਤੇ ਬਾਕੀ 'ਤੇ ਕਿੰਨਾ ਟੈਕਸ ਲੱਗੇਗਾ।",
    blurb="ਨੌਕਰੀ ਛੱਡਣ 'ਤੇ ਮਿਲਣ ਵਾਲੀ ਗ੍ਰੈਚੁਇਟੀ, ਉਸ ਦਾ ਟੈਕਸ-ਮੁਕਤ ਹਿੱਸਾ ਅਤੇ ਬਾਕੀ 'ਤੇ ਟੈਕਸ।",
    h1="ਗ੍ਰੈਚੁਇਟੀ ਕੈਲਕੁਲੇਟਰ",
    lede="ਨੌਕਰੀ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਤਾਰੀਖ਼, ਆਖ਼ਰੀ ਕੰਮਕਾਜੀ ਦਿਨ ਅਤੇ ਤਨਖਾਹ ਭਰੋ, ਅਤੇ ਵੇਖੋ ਕਿ ਤੁਹਾਡੀ ਗ੍ਰੈਚੁਇਟੀ ਕਿੰਨੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ, ਤੁਸੀਂ ਇਸ ਦੇ ਹੱਕਦਾਰ ਹੋਏ "
         "ਜਾਂ ਨਹੀਂ, ਇਸ ਵਿੱਚੋਂ ਕਿੰਨੀ ਟੈਕਸ-ਮੁਕਤ ਹੈ ਅਤੇ ਬਾਕੀ 'ਤੇ ਕਿੰਨਾ ਟੈਕਸ ਲੱਗੇਗਾ।",
    small=f"ਟੈਕਸ {Y} ਦਾ ਹੈ, ਅਤੇ ਗ੍ਰੈਚੁਇਟੀ ਦਾ ਟੈਕਸਯੋਗ ਹਿੱਸਾ ਤੁਹਾਡੀ ਭਰੀ ਤਨਖਾਹ ਦੇ ਉੱਪਰ ਤਨਖਾਹ ਮੰਨ ਕੇ ਜੋੜਿਆ ਗਿਆ ਹੈ। ਟੈਕਸ-ਮੁਕਤ ਹੱਦ ਮੂਲ ਤਨਖਾਹ ਅਤੇ "
          "ਮਹਿੰਗਾਈ ਭੱਤੇ (DA) ਤੋਂ ਨਿਕਲਦੀ ਹੈ। ਕਾਨੂੰਨੀ ਰਕਮ ਕਿਰਤ ਕੋਡਾਂ (labour codes) ਦੀ ਉਜਰਤ ਤੋਂ ਨਿਕਲਦੀ ਹੈ, ਜੋ ਵੱਧ ਹੋ ਸਕਦੀ ਹੈ। " + SHORT,
    secs=[("ਗ੍ਰੈਚੁਇਟੀ ਕਿਵੇਂ ਨਿਕਲਦੀ ਹੈ", [
        "ਨੌਕਰੀ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਆਖ਼ਰੀ ਕੰਮਕਾਜੀ ਦਿਨ ਤੱਕ ਦੀ ਸੇਵਾ ਗਿਣੋ। ਛੇ ਮਹੀਨੇ ਤੋਂ ਵੱਧ ਦਾ ਅਧੂਰਾ ਸਾਲ ਪੂਰਾ ਸਾਲ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ; ਛੇ ਮਹੀਨੇ ਜਾਂ ਘੱਟ ਛੱਡ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ।",
        "ਆਖ਼ਰੀ ਮਹੀਨੇ ਦੀ ਉਜਰਤ: ਮੂਲ ਤਨਖਾਹ ਅਤੇ ਮਹਿੰਗਾਈ ਭੱਤਾ (DA)। ਕਿਰਤ ਕੋਡਾਂ ਵਿੱਚ, ਜੇ ਬਾਕੀ ਭੱਤੇ (HRA, ਖ਼ਾਸ ਭੱਤਾ ਵਗੈਰਾ) ਕੁੱਲ ਤਨਖਾਹ ਦੇ ਅੱਧੇ ਤੋਂ "
        "ਵੱਧ ਹੋਣ, ਤਾਂ ਵਾਧੂ ਹਿੱਸਾ ਉਜਰਤ ਵਿੱਚ ਵਾਪਸ ਜੋੜਿਆ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਜੋ ਉਜਰਤ ਕੁੱਲ ਤਨਖਾਹ ਦੇ 50% ਤੋਂ ਘੱਟ ਨਾ ਹੋਵੇ।",
        "ਫ਼ਾਰਮੂਲਾ: ਹਰ ਸਾਲ ਲਈ 15 ਦਿਨਾਂ ਦੀ ਉਜਰਤ, ਯਾਨੀ ਮਹੀਨੇ ਦੀ ਉਜਰਤ × 15 ÷ 26 × ਸੇਵਾ ਦੇ ਸਾਲ। 26 ਮਹੀਨੇ ਦੇ ਕੰਮਕਾਜੀ ਦਿਨ ਹਨ।",
        "ਕਾਨੂੰਨੀ ਵੱਧ ਤੋਂ ਵੱਧ ਹੱਦ ₹20 ਲੱਖ ਹੈ। ਰੁਜ਼ਗਾਰਦਾਤਾ ਆਪਣੀ ਮਰਜ਼ੀ ਨਾਲ ਵੱਧ ਦੇ ਸਕਦਾ ਹੈ, ਪਰ ਪੂਰੇ ਕਰੀਅਰ ਵਿੱਚ ₹20 ਲੱਖ ਤੋਂ ਉੱਪਰ ਕੋਈ ਟੈਕਸ-ਛੋਟ ਨਹੀਂ।"]),
          ("ਕੌਣ ਹੱਕਦਾਰ ਹੈ", [
        "ਬਹੁਤੇ ਲੋਕਾਂ ਲਈ ਲਗਾਤਾਰ ਪੰਜ ਸਾਲ ਦੀ ਸੇਵਾ, ਜਦੋਂ ਤੁਸੀਂ ਅਸਤੀਫ਼ਾ ਦਿਓ, ਰਿਟਾਇਰ ਹੋਵੋ ਜਾਂ ਨੌਕਰੀ ਤੋਂ ਕੱਢੇ ਜਾਓ।",
        "ਨਿਸ਼ਚਿਤ ਮਿਆਦ (fixed-term) ਦੇ ਮੁਲਾਜ਼ਮ ਇੱਕ ਸਾਲ ਬਾਅਦ ਹੱਕਦਾਰ ਹਨ: ਸਮਾਜਿਕ ਸੁਰੱਖਿਆ ਕੋਡ, 2020 (21 ਨਵੰਬਰ 2025 ਤੋਂ ਲਾਗੂ) ਉਨ੍ਹਾਂ ਨੂੰ ਕੀਤੀ ਸੇਵਾ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਗ੍ਰੈਚੁਇਟੀ ਦਿੰਦਾ ਹੈ।",
        "ਮੌਤ ਜਾਂ ਅਪਾਹਜਤਾ 'ਤੇ ਕੋਈ ਘੱਟੋ-ਘੱਟ ਸੇਵਾ ਨਹੀਂ: ਗ੍ਰੈਚੁਇਟੀ ਤੁਹਾਨੂੰ ਜਾਂ ਤੁਹਾਡੇ ਨਾਮਜ਼ਦ ਵਿਅਕਤੀ (nominee) ਨੂੰ ਮਿਲਦੀ ਹੈ।",
        "ਗੰਭੀਰ ਦੁਰਵਿਹਾਰ ਲਈ ਬਰਖ਼ਾਸਤਗੀ 'ਤੇ ਗ੍ਰੈਚੁਇਟੀ ਘਟਾਈ ਜਾਂ ਰੋਕੀ ਜਾ ਸਕਦੀ ਹੈ। ਇਹ ਕਾਨੂੰਨੀ ਸਵਾਲ ਹੈ; ਕਿਸੇ ਵਕੀਲ ਨੂੰ ਪੁੱਛੋ।"]),
          ("ਟੈਕਸ ਕਿਵੇਂ ਲੱਗਦਾ ਹੈ", [
        "ਸਰਕਾਰੀ ਮੁਲਾਜ਼ਮ: ਪੂਰੀ ਗ੍ਰੈਚੁਇਟੀ ਟੈਕਸ-ਮੁਕਤ।",
        "ਗ੍ਰੈਚੁਇਟੀ ਕਾਨੂੰਨ ਦੇ ਘੇਰੇ ਵਿੱਚ ਆਉਣ ਵਾਲਾ ਨਿੱਜੀ ਰੁਜ਼ਗਾਰਦਾਤਾ: ਇਨ੍ਹਾਂ ਤਿੰਨਾਂ ਵਿੱਚੋਂ ਸਭ ਤੋਂ ਘੱਟ ਟੈਕਸ-ਮੁਕਤ ਹੈ: ₹20 ਲੱਖ (ਪੂਰੇ ਕਰੀਅਰ ਵਿੱਚ), 15 ÷ 26 × ਆਖ਼ਰੀ ਮਹੀਨੇ ਦੀ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA × ਸਾਲ, ਅਤੇ ਜੋ ਤੁਹਾਨੂੰ ਮਿਲਿਆ।",
        "ਘੇਰੇ ਤੋਂ ਬਾਹਰ ਦਾ ਨਿੱਜੀ ਰੁਜ਼ਗਾਰਦਾਤਾ: ₹20 ਲੱਖ, ਪਿਛਲੇ 10 ਮਹੀਨਿਆਂ ਦੀ ਔਸਤ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA ਦਾ ਅੱਧਾ × ਪੂਰੇ ਕੀਤੇ ਸਾਲ, ਅਤੇ ਜੋ ਮਿਲਿਆ, ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਸਭ ਤੋਂ ਘੱਟ।",
        "ਟੈਕਸ-ਮੁਕਤ ਹਿੱਸਾ ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 19 (ਪੁਰਾਣੀ ਧਾਰਾ 10(10)) ਵਿੱਚ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਤਨਖਾਹ ਤੋਂ ਘਟਦਾ ਹੈ। ਬਾਕੀ ਤੁਹਾਡੀਆਂ ਸਲੈਬ ਦਰਾਂ 'ਤੇ ਤਨਖਾਹ ਵਾਂਗ ਟੈਕਸਯੋਗ ਹੈ। "
        "ਨੌਕਰੀ ਦੌਰਾਨ ਮਿਲੀ ਗ੍ਰੈਚੁਇਟੀ ਪੂਰੀ ਟੈਕਸਯੋਗ ਹੈ।"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "ਤੁਹਾਡੀ ਨੌਕਰੀ",
    "Who is your employer": "ਤੁਹਾਡਾ ਰੁਜ਼ਗਾਰਦਾਤਾ ਕੌਣ ਹੈ",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "ਦੁਕਾਨਾਂ, ਕਾਰਖ਼ਾਨੇ, ਖਾਣਾਂ, ਬਾਗ਼ਾਨ, ਬੰਦਰਗਾਹਾਂ, ਰੇਲਵੇ ਅਤੇ 10 ਜਾਂ ਵੱਧ ਮੁਲਾਜ਼ਮਾਂ ਵਾਲੇ ਬਹੁਤੇ ਅਦਾਰੇ ਇਸ ਦੇ ਘੇਰੇ ਵਿੱਚ ਹਨ। ਪੱਕਾ ਨਾ ਹੋਵੇ ਤਾਂ ਪਹਿਲੀ ਚੋਣ ਚੁਣੋ।",
    "A private employer covered by the gratuity law": "ਗ੍ਰੈਚੁਇਟੀ ਕਾਨੂੰਨ ਦੇ ਘੇਰੇ ਵਿੱਚ ਆਉਣ ਵਾਲਾ ਨਿੱਜੀ ਰੁਜ਼ਗਾਰਦਾਤਾ",
    "A private employer not covered by it": "ਇਸ ਕਾਨੂੰਨ ਦੇ ਘੇਰੇ ਤੋਂ ਬਾਹਰ ਦਾ ਨਿੱਜੀ ਰੁਜ਼ਗਾਰਦਾਤਾ",
    "Government (central, state or local body)": "ਸਰਕਾਰੀ (ਕੇਂਦਰ, ਰਾਜ ਜਾਂ ਸਥਾਨਕ ਸੰਸਥਾ)",
    "How your service ends": "ਤੁਹਾਡੀ ਸੇਵਾ ਕਿਵੇਂ ਖ਼ਤਮ ਹੁੰਦੀ ਹੈ",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "ਜੇ ਤੁਸੀਂ ਹਾਲੇ ਨੌਕਰੀ ਵਿੱਚ ਹੋ, ਤਾਂ ਸਿਰਫ਼ ਮਿਲੀ ਗ੍ਰੈਚੁਇਟੀ ਭਰਨੀ ਹੈ, “ਤੁਹਾਨੂੰ ਅਸਲ ਵਿੱਚ ਕਿੰਨਾ ਮਿਲਿਆ” ਦੇ ਹੇਠਾਂ।",
    "Resignation, retirement or termination": "ਅਸਤੀਫ਼ਾ, ਰਿਟਾਇਰਮੈਂਟ ਜਾਂ ਨੌਕਰੀ ਤੋਂ ਕੱਢਿਆ ਜਾਣਾ",
    "A fixed-term contract ends": "ਨਿਸ਼ਚਿਤ ਮਿਆਦ (fixed-term) ਦਾ ਇਕਰਾਰਨਾਮਾ ਖ਼ਤਮ ਹੋਣਾ",
    "Death or disablement": "ਮੌਤ ਜਾਂ ਅਪਾਹਜਤਾ",
    "Still working (paid during the job)": "ਹਾਲੇ ਨੌਕਰੀ ਵਿੱਚ (ਨੌਕਰੀ ਦੌਰਾਨ ਮਿਲੀ)",
    "Date you joined": "ਨੌਕਰੀ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਤਾਰੀਖ਼",
    "Your last working day": "ਤੁਹਾਡਾ ਆਖ਼ਰੀ ਕੰਮਕਾਜੀ ਦਿਨ",
    "The gratuity runs to the end of this day": "ਗ੍ਰੈਚੁਇਟੀ ਇਸ ਦਿਨ ਦੇ ਅੰਤ ਤੱਕ ਗਿਣੀ ਜਾਂਦੀ ਹੈ",
    "Your pay each month": "ਤੁਹਾਡੀ ਮਹੀਨੇ ਦੀ ਤਨਖਾਹ",
    "Per month, in the last month you were paid": "ਮਹੀਨੇ ਦੀ, ਜਿਸ ਆਖ਼ਰੀ ਮਹੀਨੇ ਦੀ ਤਨਖਾਹ ਮਿਲੀ",
    "Dearness allowance": "ਮਹਿੰਗਾਈ ਭੱਤਾ (DA)",
    "Per month, if your pay has it": "ਮਹੀਨੇ ਦਾ, ਜੇ ਤੁਹਾਡੀ ਤਨਖਾਹ ਵਿੱਚ ਹੈ",
    "Total monthly pay, all allowances included": "ਮਹੀਨੇ ਦੀ ਕੁੱਲ ਤਨਖਾਹ, ਸਾਰੇ ਭੱਤੇ ਮਿਲਾ ਕੇ",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "ਮੂਲ ਤਨਖਾਹ, DA, HRA, ਖ਼ਾਸ ਭੱਤਾ, ਰੁਜ਼ਗਾਰਦਾਤਾ ਦਾ PF ਅਤੇ ਬਾਕੀ ਸਭ, ਕਿਸੇ ਕਟੌਤੀ ਤੋਂ ਪਹਿਲਾਂ। ਹੇਠਾਂ ਦੇ 50% ਨਿਯਮ ਲਈ।",
    "Apply the 50% rule of the labour codes": "ਕਿਰਤ ਕੋਡਾਂ (labour codes) ਦਾ 50% ਨਿਯਮ ਲਾਗੂ ਕਰੋ",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "ਕੋਡਾਂ ਵਿੱਚ ਗ੍ਰੈਚੁਇਟੀ ਕੱਢਦੇ ਸਮੇਂ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA ਤੁਹਾਡੀ ਕੁੱਲ ਤਨਖਾਹ ਦਾ ਘੱਟੋ-ਘੱਟ ਅੱਧਾ ਹੋਣੇ ਚਾਹੀਦੇ ਹਨ। ਸਿਰਫ਼ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA ਲੈਣ ਲਈ ਨਿਸ਼ਾਨ ਹਟਾਓ।",
    "Average monthly basic and DA of the last 10 months": "ਪਿਛਲੇ 10 ਮਹੀਨਿਆਂ ਦੀ ਔਸਤ ਮਹੀਨਾਵਾਰ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "ਸਿਰਫ਼ ਕਾਨੂੰਨ ਦੇ ਘੇਰੇ ਤੋਂ ਬਾਹਰ ਦੇ ਰੁਜ਼ਗਾਰਦਾਤਿਆਂ ਲਈ। ਇਸ ਮਹੀਨੇ ਦੀ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA ਲੈਣ ਲਈ ਖਾਲੀ ਛੱਡੋ।",
    "What you actually received, and earlier gratuity": "ਤੁਹਾਨੂੰ ਅਸਲ ਵਿੱਚ ਕਿੰਨਾ ਮਿਲਿਆ, ਅਤੇ ਪਹਿਲਾਂ ਦੀ ਗ੍ਰੈਚੁਇਟੀ",
    "Gratuity your employer paid or offered": "ਰੁਜ਼ਗਾਰਦਾਤਾ ਦੀ ਦਿੱਤੀ ਜਾਂ ਪੇਸ਼ ਕੀਤੀ ਗ੍ਰੈਚੁਇਟੀ",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "ਇੱਥੇ ਨਿਕਲੀ ਰਕਮ ਲੈਣ ਲਈ ਖਾਲੀ ਛੱਡੋ। ਸਰਕਾਰੀ ਮੁਲਾਜ਼ਮ ਇਹ ਜ਼ਰੂਰ ਭਰਨ।",
    "Gratuity already treated as tax-free earlier in your career": "ਕਰੀਅਰ ਵਿੱਚ ਪਹਿਲਾਂ ਟੈਕਸ-ਮੁਕਤ ਮੰਨੀ ਜਾ ਚੁੱਕੀ ਗ੍ਰੈਚੁਇਟੀ",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "ਪਿਛਲੇ ਰੁਜ਼ਗਾਰਦਾਤਿਆਂ ਤੋਂ। ₹20 ਲੱਖ ਦੀ ਹੱਦ ਪੂਰੇ ਕਰੀਅਰ ਲਈ ਹੈ।",
    "Your tax this year": "ਇਸ ਸਾਲ ਤੁਹਾਡਾ ਟੈਕਸ",
    "Your other salary this year": "ਇਸ ਸਾਲ ਤੁਹਾਡੀ ਬਾਕੀ ਤਨਖਾਹ",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "ਇਸ ਟੈਕਸ ਸਾਲ ਵਿੱਚ ਸਾਰੇ ਰੁਜ਼ਗਾਰਦਾਤਿਆਂ ਤੋਂ ਕੁੱਲ ਤਨਖਾਹ, ਮਿਆਰੀ ਕਟੌਤੀ ਤੋਂ ਪਹਿਲਾਂ, ਗ੍ਰੈਚੁਇਟੀ ਛੱਡ ਕੇ। ਜਿਨ੍ਹਾਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਤੁਸੀਂ ਕੰਮ ਕਰ ਚੁੱਕੇ ਹੋ ਉਨ੍ਹਾਂ ਦੀ ਤਨਖਾਹ ਵੀ ਜੋੜੋ।",
    "Over 60 or 80 changes the old regime only": "60 ਜਾਂ 80 ਤੋਂ ਉੱਪਰ ਦੀ ਉਮਰ ਸਿਰਫ਼ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ ਬਦਲਦੀ ਹੈ",
    "Other income and deductions": "ਹੋਰ ਆਮਦਨ ਅਤੇ ਕਟੌਤੀਆਂ",
    "Interest, rent after 30%, and so on": "ਵਿਆਜ, 30% ਘਟਾਉਣ ਤੋਂ ਬਾਅਦ ਕਿਰਾਇਆ, ਵਗੈਰਾ",
    "Deductions in the old regime": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਕਟੌਤੀਆਂ",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D ਅਤੇ ਬਾਕੀ; ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਇਹ ਨਹੀਂ ਗਿਣੀਆਂ ਜਾਂਦੀਆਂ",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D ਅਤੇ ਬਾਕੀ (ਹੁਣ ਧਾਰਾ 123 ਤੋਂ 154); ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਇਹ ਨਹੀਂ ਗਿਣੀਆਂ ਜਾਂਦੀਆਂ",  # R62 section numbers: add-only
    "Work out your full and final settlement": "ਆਪਣਾ ਫ਼ੁੱਲ ਐਂਡ ਫ਼ਾਈਨਲ ਸੈਟਲਮੈਂਟ (ਨੌਕਰੀ ਛੱਡਣ 'ਤੇ ਆਖ਼ਰੀ ਹਿਸਾਬ) ਕੱਢੋ",
    "Leave encashment calculator": "ਛੁੱਟੀ ਨਕਦੀਕਰਨ (leave encashment) ਕੈਲਕੁਲੇਟਰ",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ਗ੍ਰੈਚੁਇਟੀ ਵੇਖਣ ਲਈ ਨੌਕਰੀ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਤਾਰੀਖ਼ ਅਤੇ ਆਖ਼ਰੀ ਦਿਨ ਭਰੋ।",
    "Enter the date you joined and your last working day.": "ਨੌਕਰੀ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਤਾਰੀਖ਼ ਅਤੇ ਆਖ਼ਰੀ ਕੰਮਕਾਜੀ ਦਿਨ ਭਰੋ।",
    "Now enter your last working day to see your gratuity.": "ਹੁਣ ਗ੍ਰੈਚੁਇਟੀ ਵੇਖਣ ਲਈ ਆਪਣਾ ਆਖ਼ਰੀ ਕੰਮਕਾਜੀ ਦਿਨ ਭਰੋ।",
    "Your last working day must be on or after the day you joined.": "ਆਖ਼ਰੀ ਕੰਮਕਾਜੀ ਦਿਨ ਨੌਕਰੀ ਸ਼ੁਰੂ ਕਰਨ ਦੇ ਦਿਨ ਜਾਂ ਉਸ ਤੋਂ ਬਾਅਦ ਦਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।",
    "Enter your monthly basic pay.": "ਆਪਣੀ ਮਹੀਨਾਵਾਰ ਮੂਲ ਤਨਖਾਹ ਭਰੋ।",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "ਨੌਕਰੀ ਦੌਰਾਨ ਮਿਲੀ ਗ੍ਰੈਚੁਇਟੀ “ਤੁਹਾਨੂੰ ਅਸਲ ਵਿੱਚ ਕਿੰਨਾ ਮਿਲਿਆ” ਦੇ ਹੇਠਾਂ ਭਰੋ।",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "ਤੁਹਾਨੂੰ ਮਿਲੀ ਗ੍ਰੈਚੁਇਟੀ ਭਰੋ। ਸਰਕਾਰੀ ਗ੍ਰੈਚੁਇਟੀ ਤੁਹਾਡੇ ਸੇਵਾ ਨਿਯਮਾਂ ਨਾਲ ਤੈਅ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਇਹ ਪੰਨਾ ਉਸ ਨੂੰ ਨਹੀਂ ਕੱਢ ਸਕਦਾ।",
    "Gratuity paid": "ਮਿਲੀ ਗ੍ਰੈਚੁਇਟੀ", "Gratuity received": "ਮਿਲੀ ਗ੍ਰੈਚੁਇਟੀ",
    "Tax-free": "ਟੈਕਸ-ਮੁਕਤ", "Taxable": "ਟੈਕਸਯੋਗ", "Extra tax this year": "ਇਸ ਸਾਲ ਦਾ ਵਾਧੂ ਟੈਕਸ", "You keep": "ਤੁਹਾਡੇ ਹੱਥ ਵਿੱਚ",
    "Your service": "ਤੁਹਾਡੀ ਸੇਵਾ", "Years counted": "ਗਿਣੇ ਗਏ ਸਾਲ",
    "A part year over six months counts as a full year": "ਛੇ ਮਹੀਨੇ ਤੋਂ ਵੱਧ ਦਾ ਅਧੂਰਾ ਸਾਲ ਪੂਰਾ ਸਾਲ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ",
    "Completed years only": "ਸਿਰਫ਼ ਪੂਰੇ ਕੀਤੇ ਸਾਲ",
    "Monthly wages": "ਮਹੀਨੇ ਦੀ ਉਜਰਤ (wages)", "Average monthly salary": "ਔਸਤ ਮਹੀਨਾਵਾਰ ਤਨਖਾਹ",
    "Last 10 months’ basic and DA": "ਪਿਛਲੇ 10 ਮਹੀਨਿਆਂ ਦੀ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA",
    "Gratuity by the formula": "ਫ਼ਾਰਮੂਲੇ ਨਾਲ ਗ੍ਰੈਚੁਇਟੀ",
    "Ceiling": "ਵੱਧ ਤੋਂ ਵੱਧ ਹੱਦ", "The legal ceiling is ₹20 lakh": "ਕਾਨੂੰਨੀ ਵੱਧ ਤੋਂ ਵੱਧ ਹੱਦ ₹20 ਲੱਖ ਹੈ",
    "You have not qualified yet": "ਤੁਸੀਂ ਹਾਲੇ ਹੱਕਦਾਰ ਨਹੀਂ ਹੋਏ",
    "As above": "ਉੱਪਰ ਵਾਂਗ", "The amount you entered": "ਤੁਹਾਡੀ ਭਰੀ ਰਕਮ", "As you entered it": "ਜਿਵੇਂ ਤੁਸੀਂ ਭਰਿਆ",
    "Limit for tax-free": "ਟੈਕਸ-ਮੁਕਤ ਦੀ ਹੱਦ", "₹20 lakh over your career": "ਪੂਰੇ ਕਰੀਅਰ ਵਿੱਚ ₹20 ਲੱਖ",
    "Tax-free formula amount": "ਟੈਕਸ-ਮੁਕਤ ਫ਼ਾਰਮੂਲੇ ਦੀ ਰਕਮ",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA × ਸਾਲ",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × ਔਸਤ ਤਨਖਾਹ × ਪੂਰੇ ਕੀਤੇ ਸਾਲ",
    "Tax-free part": "ਟੈਕਸ-ਮੁਕਤ ਹਿੱਸਾ",
    "The least of the limit, the formula amount and the amount paid": "ਹੱਦ, ਫ਼ਾਰਮੂਲੇ ਦੀ ਰਕਮ ਅਤੇ ਮਿਲੀ ਰਕਮ ਵਿੱਚੋਂ ਸਭ ਤੋਂ ਘੱਟ",
    "Taxable part": "ਟੈਕਸਯੋਗ ਹਿੱਸਾ", "Added to your salary": "ਤੁਹਾਡੀ ਤਨਖਾਹ ਵਿੱਚ ਜੁੜਦਾ ਹੈ",
    "Extra tax": "ਵਾਧੂ ਟੈਕਸ",
    "Tax with the gratuity less tax without it, cess included": "ਗ੍ਰੈਚੁਇਟੀ ਸਮੇਤ ਟੈਕਸ ਘਟਾਓ ਉਸ ਤੋਂ ਬਿਨਾਂ ਟੈਕਸ, ਸੈੱਸ (cess) ਸਮੇਤ",
    "Your gratuity": "ਤੁਹਾਡੀ ਗ੍ਰੈਚੁਇਟੀ", "Tax-free part plus taxable part": "ਟੈਕਸ-ਮੁਕਤ ਹਿੱਸਾ ਜੋੜ ਟੈਕਸਯੋਗ ਹਿੱਸਾ",
    "No gratuity is due yet": "ਹਾਲੇ ਕੋਈ ਗ੍ਰੈਚੁਇਟੀ ਨਹੀਂ ਬਣਦੀ",
    "Government employees pay no tax on gratuity, under both regimes.": "ਸਰਕਾਰੀ ਮੁਲਾਜ਼ਮ ਗ੍ਰੈਚੁਇਟੀ 'ਤੇ ਕਿਸੇ ਵੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਕੋਈ ਟੈਕਸ ਨਹੀਂ ਦਿੰਦੇ।",
    "Tax on it": "ਇਸ 'ਤੇ ਟੈਕਸ", "All of it for government staff": "ਸਰਕਾਰੀ ਮੁਲਾਜ਼ਮਾਂ ਲਈ ਪੂਰੀ",
    "None while you are still in the job": "ਨੌਕਰੀ ਦੌਰਾਨ ਕੁਝ ਨਹੀਂ", "All of it, added to your salary": "ਪੂਰੀ, ਤੁਹਾਡੀ ਤਨਖਾਹ ਵਿੱਚ ਜੁੜਦੀ ਹੈ",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“ਨੌਕਰੀ ਦੌਰਾਨ ਮਿਲੀ ਗ੍ਰੈਚੁਇਟੀ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।” ਇਸ ਲਈ ਪੂਰੀ ਰਕਮ 'ਤੇ ਤਨਖਾਹ ਵਾਂਗ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>ਹਾਲੇ ਨੌਕਰੀ ਵਿੱਚ।</b> ਪੰਜ ਸਾਲ ਦੀ ਸੇਵਾ ਦੀ ਸ਼ਰਤ, 15 ਦਿਨਾਂ ਦਾ ਫ਼ਾਰਮੂਲਾ ਅਤੇ ₹20 ਲੱਖ ਦੀ ਹੱਦ ਨੌਕਰੀ ਛੱਡਣ 'ਤੇ ਮਿਲੀ ਗ੍ਰੈਚੁਇਟੀ 'ਤੇ ਲਾਗੂ ਹੁੰਦੇ ਹਨ, ਇਸ ਲਈ ਇੱਥੇ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਹੋਈ।",
    "Still in the job.": "ਹਾਲੇ ਨੌਕਰੀ ਵਿੱਚ।",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "ਪੰਜ ਸਾਲ ਦੀ ਸੇਵਾ ਦੀ ਸ਼ਰਤ, 15 ਦਿਨਾਂ ਦਾ ਫ਼ਾਰਮੂਲਾ ਅਤੇ ₹20 ਲੱਖ ਦੀ ਹੱਦ ਨੌਕਰੀ ਛੱਡਣ 'ਤੇ ਮਿਲੀ ਗ੍ਰੈਚੁਇਟੀ 'ਤੇ ਲਾਗੂ ਹੁੰਦੇ ਹਨ, ਇਸ ਲਈ ਇੱਥੇ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਹੋਈ।",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>ਨਿਸ਼ਚਿਤ ਮਿਆਦ ਦਾ ਇਕਰਾਰਨਾਮਾ।</b> ਸਮਾਜਿਕ ਸੁਰੱਖਿਆ ਕੋਡ ਵਿੱਚ ਗ੍ਰੈਚੁਇਟੀ ਇੱਕ ਸਾਲ ਬਾਅਦ ਬਣਦੀ ਹੈ, ਤੁਹਾਡੀ ਸੇਵਾ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ।",
    "Fixed-term contract.": "ਨਿਸ਼ਚਿਤ ਮਿਆਦ ਦਾ ਇਕਰਾਰਨਾਮਾ।",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "ਸਮਾਜਿਕ ਸੁਰੱਖਿਆ ਕੋਡ ਵਿੱਚ ਗ੍ਰੈਚੁਇਟੀ ਇੱਕ ਸਾਲ ਬਾਅਦ ਬਣਦੀ ਹੈ, ਤੁਹਾਡੀ ਸੇਵਾ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ।",
    "The 50% rule.": "50% ਨਿਯਮ।", "Ceiling.": "ਵੱਧ ਤੋਂ ਵੱਧ ਹੱਦ।",
    "less than a day": "ਇੱਕ ਦਿਨ ਤੋਂ ਘੱਟ",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 ਸਾਲ"),
    (r"^(\d+) days?$", "$1 ਦਿਨ"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 ਤੋਂ $2 ਤੱਕ, ਆਖ਼ਰੀ ਦਿਨ ਮਿਲਾ ਕੇ"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "ਮਹੀਨੇ ਦੀ ਉਜਰਤ × 15 ÷ 26 × $1 ਸਾਲ"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "ਔਸਤ ਮਹੀਨਾਵਾਰ ਤਨਖਾਹ × 15 ÷ 30 × $1 ਪੂਰੇ ਕੀਤੇ ਸਾਲ"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA $1 ਤੁਹਾਡੀ ਕੁੱਲ ਤਨਖਾਹ ਦੇ ਅੱਧੇ ਤੋਂ ਘੱਟ ਹੈ, ਇਸ ਲਈ ਉਜਰਤ $2 ਦਾ 50% ਹੈ"),
    (r"^You need (\d+) years of service for this kind of exit$", "ਇਸ ਤਰ੍ਹਾਂ ਸੇਵਾ ਖ਼ਤਮ ਹੋਣ 'ਤੇ $1 ਸਾਲ ਦੀ ਸੇਵਾ ਚਾਹੀਦੀ ਹੈ"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "ਪੂਰੇ ਕਰੀਅਰ ਵਿੱਚ ₹20 ਲੱਖ, ਘਟਾਓ ਪਹਿਲਾਂ ਵਰਤੇ $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "ਤੁਹਾਡੀ ਗ੍ਰੈਚੁਇਟੀ: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "ਇਸ ਗ੍ਰੈਚੁਇਟੀ ਦੇ ਪੂਰੇ $1$2$3 'ਤੇ ਟੈਕਸ ਲੱਗੇਗਾ"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "ਤੁਹਾਡੀ $1$2$3 ਦੀ ਗ੍ਰੈਚੁਇਟੀ ਪੂਰੀ ਟੈਕਸ-ਮੁਕਤ ਹੈ"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "ਨੌਕਰੀ ਦੌਰਾਨ ਮਿਲੀ ਗ੍ਰੈਚੁਇਟੀ ਦਾ ਕੋਈ ਹਿੱਸਾ ਟੈਕਸ-ਮੁਕਤ ਨਹੀਂ। ਇਹ ਤੁਹਾਡੀ ਤਨਖਾਹ ਵਿੱਚ ਜੁੜਦੀ ਹੈ, ਅਤੇ ਇਸ 'ਤੇ ਲਗਭਗ $1 ਟੈਕਸ ਲੱਗਦਾ ਹੈ।"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 ਟੈਕਸ-ਮੁਕਤ ਹੈ ਅਤੇ $2 'ਤੇ ਟੈਕਸ ਲੱਗੇਗਾ, ਲਗਭਗ $3। ਗਿਣੀ ਗਈ ਸੇਵਾ: $4।"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "ਪੂਰੀ ਟੈਕਸ-ਮੁਕਤ ਹੈ। ਗਿਣੀ ਗਈ ਸੇਵਾ: $1।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "ਤੁਹਾਡੀ ਸੇਵਾ $1 ਦੀ ਹੈ, ਅਤੇ ਇਸ ਤਰ੍ਹਾਂ ਸੇਵਾ ਖ਼ਤਮ ਹੋਣ 'ਤੇ $2 ਸਾਲ ਚਾਹੀਦੇ ਹਨ। ਆਖ਼ਰੀ ਦਿਨ ਤੱਕ ਫ਼ਾਰਮੂਲੇ ਨਾਲ $3 ਬਣਦੇ। ਤੁਸੀਂ ਨੇੜੇ ਹੋ; HR ਨੂੰ ਪੁੱਛੋ ਕਿ ਕੀ ਉਹ ਤੁਹਾਡੀ ਸੇਵਾ ਪੰਜ ਸਾਲ ਗਿਣਦੇ ਹਨ।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "ਤੁਹਾਡੀ ਸੇਵਾ $1 ਦੀ ਹੈ, ਅਤੇ ਇਸ ਤਰ੍ਹਾਂ ਸੇਵਾ ਖ਼ਤਮ ਹੋਣ 'ਤੇ $2 ਸਾਲ ਚਾਹੀਦੇ ਹਨ। ਆਖ਼ਰੀ ਦਿਨ ਤੱਕ ਫ਼ਾਰਮੂਲੇ ਨਾਲ $3 ਬਣਦੇ।"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ਟੈਕਸ, ਟੈਕਸਯੋਗ ਹਿੱਸੇ ਸਮੇਤ ਅਤੇ ਉਸ ਤੋਂ ਬਿਨਾਂ ਤੁਹਾਡੇ $1 ਦੇ ਟੈਕਸ ਦਾ ਫ਼ਰਕ ਹੈ, $2 ਪ੍ਰਣਾਲੀ ਦੀਆਂ ਦਰਾਂ 'ਤੇ। " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ਟੈਕਸ, ਇਸ ਸਮੇਤ ਅਤੇ ਇਸ ਤੋਂ ਬਿਨਾਂ ਤੁਹਾਡੇ $1 ਦੇ ਟੈਕਸ ਦਾ ਫ਼ਰਕ ਹੈ, $2 ਪ੍ਰਣਾਲੀ ਦੀਆਂ ਦਰਾਂ 'ਤੇ। " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% ਨਿਯਮ।</b> ਤੁਹਾਡੀ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA ਕੁੱਲ ਤਨਖਾਹ ਦੇ ਅੱਧੇ ਤੋਂ ਘੱਟ ਹੈ, ਇਸ ਲਈ ਕਿਰਤ ਕੋਡ ਤੁਹਾਡੀ ਉਜਰਤ ਵਧਾ ਕੇ $1 ਕਰ ਦਿੰਦੇ ਹਨ। "
     "ਟੈਕਸ-ਮੁਕਤ ਹਿੱਸਾ ਫਿਰ ਵੀ ਸਿਰਫ਼ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA ($2) ਤੋਂ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ, ਇਸ ਲਈ ਗ੍ਰੈਚੁਇਟੀ ਦਾ $3 ਟੈਕਸਯੋਗ ਹੈ।"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "ਤੁਹਾਡੀ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA ਕੁੱਲ ਤਨਖਾਹ ਦੇ ਅੱਧੇ ਤੋਂ ਘੱਟ ਹੈ, ਇਸ ਲਈ ਕਿਰਤ ਕੋਡ ਤੁਹਾਡੀ ਉਜਰਤ ਵਧਾ ਕੇ $1 ਕਰ ਦਿੰਦੇ ਹਨ। "
     "ਟੈਕਸ-ਮੁਕਤ ਹਿੱਸਾ ਫਿਰ ਵੀ ਸਿਰਫ਼ ਮੂਲ ਤਨਖਾਹ ਅਤੇ DA ($2) ਤੋਂ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ, ਇਸ ਲਈ ਗ੍ਰੈਚੁਇਟੀ ਦਾ $3 ਟੈਕਸਯੋਗ ਹੈ।"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>ਵੱਧ ਤੋਂ ਵੱਧ ਹੱਦ।</b> ਫ਼ਾਰਮੂਲੇ ਨਾਲ $1 ਬਣਦੇ ਹਨ, ਪਰ ਕਾਨੂੰਨ ਵਿੱਚ ਗ੍ਰੈਚੁਇਟੀ ₹20 ਲੱਖ ਤੱਕ ਸੀਮਤ ਹੈ। ਰੁਜ਼ਗਾਰਦਾਤਾ ਇਸ ਤੋਂ ਉੱਪਰ ਜੋ ਦੇਵੇ ਉਹ ਉਸ ਦੀ ਮਰਜ਼ੀ ਹੈ, ਅਤੇ ਉਸ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "ਫ਼ਾਰਮੂਲੇ ਨਾਲ $1 ਬਣਦੇ ਹਨ, ਪਰ ਕਾਨੂੰਨ ਵਿੱਚ ਗ੍ਰੈਚੁਇਟੀ ₹20 ਲੱਖ ਤੱਕ ਸੀਮਤ ਹੈ। ਰੁਜ਼ਗਾਰਦਾਤਾ ਇਸ ਤੋਂ ਉੱਪਰ ਜੋ ਦੇਵੇ ਉਹ ਉਸ ਦੀ ਮਰਜ਼ੀ ਹੈ, ਅਤੇ ਉਸ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "ਮੇਰੀ ਗ੍ਰੈਚੁਇਟੀ $1 ਬਣਦੀ ਹੈ, ਜਿਸ ਵਿੱਚੋਂ $2 ਟੈਕਸ-ਮੁਕਤ ਹੈ।"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "ਨੌਕਰੀ ਦੌਰਾਨ ਮਿਲੀ ਮੇਰੀ ਗ੍ਰੈਚੁਇਟੀ $1 ਹੈ, ਪੂਰੀ ਟੈਕਸਯੋਗ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>ਇੱਕ ਸਾਲ ਤੋਂ ਘੱਟ ਦੀ ਗੱਲ ਤੈਅ ਨਹੀਂ।</b> ਨਿਸ਼ਚਿਤ ਮਿਆਦ ਪੂਰੀ ਹੋਣ 'ਤੇ ਧਾਰਾ 53 ਪੰਜ ਸਾਲ ਦੀ ਸ਼ਰਤ ਹਟਾਉਂਦੀ ਹੈ ਅਤੇ ਇੱਕ ਸਾਲ ਦੀ ਕੋਈ ਘੱਟੋ-ਘੱਟ ਮਿਆਦ ਨਹੀਂ ਦੱਸਦੀ। ਪਰ ਸਰਕਾਰੀ ਪ੍ਰੈੱਸ ਨੋਟ ਕਹਿੰਦੇ ਹਨ ਕਿ ਗ੍ਰੈਚੁਇਟੀ “ਇੱਕ ਸਾਲ ਦੀ ਲਗਾਤਾਰ ਸੇਵਾ ਤੋਂ ਬਾਅਦ” ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ। ਰੁਜ਼ਗਾਰਦਾਤਾ ਨਾਂਹ ਕਰ ਸਕਦਾ ਹੈ; ਉਸ ਤੋਂ ਕਾਰਨ ਲਿਖਤੀ ਮੰਗੋ।",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "ਇਹ ਉਸ ਲਿਖਤੀ ਇਕਰਾਰਨਾਮੇ ਲਈ ਹੈ ਜੋ ਆਪਣੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੱਕ ਚੱਲਿਆ। ਤੁਸੀਂ ਪਹਿਲਾਂ ਅਸਤੀਫ਼ਾ ਦਿੱਤਾ ਹੋਵੇ, ਤਾਂ ਪੰਜ ਸਾਲ ਦੀ ਸ਼ਰਤ ਫਿਰ ਵੀ ਲੱਗ ਸਕਦੀ ਹੈ।",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "ਕੋਡ ਸਾਫ਼ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਅਧੂਰਾ ਸਾਲ ਕਿਵੇਂ ਗਿਣੀਏ, ਇਸ ਲਈ ਇਸ ਨੂੰ ਅੰਦਾਜ਼ਾ ਮੰਨੋ। ਇਸ ਪੰਨੇ 'ਤੇ ਦਿਖਾਇਆ ਟੈਕਸ ਮੁੱਖ ਨਤੀਜੇ 'ਤੇ ਹੈ, ਇਸ ਅੰਕੜੇ 'ਤੇ ਨਹੀਂ।",
    "Contract ended, death, still working, government job":
        "ਇਕਰਾਰਨਾਮਾ ਖ਼ਤਮ, ਮੌਤ, ਹਾਲੇ ਨੌਕਰੀ ਵਿੱਚ, ਸਰਕਾਰੀ ਨੌਕਰੀ",
    "DA and total pay. Can raise your gratuity":
        "DA ਅਤੇ ਕੁੱਲ ਤਨਖਾਹ। ਇਸ ਨਾਲ ਗ੍ਰੈਚੁਇਟੀ ਵਧ ਸਕਦੀ ਹੈ",
    "Salary, regime and age":
        "ਤਨਖਾਹ, ਪ੍ਰਣਾਲੀ ਅਤੇ ਉਮਰ",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "ਇੱਕ ਸਾਲ ਤੋਂ ਘੱਟ ਦੀ ਗੱਲ ਤੈਅ ਨਹੀਂ। ਨਿਸ਼ਚਿਤ ਮਿਆਦ ਪੂਰੀ ਹੋਣ 'ਤੇ ਧਾਰਾ 53 ਪੰਜ ਸਾਲ ਦੀ ਸ਼ਰਤ ਹਟਾਉਂਦੀ ਹੈ ਅਤੇ ਇੱਕ ਸਾਲ ਦੀ ਕੋਈ ਘੱਟੋ-ਘੱਟ ਮਿਆਦ ਨਹੀਂ ਦੱਸਦੀ। ਪਰ ਸਰਕਾਰੀ ਪ੍ਰੈੱਸ ਨੋਟ ਕਹਿੰਦੇ ਹਨ ਕਿ ਗ੍ਰੈਚੁਇਟੀ “ਇੱਕ ਸਾਲ ਦੀ ਲਗਾਤਾਰ ਸੇਵਾ ਤੋਂ ਬਾਅਦ” ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ। ਰੁਜ਼ਗਾਰਦਾਤਾ ਨਾਂਹ ਕਰ ਸਕਦਾ ਹੈ; ਉਸ ਤੋਂ ਕਾਰਨ ਲਿਖਤੀ ਮੰਗੋ।",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "ਸੇਵਾ ਦੇ ਠੀਕ ਸਮੇਂ ਮੁਤਾਬਕ: ਲਗਭਗ $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ਸਮਾਜਿਕ ਸੁਰੱਖਿਆ ਕੋਡ, 2020 ਕਹਿੰਦਾ ਹੈ ਕਿ ਨਿਸ਼ਚਿਤ ਮਿਆਦ ਦੇ ਇਕਰਾਰਨਾਮੇ ਦੀ ਗ੍ਰੈਚੁਇਟੀ “ਅਨੁਪਾਤਕ ਆਧਾਰ 'ਤੇ” ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ: ਜਿੰਨਾ ਸਮਾਂ ਤੁਸੀਂ ਕੰਮ ਕੀਤਾ, ਉਸੇ ਹਿਸਾਬ ਨਾਲ। ਠੀਕ $1 ਗਿਣਨ 'ਤੇ: $2 × 15 ÷ 26 × $3 ਸਾਲ = $4$5।"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ਕਰਮਚਾਰੀ ਦੀ ਮੌਤ ਹੋਈ ਹੋਵੇ, ਤਾਂ ਸਮਾਜਿਕ ਸੁਰੱਖਿਆ ਕੋਡ, 2020 ਕਹਿੰਦਾ ਹੈ ਕਿ ਗ੍ਰੈਚੁਇਟੀ “ਅਨੁਪਾਤਕ ਆਧਾਰ 'ਤੇ” ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ: ਜਿੰਨਾ ਸਮਾਂ ਕੰਮ ਕੀਤਾ, ਉਸੇ ਹਿਸਾਬ ਨਾਲ। ਅਪੰਗਤਾ ਲਈ ਉਹ ਅਜਿਹਾ ਨਹੀਂ ਕਹਿੰਦਾ। ਠੀਕ $1 ਗਿਣਨ 'ਤੇ: $2 × 15 ÷ 26 × $3 ਸਾਲ = $4$5।"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", ਜੋ $1 ਦੀ ਵੱਧ ਤੋਂ ਵੱਧ ਹੱਦ ਤੱਕ ਸੀਮਤ ਹੈ"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "ਇਸ ਪੰਨੇ ਦਾ ਮੁੱਖ ਨਤੀਜਾ $1 ਦਿਖਾਉਂਦਾ ਹੈ, ਕਿਉਂਕਿ ਉਹ ਸਿਰਫ਼ ਪੂਰੇ ਸਾਲ ਗਿਣਦਾ ਹੈ।"),
]
