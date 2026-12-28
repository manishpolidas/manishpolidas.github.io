"""Punjabi page pa/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ "

PAGE = dict(
    name="ਹੋਮ ਲੋਨ (home loan) ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    title=f"ਹੋਮ ਲੋਨ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ: ਵਿਆਜ, ਮੂਲ ਰਕਮ, 80EE, 80EEA, ਪੰਜਾਬੀ ਵਿੱਚ, {Y} | {C.SITE_NAME}",
    desc="ਕਰਜ਼ਾ ਦੇਣ ਵਾਲੇ ਦੇ ਸਰਟੀਫ਼ਿਕੇਟ ਤੋਂ ਵਿਆਜ ਅਤੇ ਮੂਲ ਰਕਮ ਭਰੋ: ਹੋਮ ਲੋਨ ਨਾਲ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਕਿੰਨਾ ਟੈਕਸ ਬਚਦਾ ਹੈ, ਆਪਣੇ ਜਾਂ ਕਿਰਾਏ ਦੇ ਘਰ 'ਤੇ, ਇਕੱਲੇ ਜਾਂ ਸਹਿ-ਮਾਲਕ ਨਾਲ।",
    blurb="ਹੋਮ ਲੋਨ ਨਾਲ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਕਿੰਨਾ ਟੈਕਸ ਬਚਦਾ ਹੈ: ਵਿਆਜ, ਮੂਲ ਰਕਮ, ਕਿਰਾਏ ਦਾ ਘਰ, ਸਾਂਝਾ ਕਰਜ਼ਾ।",
    h1="ਹੋਮ ਲੋਨ (home loan) ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    lede="ਆਪਣੇ ਕਰਜ਼ਾ ਦੇਣ ਵਾਲੇ ਦੇ ਸਰਟੀਫ਼ਿਕੇਟ ਤੋਂ ਇਸ ਸਾਲ ਦਾ ਵਿਆਜ ਅਤੇ ਮੂਲ ਰਕਮ ਭਰੋ, ਅਤੇ ਵੇਖੋ ਕਿ ਤੁਹਾਡਾ ਹੋਮ ਲੋਨ ਹਰ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਕਿੰਨਾ ਟੈਕਸ ਬਚਾਉਂਦਾ ਹੈ, "
         "ਆਪਣੇ ਰਹਿਣ ਵਾਲੇ ਘਰ ਲਈ ਜਾਂ ਕਿਰਾਏ 'ਤੇ ਦਿੱਤੇ ਘਰ ਲਈ, ਇਕੱਲੇ ਜਾਂ ਕਿਸੇ ਸਹਿ-ਮਾਲਕ ਨਾਲ।",
    small="ਇਹ ਮੰਨ ਕੇ ਚੱਲਿਆ ਗਿਆ ਹੈ ਕਿ ਇੱਕ ਘਰ ਅਤੇ ਇੱਕ ਕਰਜ਼ਾ ਹੈ, ਤੁਸੀਂ 60 ਤੋਂ ਘੱਟ ਉਮਰ ਦੇ ਨਿਵਾਸੀ ਹੋ ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਉਮਰ ਨਾ ਭਰੋ, ਅਤੇ ਮਕਾਨ ਤੋਂ ਕੋਈ ਹੋਰ ਆਮਦਨ ਨਹੀਂ। " + SHORT,
    secs=[("ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ", [
        "ਆਪਣੇ ਰਹਿਣ ਵਾਲਾ ਘਰ: ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਸਾਲ ਵਿੱਚ ₹2 ਲੱਖ ਤੱਕ ਦਾ ਵਿਆਜ ਤੁਹਾਡੀ ਆਮਦਨ ਤੋਂ ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਦੇ ਘਾਟੇ ਵਜੋਂ ਘਟਦਾ ਹੈ। ਕਰਜ਼ਾ ਮੁਰੰਮਤ ਲਈ ਹੋਵੇ, "
        "ਜਾਂ ਘਰ ਕਰਜ਼ੇ ਵਾਲੇ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ ਪੰਜ ਸਾਲ ਬਾਅਦ ਪੂਰਾ ਹੋਇਆ ਹੋਵੇ, ਤਾਂ ਹੱਦ ₹30,000 ਹੈ। ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਕੁਝ ਨਹੀਂ ਮਿਲਦਾ।",
        "ਕਿਰਾਏ 'ਤੇ ਦਿੱਤਾ ਘਰ: ਕਿਰਾਇਆ ਘਟਾਓ ਜਾਇਦਾਦ ਟੈਕਸ, ਘਟਾਓ 30%, ਘਟਾਓ ਪੂਰਾ ਵਿਆਜ। ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਵਿਆਜ ਕਿਰਾਏ ਤੋਂ ਪੂਰਾ ਘਟਦਾ ਹੈ। ਘਾਟਾ ਬਚੇ ਤਾਂ ਪੁਰਾਣੀ "
        "ਪ੍ਰਣਾਲੀ ਉਸ ਦਾ ₹2 ਲੱਖ ਤੱਕ ਤਨਖਾਹ ਤੋਂ ਘਟਾਉਂਦੀ ਹੈ ਅਤੇ ਬਾਕੀ 8 ਸਾਲ ਅੱਗੇ ਲੈ ਜਾਂਦੀ ਹੈ; ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਉਸ ਨੂੰ ਨਹੀਂ ਗਿਣਦੀ।",
        "ਮੂਲ ਰਕਮ ਅਤੇ ਸਟੈਂਪ ਡਿਊਟੀ: ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ 80C ਵਿੱਚ, ਤੁਹਾਡੇ EPF, PPF ਅਤੇ ਬੀਮੇ ਨਾਲ ਉਸੇ ₹1.5 ਲੱਖ ਦੇ ਅੰਦਰ। ਇਹ ਕੈਲਕੁਲੇਟਰ ਮੂਲ ਰਕਮ ਘਰ ਪੂਰਾ ਹੋਣ ਦੇ ਸਾਲ ਤੋਂ ਗਿਣਦਾ ਹੈ।",
        "ਕਬਜ਼ੇ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਵਿਆਜ: ਘਰ ਪੂਰਾ ਹੋਣ ਵਾਲੇ ਸਾਲ ਤੋਂ ਪੰਜ ਬਰਾਬਰ ਹਿੱਸਿਆਂ ਵਿੱਚ ਘਟਦਾ ਹੈ। ਆਪਣੇ ਰਹਿਣ ਵਾਲੇ ਘਰ ਲਈ ਇਹ ਉਸੇ ₹2 ਲੱਖ ਦੀ ਹੱਦ ਵਿੱਚ ਹੈ।",
        "ਸਾਂਝਾ ਕਰਜ਼ਾ: ਹਰ ਸਹਿ-ਮਾਲਕ ਜੋ ਸਹਿ-ਕਰਜ਼ਦਾਰ ਵੀ ਹੈ, ਵਿਆਜ ਅਤੇ ਮੂਲ ਰਕਮ ਦਾ ਆਪਣਾ ਹਿੱਸਾ ਮੰਗਦਾ ਹੈ, ਆਪਣੀਆਂ ₹2 ਲੱਖ ਅਤੇ ₹1.5 ਲੱਖ ਦੀਆਂ ਹੱਦਾਂ ਨਾਲ।"]),
          ("ਕਾਨੂੰਨ ਹੁਣ ਕਿੱਥੇ ਹੈ", [
        "ਵਿਆਜ: 1961 ਦੇ ਐਕਟ ਦੀ ਧਾਰਾ 24(b) ਹੁਣ ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 22 ਹੈ। ਘਾਟੇ ਦਾ ਸਮਾਯੋਜਨ ਅਤੇ ਅੱਗੇ ਲਿਜਾਣਾ: ਧਾਰਾ 109 ਅਤੇ 110।",
        "ਨਵੀਂ ਪ੍ਰਣਾਲੀ: ਧਾਰਾ 202 (ਪੁਰਾਣੀ 115BAC) ਆਪਣੇ ਰਹਿਣ ਵਾਲੇ ਘਰ ਦਾ ਵਿਆਜ ਅਤੇ ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਦਾ ਘਾਟਾ ਨਹੀਂ ਗਿਣਦੀ।",
        "ਮੂਲ ਰਕਮ ਅਤੇ ਸਟੈਂਪ ਡਿਊਟੀ: 80C ਹੁਣ ਧਾਰਾ 123 ਹੈ। 80EE ਅਤੇ 80EEA ਹੁਣ ਧਾਰਾ 130 ਅਤੇ 131 ਹਨ, ਪਹਿਲਾਂ ਵਾਲੀਆਂ ਤਾਰੀਖ਼ਾਂ ਅਤੇ ਹੱਦਾਂ ਨਾਲ।"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", ਕਿਉਂਕਿ ਕਰਜ਼ਾ ਮੁਰੰਮਤ ਲਈ ਹੈ ਜਾਂ ਘਰ ਕਰਜ਼ੇ ਵਾਲੇ ਸਾਲ ਤੋਂ ਪੰਜ ਸਾਲ ਤੋਂ ਵੱਧ ਬਾਅਦ ਪੂਰਾ ਹੋਇਆ",
    ", after 80EE or 80EEA": ", 80EE ਜਾਂ 80EEA ਤੋਂ ਬਾਅਦ", ", inside the same cap": ", ਉਸੇ ਹੱਦ ਦੇ ਅੰਦਰ",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "ਤੁਹਾਡਾ ਹੋਮ ਲੋਨ", "The home": "ਘਰ",
    "I live in it, or it’s empty": "ਮੈਂ ਇਸ ਵਿੱਚ ਰਹਿੰਦਾ ਹਾਂ, ਜਾਂ ਇਹ ਖਾਲੀ ਹੈ", "It’s let out": "ਇਹ ਕਿਰਾਏ 'ਤੇ ਦਿੱਤਾ ਹੈ",
    "Interest this year": "ਇਸ ਸਾਲ ਦਾ ਵਿਆਜ",
    "From your lender’s certificate, for the whole loan": "ਕਰਜ਼ਾ ਦੇਣ ਵਾਲੇ ਦੇ ਸਰਟੀਫ਼ਿਕੇਟ ਤੋਂ, ਪੂਰੇ ਕਰਜ਼ੇ ਦਾ",
    "Principal repaid this year": "ਇਸ ਸਾਲ ਮੋੜੀ ਮੂਲ ਰਕਮ",
    "Your share of the loan and home, %": "ਕਰਜ਼ੇ ਅਤੇ ਘਰ ਵਿੱਚ ਤੁਹਾਡਾ ਹਿੱਸਾ, %",
    "For a joint loan with a co-owner; blank for 100%": "ਸਹਿ-ਮਾਲਕ ਨਾਲ ਸਾਂਝੇ ਕਰਜ਼ੇ ਲਈ; 100% ਲਈ ਖਾਲੀ ਛੱਡੋ",
    "Rent you receive a year": "ਸਾਲ ਵਿੱਚ ਮਿਲਣ ਵਾਲਾ ਕਿਰਾਇਆ", "Your whole home’s rent": "ਪੂਰੇ ਘਰ ਦਾ ਕਿਰਾਇਆ",
    "Property tax you pay a year": "ਸਾਲ ਵਿੱਚ ਭਰਿਆ ਜਾਇਦਾਦ ਟੈਕਸ",
    "The loan was to": "ਕਰਜ਼ਾ ਕਿਸ ਲਈ ਲਿਆ", "Buy or build": "ਖ਼ਰੀਦਣ ਜਾਂ ਬਣਾਉਣ ਲਈ", "Repair or renovate": "ਮੁਰੰਮਤ ਜਾਂ ਨਵੀਨੀਕਰਨ ਲਈ",
    "Bought under construction, first-home deductions, stamp duty": "ਉਸਾਰੀ ਅਧੀਨ ਖ਼ਰੀਦ, ਪਹਿਲੇ ਘਰ ਦੀਆਂ ਕਟੌਤੀਆਂ, ਸਟੈਂਪ ਡਿਊਟੀ",
    "When you got possession": "ਕਬਜ਼ਾ ਕਦੋਂ ਮਿਲਿਆ", "Or when building was completed": "ਜਾਂ ਉਸਾਰੀ ਕਦੋਂ ਪੂਰੀ ਹੋਈ",
    "Before April 2022, or none": "ਅਪ੍ਰੈਲ 2022 ਤੋਂ ਪਹਿਲਾਂ, ਜਾਂ ਕੋਈ ਨਹੀਂ", "2026-27, this year": "2026-27, ਇਹ ਸਾਲ",
    "Not finished yet": "ਹਾਲੇ ਪੂਰਾ ਨਹੀਂ ਹੋਇਆ",
    "Interest paid before that year, in total": "ਉਸ ਸਾਲ ਤੋਂ ਪਹਿਲਾਂ ਭਰਿਆ ਵਿਆਜ, ਕੁੱਲ",
    "Before possession; it comes off in five parts": "ਕਬਜ਼ੇ ਤੋਂ ਪਹਿਲਾਂ ਦਾ; ਇਹ ਪੰਜ ਹਿੱਸਿਆਂ ਵਿੱਚ ਘਟਦਾ ਹੈ",
    "Finished more than five years after the year you borrowed": "ਕਰਜ਼ੇ ਵਾਲੇ ਸਾਲ ਤੋਂ ਪੰਜ ਸਾਲ ਤੋਂ ਵੱਧ ਬਾਅਦ ਪੂਰਾ ਹੋਇਆ",
    "The limit for a home you live in drops to ₹30,000": "ਆਪਣੇ ਰਹਿਣ ਵਾਲੇ ਘਰ ਦੀ ਹੱਦ ਘਟ ਕੇ ₹30,000 ਹੋ ਜਾਂਦੀ ਹੈ",
    "Extra deduction for a first home": "ਪਹਿਲੇ ਘਰ ਲਈ ਵਾਧੂ ਕਟੌਤੀ",
    "Only if the loan and home meet its conditions": "ਸਿਰਫ਼ ਉਦੋਂ ਜਦੋਂ ਕਰਜ਼ਾ ਅਤੇ ਘਰ ਇਸ ਦੀਆਂ ਸ਼ਰਤਾਂ ਪੂਰੀਆਂ ਕਰਨ",
    "No, or not sure": "ਨਹੀਂ, ਜਾਂ ਪੱਕਾ ਨਹੀਂ",
    "80EE: loan sanctioned in 2016-17": "80EE: ਕਰਜ਼ਾ 2016-17 ਵਿੱਚ ਮਨਜ਼ੂਰ ਹੋਇਆ",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ਕਰਜ਼ਾ ਅਪ੍ਰੈਲ 2019 ਤੋਂ ਮਾਰਚ 2022 ਦੇ ਵਿਚਕਾਰ ਮਨਜ਼ੂਰ ਹੋਇਆ",
    "Stamp duty and registration paid this year": "ਇਸ ਸਾਲ ਭਰੀ ਸਟੈਂਪ ਡਿਊਟੀ ਅਤੇ ਰਜਿਸਟ੍ਰੇਸ਼ਨ",
    "For 80C, in the year you bought": "80C ਲਈ, ਖ਼ਰੀਦ ਵਾਲੇ ਸਾਲ ਵਿੱਚ",
    "Tax-free HRA you claim": "ਤੁਹਾਡਾ ਮੰਗਿਆ ਟੈਕਸ-ਮੁਕਤ HRA",
    "Old regime only; work it out with the HRA calculator": "ਸਿਰਫ਼ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ; HRA ਕੈਲਕੁਲੇਟਰ ਨਾਲ ਕੱਢੋ",
    "Interest and the like": "ਵਿਆਜ ਵਗੈਰਾ", "Your other old-regime deductions": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦੀਆਂ ਤੁਹਾਡੀਆਂ ਹੋਰ ਕਟੌਤੀਆਂ",
    "Your own EPF a year": "ਸਾਲ ਵਿੱਚ ਤੁਹਾਡਾ ਆਪਣਾ EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "ਇਹ ਮੂਲ ਰਕਮ ਨਾਲ 80C ਦੀ ₹1.5 ਲੱਖ ਦੀ ਹੱਦ ਸਾਂਝੀ ਕਰਦਾ ਹੈ",
    "Other 80C: PPF, ELSS, insurance, school fees": "ਹੋਰ 80C: PPF, ELSS, ਬੀਮਾ, ਸਕੂਲ ਫ਼ੀਸ",
    "Other deductions: 80D, NPS and the like": "ਹੋਰ ਕਟੌਤੀਆਂ: 80D, NPS ਵਗੈਰਾ",
    "Prepay the loan or not?": "ਕਰਜ਼ਾ ਪਹਿਲਾਂ ਮੋੜੀਏ ਜਾਂ ਨਹੀਂ?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "ਤੁਹਾਡਾ ਹਿੱਸਾ 0% ਤੋਂ ਵੱਧ ਅਤੇ ਵੱਧ ਤੋਂ ਵੱਧ 100% ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "ਆਪਣੇ ਕਰਜ਼ਾ ਦੇਣ ਵਾਲੇ ਦੇ ਸਰਟੀਫ਼ਿਕੇਟ ਤੋਂ ਇਸ ਸਾਲ ਭਰਿਆ ਵਿਆਜ ਅਤੇ ਮੂਲ ਰਕਮ ਭਰੋ।",
    "The property tax is more than the rent. Check the two figures.": "ਜਾਇਦਾਦ ਟੈਕਸ ਕਿਰਾਏ ਤੋਂ ਵੱਧ ਹੈ। ਦੋਵੇਂ ਅੰਕੜੇ ਜਾਂਚੋ।",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "ਘਰ ਪੂਰਾ ਹੋਣ ਤੱਕ ਘਟਾਉਣ ਲਈ ਕੁਝ ਨਹੀਂ: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "ਘਰ ਪੂਰਾ ਹੋਣ ਤੱਕ ਘਟਾਉਣ ਲਈ ਕੁਝ ਨਹੀਂ: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "ਕਬਜ਼ੇ ਤੋਂ ਪਹਿਲਾਂ ਭਰਿਆ ਵਿਆਜ ਘਰ ਪੂਰਾ ਹੋਣ ਵਾਲੇ ਸਾਲ ਤੋਂ ਪੰਜ ਬਰਾਬਰ ਹਿੱਸਿਆਂ ਵਿੱਚ ਘਟਦਾ ਹੈ, ਅਤੇ ਇਹ ਕੈਲਕੁਲੇਟਰ 80C ਲਈ ਮੂਲ ਰਕਮ ਵੀ ਉਦੋਂ ਤੋਂ ਹੀ ਗਿਣਦਾ ਹੈ।",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "ਇਸ ਨਾਲ ਕਿੰਨਾ ਟੈਕਸ ਬਚਦਾ ਹੈ ਅਤੇ ਕਿਹੜੀ ਪ੍ਰਣਾਲੀ ਸਸਤੀ ਹੈ, ਇਹ ਵੇਖਣ ਲਈ ਆਪਣੀ ਤਨਖਾਹ ਜਾਂ ਹੋਰ ਆਮਦਨ ਭਰੋ।",
    "Keep every interest certificate.": "ਵਿਆਜ ਦਾ ਹਰ ਸਰਟੀਫ਼ਿਕੇਟ ਸਾਂਭ ਕੇ ਰੱਖੋ।",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "ਘਰ ਪੂਰਾ ਹੋਣ ਵਾਲੇ ਸਾਲ ਤੋਂ ਪਹਿਲਾਂ ਦੇ 31 ਮਾਰਚ ਤੱਕ ਭਰਿਆ ਵਿਆਜ ਜੋੜੋ; ਉਸ ਸਾਲ ਤੋਂ ਪੰਜ ਸਾਲ ਤੱਕ ਹਰ ਸਾਲ ਇਸ ਦਾ ਪੰਜਵਾਂ ਹਿੱਸਾ ਘਟਦਾ ਹੈ।",
    "The new regime can’t use the loss.": "ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਘਾਟੇ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰ ਸਕਦੀ।",
    "The new regime is still cheaper.": "ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਫਿਰ ਵੀ ਸਸਤੀ ਹੈ।",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "ਤੁਸੀਂ HRA ਵੀ ਮੰਗਦੇ ਹੋ: ਇਹ ਤਾਂ ਹੀ ਚੱਲਦਾ ਹੈ ਜਦੋਂ ਤੁਸੀਂ ਕਿਰਾਏ ਦੇ ਘਰ ਵਿੱਚ ਰਹਿੰਦੇ ਹੋਵੋ, ਜਿਵੇਂ ਇਸ ਲਈ ਕਿ ਤੁਹਾਡਾ ਆਪਣਾ ਘਰ ਦੂਜੇ ਸ਼ਹਿਰ ਵਿੱਚ ਹੈ ਜਾਂ ਹਾਲੇ ਬਣ ਰਿਹਾ ਹੈ।",
    "Your share of the interest": "ਵਿਆਜ ਵਿੱਚ ਤੁਹਾਡਾ ਹਿੱਸਾ", "Rent after property tax": "ਜਾਇਦਾਦ ਟੈਕਸ ਤੋਂ ਬਾਅਦ ਕਿਰਾਇਆ",
    "Less 30% for repairs": "ਘਟਾਓ: ਮੁਰੰਮਤ ਲਈ 30%", "Interest deducted, old regime": "ਘਟਾਇਆ ਗਿਆ ਵਿਆਜ, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ",
    "Interest above the limit": "ਹੱਦ ਤੋਂ ਉੱਪਰ ਦਾ ਵਿਆਜ", "Principal and stamp duty in 80C": "80C ਵਿੱਚ ਮੂਲ ਰਕਮ ਅਤੇ ਸਟੈਂਪ ਡਿਊਟੀ",
    "Income or loss from the house": "ਮਕਾਨ ਤੋਂ ਆਮਦਨ ਜਾਂ ਘਾਟਾ", "Loss carried forward, old regime": "ਅੱਗੇ ਲਿਜਾਇਆ ਗਿਆ ਘਾਟਾ, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ",
    "Loss lost in the new regime": "ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਬੇਕਾਰ ਗਿਆ ਘਾਟਾ", "Old regime tax": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ",
    "Your co-owner’s share: interest": "ਸਹਿ-ਮਾਲਕ ਦਾ ਹਿੱਸਾ: ਵਿਆਜ", "Your co-owner’s share: principal": "ਸਹਿ-ਮਾਲਕ ਦਾ ਹਿੱਸਾ: ਮੂਲ ਰਕਮ",
    "Your share": "ਤੁਹਾਡਾ ਹਿੱਸਾ", "Rent less property tax": "ਕਿਰਾਇਆ ਘਟਾਓ ਜਾਇਦਾਦ ਟੈਕਸ",
    "Less 30% standard deduction": "ਘਟਾਓ: 30% ਮਿਆਰੀ ਕਟੌਤੀ", "Whatever you spend on repairs": "ਮੁਰੰਮਤ 'ਤੇ ਤੁਸੀਂ ਜੋ ਵੀ ਖ਼ਰਚ ਕਰੋ",
    "Less interest": "ਘਟਾਓ: ਵਿਆਜ", "In full, in both regimes": "ਪੂਰਾ, ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ", "Interest": "ਵਿਆਜ",
    "Pre-construction interest": "ਉਸਾਰੀ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਵਿਆਜ", "Income from the house": "ਮਕਾਨ ਤੋਂ ਆਮਦਨ",
    "Loss from the house, old regime": "ਮਕਾਨ ਤੋਂ ਘਾਟਾ, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ", "Negative is a loss": "ਮਾਈਨਸ ਦਾ ਮਤਲਬ ਘਾਟਾ",
    "Set off against other income, old regime": "ਹੋਰ ਆਮਦਨ ਨਾਲ ਸਮਾਯੋਜਿਤ, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ",
    "Carried forward, old regime": "ਅੱਗੇ ਲਿਜਾਇਆ ਗਿਆ, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ",
    "Against house income for up to 8 years": "ਮਕਾਨ ਦੀ ਆਮਦਨ ਦੇ ਸਾਹਮਣੇ 8 ਸਾਲ ਤੱਕ",
    "80C room left": "80C ਵਿੱਚ ਬਾਕੀ ਥਾਂ", "Principal and stamp duty used": "ਵਰਤੀ ਗਈ ਮੂਲ ਰਕਮ ਅਤੇ ਸਟੈਂਪ ਡਿਊਟੀ",
    "Old regime tax without the loan": "ਕਰਜ਼ੇ ਤੋਂ ਬਿਨਾਂ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ",
    "New regime tax without the loan": "ਕਰਜ਼ੇ ਤੋਂ ਬਿਨਾਂ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ", "New regime tax with it": "ਇਸ ਨਾਲ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ",
    "Interest comes off the rent; a loss isn’t set off": "ਵਿਆਜ ਕਿਰਾਏ ਤੋਂ ਘਟਦਾ ਹੈ; ਘਾਟਾ ਸਮਾਯੋਜਿਤ ਨਹੀਂ ਹੁੰਦਾ",
    "Nothing for a home you live in": "ਆਪਣੇ ਰਹਿਣ ਵਾਲੇ ਘਰ ਲਈ ਕੁਝ ਨਹੀਂ", "Saved": "ਬੱਚਤ",
    "Cheaper regime without the loan minus cheaper regime with it": "ਕਰਜ਼ੇ ਤੋਂ ਬਿਨਾਂ ਸਸਤੀ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ ਘਟਾਓ ਕਰਜ਼ੇ ਸਮੇਤ ਸਸਤੀ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਆਪਣੇ ਰਹਿਣ ਵਾਲੇ ਘਰ ਦਾ ਵਿਆਜ, ਮੂਲ ਰਕਮ ਅਤੇ ਸਟੈਂਪ ਡਿਊਟੀ, ਅਤੇ 80EE ਜਾਂ 80EEA ਗਿਣਦੀ ਹੈ; ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਸਿਰਫ਼ ਕਿਰਾਏ 'ਤੇ ਦਿੱਤੇ ਘਰ ਦਾ ਵਿਆਜ, ਉਸ ਦੇ ਕਿਰਾਏ ਦੇ ਸਾਹਮਣੇ, ਗਿਣਦੀ ਹੈ।",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਲੈਣ ਲਈ ਰਿਟਰਨ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੱਕ ਭਰਨੀ ਜ਼ਰੂਰੀ ਹੈ, ਜੋ ਬਹੁਤੇ ਤਨਖਾਹਦਾਰਾਂ ਲਈ 31 ਜੁਲਾਈ ਹੈ।",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE ਲਈ ਕਰਜ਼ਾ 1 ਅਪ੍ਰੈਲ 2016 ਤੋਂ 31 ਮਾਰਚ 2017 ਦੇ ਵਿਚਕਾਰ ਮਨਜ਼ੂਰ ਹੋਇਆ ਹੋਵੇ, ₹35 ਲੱਖ ਤੱਕ ਦਾ, ₹50 ਲੱਖ ਤੱਕ ਦੇ ਘਰ ਲਈ, ਅਤੇ ਉਦੋਂ ਤੁਹਾਡੇ ਕੋਲ ਕੋਈ ਹੋਰ ਘਰ ਨਾ ਹੋਵੇ।",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA ਲਈ ਕਰਜ਼ਾ 1 ਅਪ੍ਰੈਲ 2019 ਤੋਂ 31 ਮਾਰਚ 2022 ਦੇ ਵਿਚਕਾਰ ਮਨਜ਼ੂਰ ਹੋਇਆ ਹੋਵੇ, ₹45 ਲੱਖ ਤੱਕ ਦੇ ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਵਾਲੇ ਘਰ ਲਈ, ਉਦੋਂ ਕੋਈ ਹੋਰ ਘਰ ਨਾ ਹੋਵੇ, ਅਤੇ 80EE ਵਿੱਚ ਕੋਈ ਦਾਅਵਾ ਨਾ ਕੀਤਾ ਹੋਵੇ।",
    "Interest deducted": "ਘਟਾਇਆ ਗਿਆ ਵਿਆਜ", "Principal in 80C": "80C ਵਿੱਚ ਮੂਲ ਰਕਮ", "80EE or 80EEA": "80EE ਜਾਂ 80EEA",
    "Saved by the loan": "ਕਰਜ਼ੇ ਨਾਲ ਬੱਚਤ", "Loss not used": "ਨਾ ਵਰਤਿਆ ਘਾਟਾ", "Principal": "ਮੂਲ ਰਕਮ",
    "Tax without the loan": "ਕਰਜ਼ੇ ਤੋਂ ਬਿਨਾਂ ਟੈਕਸ", "Tax with the loan": "ਕਰਜ਼ੇ ਸਮੇਤ ਟੈਕਸ",
    "My home isn’t finished yet, so nothing is deductible this year.": "ਮੇਰਾ ਘਰ ਹਾਲੇ ਪੂਰਾ ਨਹੀਂ ਹੋਇਆ, ਇਸ ਲਈ ਇਸ ਸਾਲ ਕੁਝ ਘਟਾਇਆ ਨਹੀਂ ਜਾ ਸਕਦਾ।",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "ਤੁਸੀਂ <em>$1</em> ਘਟਾ ਸਕਦੇ ਹੋ"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "ਤੁਸੀਂ $1 ਘਟਾ ਸਕਦੇ ਹੋ"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "ਤੁਹਾਡਾ ਹੋਮ ਲੋਨ ਇਸ ਸਾਲ <em>$1</em> ਟੈਕਸ ਬਚਾਉਂਦਾ ਹੈ"),
    (r"^Your home loan saves " + A + r" in tax this year$", "ਤੁਹਾਡਾ ਹੋਮ ਲੋਨ ਇਸ ਸਾਲ $1 ਟੈਕਸ ਬਚਾਉਂਦਾ ਹੈ"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ: $1 (ਕਰਜ਼ੇ ਤੋਂ ਬਿਨਾਂ ਨਾਲੋਂ $2 ਘੱਟ)। ਨਵੀਂ ਪ੍ਰਣਾਲੀ: $3 ($4 ਘੱਟ)। $5 ਪ੍ਰਣਾਲੀ $6 ਸਸਤੀ ਹੈ।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ: $1 (ਕਰਜ਼ੇ ਤੋਂ ਬਿਨਾਂ ਨਾਲੋਂ $2 ਘੱਟ)। ਨਵੀਂ ਪ੍ਰਣਾਲੀ: $3 ($4 ਘੱਟ)। $5 ਪ੍ਰਣਾਲੀ ਸਸਤੀ ਹੈ।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ: $1 (ਕਰਜ਼ੇ ਤੋਂ ਬਿਨਾਂ ਨਾਲੋਂ $2 ਘੱਟ)। ਨਵੀਂ ਪ੍ਰਣਾਲੀ: $3, ਜਿਸ ਵਿੱਚ ਆਪਣੇ ਰਹਿਣ ਵਾਲੇ ਘਰ 'ਤੇ ਕੁਝ ਨਹੀਂ ਮਿਲਦਾ। $4 ਪ੍ਰਣਾਲੀ $5 ਸਸਤੀ ਹੈ।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ: $1 (ਕਰਜ਼ੇ ਤੋਂ ਬਿਨਾਂ ਨਾਲੋਂ $2 ਘੱਟ)। ਨਵੀਂ ਪ੍ਰਣਾਲੀ: $3, ਜਿਸ ਵਿੱਚ ਆਪਣੇ ਰਹਿਣ ਵਾਲੇ ਘਰ 'ਤੇ ਕੁਝ ਨਹੀਂ ਮਿਲਦਾ। $4 ਪ੍ਰਣਾਲੀ ਸਸਤੀ ਹੈ।"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 ਦੇ ਵਿਆਜ 'ਤੇ ਕੋਈ ਕਟੌਤੀ ਨਹੀਂ ਮਿਲਦੀ।"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "ਆਪਣੇ ਰਹਿਣ ਵਾਲੇ ਘਰ ਲਈ ਸਾਲ ਵਿੱਚ $1 ਦੀ ਹੱਦ ਹੈ$2$3। ਘਰ ਕਿਰਾਏ 'ਤੇ ਦਿੱਤਾ ਹੁੰਦਾ ਤਾਂ ਸਾਰਾ ਵਿਆਜ ਕਿਰਾਏ ਦੇ ਸਾਹਮਣੇ ਗਿਣਿਆ ਜਾਂਦਾ।"),
    (r"^" + A + r" of the loss carries forward\.$", "$1 ਦਾ ਘਾਟਾ ਅੱਗੇ ਜਾਂਦਾ ਹੈ।"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਦੇ ਘਾਟੇ ਦਾ ਸਿਰਫ਼ ₹2 ਲੱਖ ਇਸ ਸਾਲ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਤੋਂ ਘਟਦਾ ਹੈ; ਬਾਕੀ ਅਗਲੇ 8 ਸਾਲਾਂ ਵਿੱਚ ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਦੀ ਆਮਦਨ ਨਾਲ ਸਮਾਯੋਜਿਤ ਹੋ ਸਕਦਾ ਹੈ। "
     "ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ $1 ਦਾ ਪੂਰਾ ਘਾਟਾ ਬੇਕਾਰ ਜਾਂਦਾ ਹੈ।"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "ਮਕਾਨ ਤੋਂ ਤੁਹਾਡਾ $1 ਦਾ ਘਾਟਾ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਤੁਹਾਡੀ ਤਨਖਾਹ ਜਾਂ ਹੋਰ ਆਮਦਨ ਨਹੀਂ ਘਟਾ ਸਕਦਾ, ਅਤੇ ਅੱਗੇ ਵੀ ਨਹੀਂ ਲਿਜਾਇਆ ਜਾ ਸਕਦਾ। ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਇਹ ਪੂਰਾ ਇਸੇ ਸਾਲ ਘਟਦਾ ਹੈ।"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਆਪਣੇ ਰਹਿਣ ਵਾਲੇ ਘਰ ਤੋਂ ਕੁਝ ਨਹੀਂ ਮਿਲਦਾ, ਫਿਰ ਵੀ ਕਰਜ਼ੇ ਸਮੇਤ ਵੀ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ $1 ਵੱਧ ਟੈਕਸ ਲੱਗਦਾ ਹੈ। "
     "ਵਿਆਜ ਅਤੇ ਮੂਲ ਰਕਮ ਤਾਂ ਹੀ ਮਦਦ ਕਰਦੇ ਹਨ ਜਦੋਂ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦੀਆਂ ਤੁਹਾਡੀਆਂ ਕਟੌਤੀਆਂ ਇਸ ਤੋਂ ਵੱਧ ਹੋਣ।"),
    (r"^Pre-construction interest, part (\d) of 5$", "ਉਸਾਰੀ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਵਿਆਜ, 5 ਵਿੱਚੋਂ ਹਿੱਸਾ $1"),
    (r"^(80EEA?) on interest above the limit$", "ਹੱਦ ਤੋਂ ਉੱਪਰ ਦੇ ਵਿਆਜ 'ਤੇ $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "ਵਿਆਜ $2 ਅਤੇ ਮੂਲ ਰਕਮ $3 ਦਾ $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "ਆਪਣੇ ਰਹਿਣ ਵਾਲੇ ਘਰ ਲਈ $1 ਤੱਕ ਸੀਮਤ, ਸਿਰਫ਼ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 ਵਿੱਚੋਂ ਹਿੱਸਾ $2$3"),
    (r"^Up to " + _RS + r" a year$", "ਸਾਲ ਵਿੱਚ $1 ਤੱਕ"),
    (r"^Interest above the limit, up to " + A + r"$", "ਹੱਦ ਤੋਂ ਉੱਪਰ ਦਾ ਵਿਆਜ, $1 ਤੱਕ"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 ਘਟਾਓ EPF $2 ਅਤੇ ਹੋਰ 80C $3"),
    (r"^" + A + r" paid$", "$1 ਭਰਿਆ"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "ਹਰ ਸਹਿ-ਮਾਲਕ ਜੋ ਕਰਜ਼ਦਾਰ ਵੀ ਹੈ ਅਤੇ ਆਪਣੇ ਪੈਸੇ ਨਾਲ ਭਰਦਾ ਹੈ, ਆਪਣੀ ਰਿਟਰਨ ਵਿੱਚ ਆਪਣਾ ਹਿੱਸਾ ਮੰਗਦਾ ਹੈ, ਆਪਣੀਆਂ $1 ਅਤੇ $2 ਦੀਆਂ ਹੱਦਾਂ ਨਾਲ।"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "ਮੇਰਾ ਹੋਮ ਲੋਨ ਇਸ ਸਾਲ ਮੇਰਾ $1 ਟੈਕਸ ਬਚਾਉਂਦਾ ਹੈ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; ਹੋਰ ਆਮਦਨ ਅਤੇ ਉਮਰ ਵੀ",
    "Joint loan, or a loan for repairs":
        "ਸਾਂਝਾ ਕਰਜ਼ਾ, ਜਾਂ ਮੁਰੰਮਤ ਲਈ ਕਰਜ਼ਾ",
    "Can lower what you can claim":
        "ਤੁਸੀਂ ਜਿੰਨਾ ਕਲੇਮ ਕਰ ਸਕਦੇ ਹੋ, ਉਹ ਇਸ ਨਾਲ ਘਟ ਸਕਦਾ ਹੈ",
})
