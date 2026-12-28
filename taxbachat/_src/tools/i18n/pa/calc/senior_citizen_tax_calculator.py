"""Punjabi page pa/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="ਸੀਨੀਅਰ ਨਾਗਰਿਕ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    title=f"ਸੀਨੀਅਰ ਨਾਗਰਿਕ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ ਪੰਜਾਬੀ ਵਿੱਚ, {Y} | {C.SITE_NAME}",
    desc="60 ਸਾਲ ਜਾਂ ਉੱਪਰ ਦੇ ਲੋਕਾਂ ਲਈ: ਪੈਨਸ਼ਨ, ਵਿਆਜ, SCSS ਅਤੇ ਕਿਰਾਏ 'ਤੇ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਟੈਕਸ, 80TTB, TDS, ਅਗਾਊਂ ਟੈਕਸ ਅਤੇ 75 ਸਾਲ 'ਤੇ ਰਿਟਰਨ ਨਾ ਭਰਨ ਦਾ ਨਿਯਮ।",
    blurb="60 ਸਾਲ ਅਤੇ ਉੱਪਰ: ਪੈਨਸ਼ਨ, ਵਿਆਜ ਅਤੇ ਕਿਰਾਏ 'ਤੇ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਟੈਕਸ, 80TTB ਸਮੇਤ।",
    h1="ਸੀਨੀਅਰ ਨਾਗਰਿਕ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    lede="ਆਪਣੀ ਪੈਨਸ਼ਨ, ਵਿਆਜ, SCSS ਅਤੇ ਕਿਰਾਇਆ ਭਰੋ। ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਆਪਣਾ ਟੈਕਸ ਵੇਖੋ, ਪੁਰਾਣੀ ਵਿੱਚ 80TTB ਨਾਲ ਕੀ ਬਚਦਾ ਹੈ, TDS ਕਦੋਂ ਕੱਟਿਆ ਜਾਂਦਾ ਹੈ, "
         "ਅਤੇ ਕੀ 75 ਸਾਲ 'ਤੇ ਤੁਹਾਨੂੰ ਰਿਟਰਨ ਭਰਨ ਦੀ ਲੋੜ ਨਹੀਂ।",
    small=f"ਇਹ ਮੰਨ ਕੇ ਚੱਲਿਆ ਗਿਆ ਹੈ ਕਿ {Y} ਵਿੱਚ ਕਿਸੇ ਵੀ ਸਮੇਂ ਤੁਹਾਡੀ ਉਮਰ 60 ਸਾਲ ਜਾਂ ਵੱਧ ਹੈ। ਕਿਰਾਇਆ 30% ਦੀ ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ ਵਿਖਾਇਆ ਗਿਆ ਹੈ, ਨਗਰਪਾਲਿਕਾ ਟੈਕਸ ਤੋਂ ਬਿਨਾਂ। "
          "SCSS ਦਾ ਵਿਆਜ ਟੈਕਸਯੋਗ ਹੈ ਅਤੇ 80TTB ਵਿੱਚ ਤੁਹਾਡੇ ਹੋਰ ਜਮ੍ਹਾਂ ਦੇ ਵਿਆਜ ਨਾਲ, ਉਸੇ ₹50,000 ਦੀ ਇੱਕ ਹੱਦ ਵਿੱਚ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ। " + SHORT,
    secs=[("ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ", [
        "ਪੁਰਾਣੇ ਰੁਜ਼ਗਾਰਦਾਤਾ ਤੋਂ ਮਿਲੀ ਪੈਨਸ਼ਨ ਤਨਖਾਹ ਵਾਂਗ ਟੈਕਸਯੋਗ ਹੈ, ਇਸ ਲਈ ਉਸ 'ਤੇ ਮਿਆਰੀ ਕਟੌਤੀ ਮਿਲਦੀ ਹੈ: ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ₹75,000, ਪੁਰਾਣੀ ਵਿੱਚ ₹50,000, "
        "ਪੈਨਸ਼ਨ ਤੋਂ ਵੱਧ ਨਹੀਂ। ਸਾਲਾਨਾ ਰਾਸ਼ੀ (annuity) ਅਤੇ ਪਰਿਵਾਰਕ ਪੈਨਸ਼ਨ ਤਨਖਾਹ ਨਹੀਂ ਹਨ।",
        "ਜਮ੍ਹਾਂ ਦਾ ਵਿਆਜ, SCSS ਦਾ ਵਿਆਜ ਅਤੇ ਕਿਰਾਇਆ (30% ਘਟਾ ਕੇ) ਸਲੈਬ ਦਰਾਂ 'ਤੇ ਜੁੜਦੇ ਹਨ।",
        "ਨਵੀਂ ਪ੍ਰਣਾਲੀ: ਕਿਸੇ ਵੀ ਉਮਰ ਵਿੱਚ ₹4 ਲੱਖ ਤੱਕ ਸਿਫ਼ਰ, ਅਤੇ ਛੋਟ (rebate) ₹12 ਲੱਖ ਤੱਕ ਦੀ ਆਮਦਨ ਨੂੰ ਟੈਕਸ-ਮੁਕਤ ਕਰ ਦਿੰਦੀ ਹੈ। ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ: ਨਿਵਾਸੀਆਂ ਲਈ "
        "60 ਤੋਂ ₹3 ਲੱਖ ਅਤੇ 80 ਤੋਂ ₹5 ਲੱਖ ਤੱਕ ਸਿਫ਼ਰ, ਜਮ੍ਹਾਂ ਦੇ ਵਿਆਜ ਦੇ ₹50,000 ਤੱਕ 80TTB, ਅਤੇ ਤੁਹਾਡੀਆਂ ਹੋਰ ਕਟੌਤੀਆਂ।",
        "ਕਾਰੋਬਾਰ ਦੀ ਆਮਦਨ ਨਾ ਹੋਵੇ ਤਾਂ ਤੁਸੀਂ ਹਰ ਸਾਲ ਰਿਟਰਨ ਭਰਦੇ ਸਮੇਂ ਪ੍ਰਣਾਲੀ ਚੁਣਦੇ ਹੋ।"]),
          ("TDS, ਅਗਾਊਂ ਟੈਕਸ ਅਤੇ ਰਿਟਰਨ", [
        "ਬੈਂਕ, ਸਹਿਕਾਰੀ ਬੈਂਕ ਜਾਂ ਡਾਕਘਰ ਸੀਨੀਅਰ ਨਾਗਰਿਕ ਦੇ ਵਿਆਜ 'ਤੇ TDS ਤਾਂ ਹੀ ਕੱਟਦਾ ਹੈ ਜਦੋਂ ਉਸ ਬੈਂਕ ਵਿੱਚ ਵਿਆਜ ਸਾਲ ਵਿੱਚ ₹1 ਲੱਖ ਤੋਂ ਉੱਪਰ ਜਾਵੇ। ਸਾਲ ਦਾ ਟੈਕਸ ਸਿਫ਼ਰ ਹੋਵੇ ਤਾਂ "
        "ਹਰ ਬੈਂਕ ਨੂੰ Form 121 ਦਿਓ (ਇਸ ਨੇ Form 15G ਅਤੇ 15H ਦੀ ਥਾਂ ਲਈ ਹੈ)।",
        "60 ਸਾਲ ਜਾਂ ਉੱਪਰ ਦੇ ਨਿਵਾਸੀ ਜਿਨ੍ਹਾਂ ਦੀ ਕੋਈ ਕਾਰੋਬਾਰ ਜਾਂ ਪੇਸ਼ੇ ਦੀ ਆਮਦਨ ਨਹੀਂ, ਅਗਾਊਂ ਟੈਕਸ ਨਹੀਂ ਭਰਦੇ। ਬਾਕੀ ਟੈਕਸ ਰਿਟਰਨ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸਵੈ-ਮੁਲਾਂਕਣ ਟੈਕਸ (self-assessment tax) ਵਜੋਂ ਭਰੋ।",
        "75 ਸਾਲ ਜਾਂ ਉੱਪਰ ਦੇ ਨਿਵਾਸੀ ਜਿਨ੍ਹਾਂ ਦੀ ਆਮਦਨ ਸਿਰਫ਼ ਪੈਨਸ਼ਨ ਅਤੇ ਉਸੇ ਬੈਂਕ ਦਾ ਵਿਆਜ ਹੈ ਜੋ ਪੈਨਸ਼ਨ ਦਿੰਦਾ ਹੈ, ਉਸ ਬੈਂਕ ਨੂੰ Form 125 (ਪੁਰਾਣਾ Form 12BBA) ਦਿੰਦੇ ਹਨ ਅਤੇ "
        "ਬੈਂਕ ਟੈਕਸ ਕੱਟ ਲੈਂਦਾ ਹੈ। ਤਦ ਰਿਟਰਨ ਭਰਨੀ ਜ਼ਰੂਰੀ ਨਹੀਂ; ਰਿਫੰਡ ਲਈ ਜਾਂ ਹੋਰ ਆਮਦਨ ਹੋਵੇ ਤਾਂ ਭਰੋ।"])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS ਦੇ ਵਿਆਜ ਸਮੇਤ", "60 to 79": "60 ਤੋਂ 79", "80 or older": "80 ਜਾਂ ਵੱਧ",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "ਤੁਹਾਡੇ ਬਾਰੇ", "60 to 79, or 80 and over": "60 ਤੋਂ 79, ਜਾਂ 80 ਅਤੇ ਉੱਪਰ",
    "Only residents get the higher old-regime limit and 80TTB": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦੀ ਉੱਚੀ ਹੱਦ ਅਤੇ 80TTB ਸਿਰਫ਼ ਨਿਵਾਸੀਆਂ ਨੂੰ ਮਿਲਦੇ ਹਨ",
    "Your income for the year": "ਸਾਲ ਦੀ ਤੁਹਾਡੀ ਆਮਦਨ",
    "Pension from a former employer": "ਪੁਰਾਣੇ ਰੁਜ਼ਗਾਰਦਾਤਾ ਤੋਂ ਪੈਨਸ਼ਨ",
    "Taxed as salary; the standard deduction comes off": "ਤਨਖਾਹ ਵਾਂਗ ਟੈਕਸਯੋਗ; ਮਿਆਰੀ ਕਟੌਤੀ ਘਟਦੀ ਹੈ",
    "Interest on bank, co-operative bank and post office deposits": "ਬੈਂਕ, ਸਹਿਕਾਰੀ ਬੈਂਕ ਅਤੇ ਡਾਕਘਰ ਜਮ੍ਹਾਂ 'ਤੇ ਵਿਆਜ",
    "Savings, fixed and recurring deposits": "ਬੱਚਤ ਖਾਤਾ, ਮਿਆਦੀ (FD) ਅਤੇ ਆਵਰਤੀ (RD) ਜਮ੍ਹਾਂ",
    "Senior Citizens Savings Scheme interest": "ਸੀਨੀਅਰ ਨਾਗਰਿਕ ਬੱਚਤ ਸਕੀਮ (SCSS) ਦਾ ਵਿਆਜ",
    "Taxable; counts for 80TTB with your deposit interest": "ਟੈਕਸਯੋਗ; ਤੁਹਾਡੇ ਜਮ੍ਹਾਂ ਦੇ ਵਿਆਜ ਨਾਲ 80TTB ਵਿੱਚ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ",
    "Annuity and other income": "ਸਾਲਾਨਾ ਰਾਸ਼ੀ (annuity) ਅਤੇ ਹੋਰ ਆਮਦਨ",
    "Annuity from an insurer, dividends and the like": "ਬੀਮਾ ਕੰਪਨੀ ਤੋਂ ਸਾਲਾਨਾ ਰਾਸ਼ੀ, ਲਾਭਅੰਸ਼ (dividend) ਵਗੈਰਾ",
    "Rent received a year": "ਸਾਲ ਵਿੱਚ ਮਿਲਿਆ ਕਿਰਾਇਆ", "30% comes off automatically": "30% ਆਪਣੇ-ਆਪ ਘਟ ਜਾਂਦਾ ਹੈ",
    "Deductions and other facts": "ਕਟੌਤੀਆਂ ਅਤੇ ਹੋਰ ਗੱਲਾਂ", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB ਵਗੈਰਾ",
    "I have business or professional income": "ਮੇਰੀ ਕਾਰੋਬਾਰ ਜਾਂ ਪੇਸ਼ੇ ਦੀ ਆਮਦਨ ਹੈ",
    "No advance tax exemption then": "ਤਦ ਅਗਾਊਂ ਟੈਕਸ ਤੋਂ ਛੋਟ ਨਹੀਂ ਮਿਲਦੀ",
    "My pension and interest are all with the one bank that pays my pension": "ਮੇਰੀ ਪੈਨਸ਼ਨ ਅਤੇ ਸਾਰਾ ਵਿਆਜ ਉਸੇ ਇੱਕ ਬੈਂਕ ਵਿੱਚ ਹੈ ਜੋ ਮੇਰੀ ਪੈਨਸ਼ਨ ਦਿੰਦਾ ਹੈ",
    "For the 75-and-over no-return rule": "75 ਅਤੇ ਉੱਪਰ ਦੀ ਉਮਰ ਵਿੱਚ ਰਿਟਰਨ ਨਾ ਭਰਨ ਦੇ ਨਿਯਮ ਲਈ",
    "Can you file Form 15H?": "ਕੀ ਤੁਸੀਂ Form 15H ਦੇ ਸਕਦੇ ਹੋ?",
    "Senior Citizens Savings Scheme": "ਸੀਨੀਅਰ ਨਾਗਰਿਕ ਬੱਚਤ ਸਕੀਮ (SCSS)",
    "Health insurance deduction (80D)": "ਸਿਹਤ ਬੀਮਾ ਕਟੌਤੀ (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "ਸਾਲ ਦੀ ਆਪਣੀ ਪੈਨਸ਼ਨ, ਵਿਆਜ ਜਾਂ ਕਿਰਾਇਆ ਭਰੋ।",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 ਮਾਰਚ 2027 ਨੂੰ ਆਪਣੀ ਉਮਰ ਭਰੋ। ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦੀ ਉੱਚੀ ਟੈਕਸ-ਮੁਕਤ ਹੱਦ 60 'ਤੇ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ ਅਤੇ 80 'ਤੇ ਫਿਰ ਵਧਦੀ ਹੈ।",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "ਇਹ ਕੈਲਕੁਲੇਟਰ ਉਨ੍ਹਾਂ ਲਈ ਹੈ ਜੋ ਸਾਲ ਵਿੱਚ ਕਿਸੇ ਵੀ ਸਮੇਂ 60 ਜਾਂ ਵੱਧ ਉਮਰ ਦੇ ਹਨ। ਘੱਟ ਉਮਰ ਦੇ ਟੈਕਸਦਾਤਾ ਇਨਕਮ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ ਵਰਤਣ।",
    "Check the age: it should be your age in years.": "ਉਮਰ ਜਾਂਚੋ: ਇਹ ਸਾਲਾਂ ਵਿੱਚ ਤੁਹਾਡੀ ਉਮਰ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।",
    "Both regimes give the same tax.": "ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਟੈਕਸ ਬਰਾਬਰ ਹੈ।",
    "Non-resident.": "ਗ਼ੈਰ-ਨਿਵਾਸੀ।",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "ਗ਼ੈਰ-ਨਿਵਾਸੀ ਲਈ ਨਾ ਉੱਚੀ ਟੈਕਸ-ਮੁਕਤ ਹੱਦ ਹੈ, ਨਾ 80TTB, ਨਾ ਛੋਟ (rebate), ਇਸ ਲਈ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਟੈਕਸ ₹2.5 ਲੱਖ ਤੋਂ ਉੱਪਰ ਦੀ ਆਮਦਨ 'ਤੇ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ।",
    "80TTB.": "80TTB।", "TDS.": "TDS।", "Form 121.": "Form 121।",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "ਸਾਲ ਦਾ ਤੁਹਾਡਾ ਟੈਕਸ ਸਿਫ਼ਰ ਹੈ, ਇਸ ਲਈ ਵਿਆਜ 'ਤੇ TDS ਰੋਕਣ ਲਈ ਤੁਸੀਂ ਹਰ ਬੈਂਕ ਨੂੰ Form 121 ਐਲਾਨ (ਪੁਰਾਣਾ Form 15H) ਦੇ ਸਕਦੇ ਹੋ।",
    "No advance tax.": "ਅਗਾਊਂ ਟੈਕਸ ਨਹੀਂ।",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "ਤੁਸੀਂ 60 ਜਾਂ ਵੱਧ ਉਮਰ ਦੇ ਨਿਵਾਸੀ ਹੋ ਅਤੇ ਤੁਹਾਡੀ ਕੋਈ ਕਾਰੋਬਾਰੀ ਆਮਦਨ ਨਹੀਂ, ਇਸ ਲਈ ਬਕਾਇਆ ਟੈਕਸ ਰਿਟਰਨ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇੱਕੋ ਵਾਰ ਵਿੱਚ ਭਰ ਸਕਦੇ ਹੋ।",
    "Advance tax applies.": "ਅਗਾਊਂ ਟੈਕਸ ਲਾਗੂ ਹੈ।",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ਕਾਰੋਬਾਰ ਜਾਂ ਪੇਸ਼ੇ ਦੀ ਆਮਦਨ ਹੋਣ 'ਤੇ ਸੀਨੀਅਰ ਨਾਗਰਿਕਾਂ ਵਾਲੀ ਛੋਟ ਨਹੀਂ ਮਿਲਦੀ, ਇਸ ਲਈ TDS ਤੋਂ ਬਾਅਦ ਬਚਿਆ ਟੈਕਸ ₹10,000 ਜਾਂ ਵੱਧ ਹੋਵੇ ਤਾਂ ਕਿਸ਼ਤਾਂ ਵਿੱਚ ਟੈਕਸ ਭਰੋ।",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ਗ਼ੈਰ-ਨਿਵਾਸੀ ਹੋਣ ਕਾਰਨ, TDS ਤੋਂ ਬਾਅਦ ਬਚਿਆ ਟੈਕਸ ₹10,000 ਜਾਂ ਵੱਧ ਹੋਵੇ ਤਾਂ ਕਿਸ਼ਤਾਂ ਵਿੱਚ ਟੈਕਸ ਭਰੋ।",
    "You may not need to file a return.": "ਸ਼ਾਇਦ ਤੁਹਾਨੂੰ ਰਿਟਰਨ ਭਰਨ ਦੀ ਲੋੜ ਨਹੀਂ।",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 ਜਾਂ ਵੱਧ ਉਮਰ ਵਿੱਚ, ਜੇ ਸਿਰਫ਼ ਪੈਨਸ਼ਨ ਅਤੇ ਵਿਆਜ ਹੈ ਅਤੇ ਸਭ ਉਸੇ ਇੱਕ ਬੈਂਕ ਵਿੱਚ ਹੈ ਜੋ ਤੁਹਾਡੀ ਪੈਨਸ਼ਨ ਦਿੰਦਾ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਉਸ ਬੈਂਕ ਨੂੰ Form 125 (ਇਸ ਨੇ Form 12BBA ਦੀ ਥਾਂ ਲਈ ਹੈ) "
        "ਦੇ ਸਕਦੇ ਹੋ ਅਤੇ ਬੈਂਕ ਤੁਹਾਡਾ ਟੈਕਸ ਕੱਟ ਲੈਂਦਾ ਹੈ। ਵੱਧ ਕੱਟੇ ਟੈਕਸ ਦਾ ਰਿਫੰਡ ਚਾਹੀਦਾ ਹੈ ਜਾਂ ਹੋਰ ਆਮਦਨ ਹੈ, ਤਾਂ ਫਿਰ ਵੀ ਰਿਟਰਨ ਭਰਨੀ ਪਵੇਗੀ।",
    "The no-return rule for age 75 and over does not apply yet.": "75 ਅਤੇ ਉੱਪਰ ਦੀ ਉਮਰ ਵਿੱਚ ਰਿਟਰਨ ਨਾ ਭਰਨ ਦਾ ਨਿਯਮ ਹਾਲੇ ਲਾਗੂ ਨਹੀਂ ਹੁੰਦਾ।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "ਇਸ ਲਈ ਸਿਰਫ਼ ਪੈਨਸ਼ਨ ਅਤੇ ਵਿਆਜ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਵਿਆਜ ਉਸੇ ਬੈਂਕ ਤੋਂ ਜੋ ਤੁਹਾਡੀ ਪੈਨਸ਼ਨ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਕਿਰਾਇਆ, SCSS ਜਾਂ ਸਾਲਾਨਾ ਰਾਸ਼ੀ ਵਰਗੀ ਕੋਈ ਹੋਰ ਆਮਦਨ ਨਹੀਂ।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "ਇਸ ਲਈ ਸਿਰਫ਼ ਪੈਨਸ਼ਨ ਅਤੇ ਵਿਆਜ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਵਿਆਜ ਉਸੇ ਬੈਂਕ ਤੋਂ ਜੋ ਤੁਹਾਡੀ ਪੈਨਸ਼ਨ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਕਿਰਾਇਆ, SCSS ਜਾਂ ਸਾਲਾਨਾ ਰਾਸ਼ੀ ਵਰਗੀ ਕੋਈ ਹੋਰ ਆਮਦਨ ਨਹੀਂ। "
        "ਜੇ ਤੁਹਾਡੀ ਪੈਨਸ਼ਨ ਅਤੇ ਵਿਆਜ ਇੱਕੋ ਬੈਂਕ ਵਿੱਚ ਹਨ ਤਾਂ ਡੱਬੇ 'ਤੇ ਨਿਸ਼ਾਨ ਲਾਓ।",
    "Taxed as salary": "ਤਨਖਾਹ ਵਾਂਗ ਟੈਕਸਯੋਗ", "Standard deduction on it": "ਉਸ 'ਤੇ ਮਿਆਰੀ ਕਟੌਤੀ",
    "Bank, co-operative and post office deposit interest": "ਬੈਂਕ, ਸਹਿਕਾਰੀ ਬੈਂਕ ਅਤੇ ਡਾਕਘਰ ਜਮ੍ਹਾਂ ਦਾ ਵਿਆਜ",
    "SCSS interest": "SCSS ਦਾ ਵਿਆਜ", "No standard deduction": "ਕੋਈ ਮਿਆਰੀ ਕਟੌਤੀ ਨਹੀਂ",
    "Rent after the 30% deduction": "30% ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ ਕਿਰਾਇਆ",
    "New regime: income taxed at slab rates": "ਨਵੀਂ ਪ੍ਰਣਾਲੀ: ਸਲੈਬ ਦਰਾਂ 'ਤੇ ਟੈਕਸ ਵਾਲੀ ਆਮਦਨ",
    "New regime: tax with cess": "ਨਵੀਂ ਪ੍ਰਣਾਲੀ: ਸੈੱਸ (cess) ਸਮੇਤ ਟੈਕਸ",
    "Old regime: income before deductions": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ: ਕਟੌਤੀਆਂ ਤੋਂ ਪਹਿਲਾਂ ਆਮਦਨ",
    "Less 80TTB": "ਘਟਾਓ: 80TTB", "Less other old-regime deductions": "ਘਟਾਓ: ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦੀਆਂ ਹੋਰ ਕਟੌਤੀਆਂ",
    "80C, 80D and the like": "80C, 80D ਵਗੈਰਾ",
    "Old regime: income taxed at slab rates": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ: ਸਲੈਬ ਦਰਾਂ 'ਤੇ ਟੈਕਸ ਵਾਲੀ ਆਮਦਨ",
    "Old regime: tax with cess": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ: ਸੈੱਸ (cess) ਸਮੇਤ ਟੈਕਸ", "The cheaper regime": "ਸਸਤੀ ਪ੍ਰਣਾਲੀ",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "ਵਿਆਜ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ, ਭਾਵੇਂ TDS ਕੱਟਿਆ ਹੋਵੇ ਜਾਂ ਨਹੀਂ; ਆਪਣਾ Form 26AS ਅਤੇ AIS ਜਾਂਚੋ। ਕਿਰਾਇਆ 30% ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ ਵਿਖਾਇਆ ਗਿਆ ਹੈ, ਨਗਰਪਾਲਿਕਾ ਟੈਕਸ ਤੋਂ ਬਿਨਾਂ; "
        "ਹੋਮ ਲੋਨ ਦੇ ਵਿਆਜ ਦੀ ਕਟੌਤੀ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦੀਆਂ ਕਟੌਤੀਆਂ ਵਿੱਚ ਜੋੜੋ।",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "ਤੁਹਾਡਾ ਟੈਕਸ: $2 ਪ੍ਰਣਾਲੀ ਵਿੱਚ <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "ਤੁਹਾਡਾ ਟੈਕਸ: $2 ਪ੍ਰਣਾਲੀ ਵਿੱਚ $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "ਕੋਈ ਟੈਕਸ ਨਹੀਂ: $1 ਪ੍ਰਣਾਲੀ ਵਿੱਚ <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "ਕੋਈ ਟੈਕਸ ਨਹੀਂ: $1 ਪ੍ਰਣਾਲੀ ਵਿੱਚ ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 ਪ੍ਰਣਾਲੀ $2 ਸਸਤੀ ਹੈ।"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "ਬੈਂਕ, ਸਹਿਕਾਰੀ ਬੈਂਕ ਅਤੇ ਡਾਕਘਰ ਜਮ੍ਹਾਂ ਦੇ ਤੁਹਾਡੇ ਵਿਆਜ ਵਿੱਚੋਂ $1 ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਘਟਾਇਆ ਜਾ ਸਕਦਾ ਹੈ$2। ਸਾਲਾਨਾ ਰਾਸ਼ੀ ਅਤੇ ਹੋਰ ਆਮਦਨ ਨਹੀਂ ਗਿਣੀਆਂ ਜਾਂਦੀਆਂ।"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "ਜੇ ਜਮ੍ਹਾਂ ਦਾ ਤੁਹਾਡਾ ਪੂਰਾ ਵਿਆਜ $1 ਇੱਕੋ ਬੈਂਕ ਵਿੱਚ ਹੈ, ਤਾਂ ਉਹ ਬੈਂਕ ਉਸ 'ਤੇ 10% TDS ($2) ਕੱਟਦਾ ਹੈ ਕਿਉਂਕਿ ਇਹ ₹1 ਲੱਖ ਤੋਂ ਵੱਧ ਹੈ, ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ Form 121 ਨਾ ਦਿਓ। "
     "ਕਈ ਬੈਂਕਾਂ ਦਾ ਵਿਆਜ ਹਰ ਬੈਂਕ ਵਿੱਚ ਵੱਖਰਾ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ।"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "ਜਦੋਂ ਤੱਕ ਹਰ ਬੈਂਕ, ਡਾਕਘਰ ਜਾਂ ਸਹਿਕਾਰੀ ਬੈਂਕ ਵਿੱਚ ਵਿਆਜ ਸਾਲ ਵਿੱਚ ₹1 ਲੱਖ ਜਾਂ ਘੱਟ ਰਹੇ, ਜਮ੍ਹਾਂ ਦੇ ਤੁਹਾਡੇ $1 ਦੇ ਵਿਆਜ 'ਤੇ TDS ਨਹੀਂ ਕੱਟਿਆ ਜਾਂਦਾ।"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ $1, ਪੁਰਾਣੀ ਵਿੱਚ $2, ਪੈਨਸ਼ਨ ਤੋਂ ਵੱਧ ਨਹੀਂ"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 ਤੱਕ ਸਿਫ਼ਰ; ਛੋਟ (rebate) $2 ਤੱਕ ਦੀ ਆਮਦਨ ਨੂੰ ਟੈਕਸ-ਮੁਕਤ ਕਰਦੀ ਹੈ"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "ਜਮ੍ਹਾਂ ਅਤੇ SCSS ਦੇ ਵਿਆਜ ਦੇ $1 ਤੱਕ"),
    (r"^Nil up to " + A + r" for your age$", "ਤੁਹਾਡੀ ਉਮਰ ਲਈ $1 ਤੱਕ ਸਿਫ਼ਰ"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 ਸਾਲ ਦੀ ਉਮਰ ਵਿੱਚ ਤੁਸੀਂ $2 ਵਾਲੇ ਸਮੂਹ ਵਿੱਚ ਹੋ: ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਆਮਦਨ ਦੇ ਪਹਿਲੇ $3 ਟੈਕਸ-ਮੁਕਤ ਹਨ।"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 ਸਾਲ ਦੀ ਉਮਰ ਵਿੱਚ ਤੁਸੀਂ $2 ਵਾਲੇ ਸਮੂਹ ਵਿੱਚ ਹੋ: ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਆਮਦਨ ਦੇ ਪਹਿਲੇ $3 ਸਿਰਫ਼ ਨਿਵਾਸੀਆਂ ਲਈ ਟੈਕਸ-ਮੁਕਤ ਹਨ, ਇਸ ਲਈ ਗ਼ੈਰ-ਨਿਵਾਸੀਆਂ 'ਤੇ ਟੈਕਸ ₹2.5 ਲੱਖ ਤੋਂ ਉੱਪਰ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ।"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "ਸੀਨੀਅਰ ਨਾਗਰਿਕ ਵਜੋਂ $1 ਲਈ ਮੇਰਾ ਟੈਕਸ: $3 ਪ੍ਰਣਾਲੀ ਵਿੱਚ $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, ਐਨੂਇਟੀ ਜਾਂ ਕਿਰਾਇਆ",
    "Open if you have any other income":
        "ਕੋਈ ਹੋਰ ਆਮਦਨ ਹੋਵੇ ਤਾਂ ਖੋਲ੍ਹੋ",
})
