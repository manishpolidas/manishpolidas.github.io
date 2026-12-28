"""Punjabi page pa/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ਕਿਰਾਏ ਦੀ ਆਮਦਨ 'ਤੇ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    title=f"ਕਿਰਾਏ ਦੀ ਆਮਦਨ 'ਤੇ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ: 30% ਕਟੌਤੀ, ਵਿਆਜ, TDS, ਪੰਜਾਬੀ ਵਿੱਚ, {Y} | {C.SITE_NAME}",
    desc="ਕਿਰਾਏ 'ਤੇ ਦਿੱਤੇ ਘਰ ਦਾ ਕਿਰਾਇਆ ਅਤੇ ਖ਼ਰਚ ਭਰੋ: ਮਕਾਨ ਤੋਂ ਆਮਦਨ ਜਾਂ ਘਾਟਾ, 30% ਕਟੌਤੀ, ਜਾਇਦਾਦ ਟੈਕਸ, ਕਰਜ਼ੇ ਦਾ ਵਿਆਜ, ਕਿਰਾਏਦਾਰ ਦਾ TDS ਅਤੇ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਟੈਕਸ।",
    blurb="ਕਿਰਾਏ 'ਤੇ ਦਿੱਤੇ ਘਰ ਦਾ ਟੈਕਸ: 30% ਕਟੌਤੀ, ਜਾਇਦਾਦ ਟੈਕਸ, ਕਰਜ਼ੇ ਦਾ ਵਿਆਜ, ਘਾਟਾ, ਸਹਿ-ਮਾਲਕ ਅਤੇ TDS, ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ।",
    h1="ਕਿਰਾਏ ਦੀ ਆਮਦਨ 'ਤੇ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    lede="ਕਿਰਾਏ 'ਤੇ ਦਿੱਤੇ ਘਰ ਦਾ ਕਿਰਾਇਆ ਅਤੇ ਉਸ 'ਤੇ ਤੁਹਾਡੇ ਖ਼ਰਚ ਭਰੋ। ਤੁਹਾਨੂੰ ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਤੋਂ ਆਮਦਨ ਜਾਂ ਘਾਟਾ ਮਿਲੇਗਾ, ਘਾਟੇ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਹੁਣ ਕੰਮ ਆਉਂਦਾ ਹੈ, "
         "ਤੁਹਾਡਾ ਕਿਰਾਏਦਾਰ ਕਿੰਨਾ TDS ਕੱਟ ਸਕਦਾ ਹੈ, ਅਤੇ ਪੁਰਾਣੀ ਅਤੇ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਤੁਹਾਡਾ ਟੈਕਸ।",
    small="ਕਿਰਾਇਆ ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਦੀ ਆਮਦਨ ਮੰਨਿਆ ਗਿਆ ਹੈ। ਇਹ ਮੰਨ ਕੇ ਚੱਲਿਆ ਗਿਆ ਹੈ ਕਿ ਘਰ ਰਿਹਾਇਸ਼ੀ ਹੈ, ਪੂਰਾ ਟੈਕਸ ਸਾਲ ਕਿਰਾਏ 'ਤੇ ਰਿਹਾ ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਘੱਟ ਮਹੀਨੇ ਨਾ ਭਰੋ, ਘਰ ਤੁਹਾਡਾ ਹੈ, "
          "ਅਤੇ 2% ਜਾਂ 10% TDS ਕਿਰਾਏਦਾਰ ਦੀ ਕਿਸਮ 'ਤੇ ਨਿਰਭਰ ਹੈ। ਵਿਦੇਸ਼ ਵਿੱਚ ਭਰਿਆ ਵਿਆਜ, ਘਰ ਦੀ ਕਾਰੋਬਾਰੀ ਵਰਤੋਂ ਅਤੇ ਵਸਤੂ ਦੇ ਰੂਪ ਵਿੱਚ ਕਿਰਾਇਆ ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ। " + SHORT,
    secs=[("ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ", [
        "ਸਾਲਾਨਾ ਮੁੱਲ (annual value): ਘਰ ਜਿੰਨਾ ਕਿਰਾਇਆ ਲਿਆ ਸਕਦਾ ਹੈ ਅਤੇ ਜੋ ਕਿਰਾਇਆ ਤੁਹਾਨੂੰ ਮਿਲਦਾ ਹੈ, ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਜੋ ਵੱਧ ਹੋਵੇ। ਸਾਲ ਦੇ ਕੁਝ ਹਿੱਸੇ ਘਰ ਖਾਲੀ ਰਿਹਾ "
        "ਅਤੇ ਕਿਰਾਇਆ ਉਸ ਤੋਂ ਘੱਟ ਰਿਹਾ ਜਿੰਨਾ ਮਿਲ ਸਕਦਾ ਸੀ, ਤਾਂ ਜੋ ਕਿਰਾਇਆ ਮਿਲਿਆ ਉਹੀ।",
        "ਜਾਇਦਾਦ ਟੈਕਸ ਘਟਾਓ: ਸਾਲ ਵਿੱਚ ਤੁਹਾਡਾ ਭਰਿਆ ਨਗਰਪਾਲਿਕਾ ਟੈਕਸ ਘਟਦਾ ਹੈ। ਕਿਰਾਏਦਾਰ ਦਾ ਭਰਿਆ ਟੈਕਸ ਨਹੀਂ।",
        "30% ਘਟਾਓ: ਬਚੇ ਹਿੱਸੇ ਦਾ 30%, ਮੁਰੰਮਤ ਅਤੇ ਸਾਂਭ-ਸੰਭਾਲ ਲਈ। ਕੋਈ ਬਿੱਲ ਨਹੀਂ ਚਾਹੀਦਾ।",
        "ਵਿਆਜ ਘਟਾਓ: ਘਰ ਦੇ ਕਰਜ਼ੇ ਦਾ ਪੂਰਾ ਵਿਆਜ, ਕੋਈ ਹੱਦ ਨਹੀਂ। ਘਰ ਪੂਰਾ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਵਿਆਜ ਪੰਜ ਹਿੱਸਿਆਂ ਵਿੱਚ ਆਉਂਦਾ ਹੈ।",
        "ਬਚੇ 'ਤੇ ਟੈਕਸ: ਮੁਨਾਫ਼ਾ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਵਿੱਚ ਜੁੜਦਾ ਹੈ। ਘਾਟਾ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ₹2 ਲੱਖ ਤੱਕ ਘਟਦਾ ਹੈ, ਨਵੀਂ ਵਿੱਚ ਬਿਲਕੁਲ ਨਹੀਂ।"]),
          ("ਧਿਆਨ ਰੱਖੋ", [
        "30% ਵਿੱਚ ਹੀ ਮੁਰੰਮਤ, ਕਿਰਾਇਆ ਵਸੂਲੀ ਅਤੇ ਸਾਂਭ-ਸੰਭਾਲ ਦਾ ਸਾਰਾ ਖ਼ਰਚ ਸ਼ਾਮਲ ਹੈ; ਮੁਰੰਮਤ ਵੱਖਰੀ ਨਾ ਘਟਾਓ।",
        "TDS ਕੱਟਿਆ ਹੋਵੇ ਤਾਂ ਵੀ ਪੂਰਾ ਕਿਰਾਇਆ ਵਿਖਾਓ, ਫਿਰ Form 26AS ਤੋਂ TDS ਦਾ ਕ੍ਰੈਡਿਟ ਲਓ।",
        "ਵਿਅਕਤੀ ਜਾਂ HUF ਕਿਰਾਏਦਾਰ ਕਿਰਾਇਆ ₹50,000 ਮਹੀਨੇ ਤੋਂ ਵੱਧ ਹੋਵੇ ਤਾਂ 2% ਕੱਟਦਾ ਹੈ; ਕੰਪਨੀ ਜਾਂ ਫ਼ਰਮ ਇਮਾਰਤ ਲਈ 10% (ਧਾਰਾ 393)।",
        "ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਕਿਰਾਏ ਦੇ ਘਰ ਦਾ ਘਾਟਾ ਤੁਹਾਡਾ ਤਨਖਾਹ ਟੈਕਸ ਨਹੀਂ ਘਟਾਉਂਦਾ ਅਤੇ ਹਮੇਸ਼ਾ ਲਈ ਚਲਾ ਜਾਂਦਾ ਹੈ। ਘਾਟਾ ਵੱਡਾ ਹੋਵੇ ਤਾਂ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।",
        "ਸਹਿ-ਮਾਲਕ ਆਪਣਾ-ਆਪਣਾ ਹਿੱਸਾ ਵਿਖਾਉਂਦੇ ਹਨ, ਜੇ ਡੀਡ ਵਿੱਚ ਹਿੱਸੇ ਲਿਖੇ ਹੋਣ ਅਤੇ ਹਰ ਇੱਕ ਨੇ ਆਪਣੇ ਪੈਸੇ ਨਾਲ ਭਰਿਆ ਹੋਵੇ।"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "ਕਿਰਾਇਆ", "Rent you get each month": "ਹਰ ਮਹੀਨੇ ਮਿਲਣ ਵਾਲਾ ਕਿਰਾਇਆ", "From your tenant, before any TDS they cut": "ਕਿਰਾਏਦਾਰ ਤੋਂ, ਉਸ ਦੇ ਕੱਟੇ TDS ਤੋਂ ਪਹਿਲਾਂ",
    "Months the home was let out": "ਕਿੰਨੇ ਮਹੀਨੇ ਘਰ ਕਿਰਾਏ 'ਤੇ ਰਿਹਾ",
    "Blank means all 12. Fewer means it stood empty for part of the year": "ਖਾਲੀ ਦਾ ਮਤਲਬ ਪੂਰੇ 12। ਘੱਟ ਦਾ ਮਤਲਬ ਸਾਲ ਦੇ ਕੁਝ ਹਿੱਸੇ ਘਰ ਖਾਲੀ ਰਿਹਾ",
    "Rent it could fetch each month": "ਹਰ ਮਹੀਨੇ ਇਹ ਕਿੰਨਾ ਕਿਰਾਇਆ ਲਿਆ ਸਕਦਾ ਹੈ",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "ਸਿਰਫ਼ ਜੇ ਇਹ ਤੁਹਾਨੂੰ ਮਿਲਣ ਵਾਲੇ ਕਿਰਾਏ ਤੋਂ ਵੱਧ ਹੋਵੇ, ਜਿਵੇਂ ਬਾਜ਼ਾਰ ਤੋਂ ਘੱਟ ਕਿਰਾਇਆ। ਖਾਲੀ: ਜੋ ਕਿਰਾਇਆ ਮਿਲਦਾ ਹੈ",
    "Rent you could not recover this year": "ਇਸ ਸਾਲ ਜੋ ਕਿਰਾਇਆ ਵਸੂਲ ਨਹੀਂ ਹੋ ਸਕਿਆ",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "ਜੋ ਕਿਰਾਇਆ ਕਿਰਾਏਦਾਰ ਨੇ ਕਦੇ ਨਹੀਂ ਦਿੱਤਾ ਅਤੇ ਤੁਸੀਂ ਵਸੂਲਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ। ਸ਼ਰਤਾਂ ਅੰਗਰੇਜ਼ੀ ਪੰਨੇ 'ਤੇ ਹਨ",
    "Your share of the home, %": "ਘਰ ਵਿੱਚ ਤੁਹਾਡਾ ਹਿੱਸਾ, %",
    "Co-owners each report their own share. Blank means you own all of it": "ਹਰ ਸਹਿ-ਮਾਲਕ ਆਪਣਾ ਹਿੱਸਾ ਵਿਖਾਉਂਦਾ ਹੈ। ਖਾਲੀ ਦਾ ਮਤਲਬ ਪੂਰਾ ਘਰ ਤੁਹਾਡਾ ਹੈ",
    "What you pay": "ਤੁਸੀਂ ਕੀ ਭਰਦੇ ਹੋ", "Property tax you paid this year": "ਇਸ ਸਾਲ ਤੁਹਾਡਾ ਭਰਿਆ ਜਾਇਦਾਦ ਟੈਕਸ",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "ਨਗਰਪਾਲਿਕਾ ਨੂੰ ਇਸ ਟੈਕਸ ਸਾਲ ਵਿੱਚ ਤੁਹਾਡਾ ਭਰਿਆ ਟੈਕਸ, ਭਾਵੇਂ ਉਹ ਕਿਸੇ ਵੀ ਸਾਲ ਦਾ ਹੋਵੇ",
    "Home-loan interest for the year": "ਸਾਲ ਦਾ ਹੋਮ ਲੋਨ ਵਿਆਜ",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "ਪੂਰੇ ਘਰ ਦਾ; ਤੁਹਾਡਾ ਹਿੱਸਾ ਆਪਣੇ-ਆਪ ਨਿਕਲਦਾ ਹੈ। ਕਿਰਾਏ ਦੇ ਘਰ 'ਤੇ ਕੋਈ ਹੱਦ ਨਹੀਂ",
    "Interest paid before the home was finished": "ਘਰ ਪੂਰਾ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਭਰਿਆ ਵਿਆਜ",
    "Home finished this year: part 1 of 5": "ਘਰ ਇਸ ਸਾਲ ਪੂਰਾ ਹੋਇਆ: 5 ਵਿੱਚੋਂ ਹਿੱਸਾ 1", "Finished last year: part 2 of 5": "ਪਿਛਲੇ ਸਾਲ ਪੂਰਾ ਹੋਇਆ: 5 ਵਿੱਚੋਂ ਹਿੱਸਾ 2",
    "Finished 2 years ago: part 3 of 5": "2 ਸਾਲ ਪਹਿਲਾਂ ਪੂਰਾ ਹੋਇਆ: 5 ਵਿੱਚੋਂ ਹਿੱਸਾ 3", "Finished 3 years ago: part 4 of 5": "3 ਸਾਲ ਪਹਿਲਾਂ ਪੂਰਾ ਹੋਇਆ: 5 ਵਿੱਚੋਂ ਹਿੱਸਾ 4",
    "Finished 4 years ago: part 5 of 5": "4 ਸਾਲ ਪਹਿਲਾਂ ਪੂਰਾ ਹੋਇਆ: 5 ਵਿੱਚੋਂ ਹਿੱਸਾ 5",
    "It is claimed in five equal parts from the year the home is finished": "ਇਹ ਘਰ ਪੂਰਾ ਹੋਣ ਵਾਲੇ ਸਾਲ ਤੋਂ ਪੰਜ ਬਰਾਬਰ ਹਿੱਸਿਆਂ ਵਿੱਚ ਘਟਦਾ ਹੈ",
    "Total interest paid before it was finished": "ਪੂਰਾ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਭਰਿਆ ਕੁੱਲ ਵਿਆਜ", "All of it, from your lender’s certificates": "ਪੂਰਾ, ਤੁਹਾਡੇ ਕਰਜ਼ਾ ਦੇਣ ਵਾਲੇ ਦੇ ਸਰਟੀਫ਼ਿਕੇਟਾਂ ਤੋਂ",
    "House property loss brought forward": "ਅੱਗੇ ਲਿਆਂਦਾ ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਦਾ ਘਾਟਾ",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "ਪਿਛਲੇ ਟੈਕਸ ਸਾਲਾਂ ਤੋਂ, 8 ਸਾਲ ਪਿੱਛੇ ਤੱਕ; ਪਹਿਲਾਂ ਇਸ ਸਾਲ ਦੇ ਕਿਰਾਏ ਤੋਂ ਘਟਦਾ ਹੈ",
    "Your tenant": "ਤੁਹਾਡਾ ਕਿਰਾਏਦਾਰ", "Who pays you rent": "ਤੁਹਾਨੂੰ ਕਿਰਾਇਆ ਕੌਣ ਦਿੰਦਾ ਹੈ", "An individual or HUF": "ਕੋਈ ਵਿਅਕਤੀ ਜਾਂ HUF",
    "A company, firm or audited business": "ਕੋਈ ਕੰਪਨੀ, ਫ਼ਰਮ ਜਾਂ ਆਡਿਟ ਵਾਲਾ ਕਾਰੋਬਾਰ", "Decides the TDS rate, if any": "ਇਸੇ ਨਾਲ TDS ਦੀ ਦਰ ਤੈਅ ਹੁੰਦੀ ਹੈ, ਜੇ ਲੱਗੇ",
    "Your other income, to work out the tax": "ਟੈਕਸ ਕੱਢਣ ਲਈ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ", "Other income a year": "ਸਾਲ ਦੀ ਹੋਰ ਆਮਦਨ",
    "Old-regime deductions": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦੀਆਂ ਕਟੌਤੀਆਂ",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS ਅਤੇ ਬਾਕੀ, ਸਿਰਫ਼ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਲਈ",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS ਅਤੇ ਬਾਕੀ (ਹੁਣ ਧਾਰਾ 123 ਤੋਂ 154), ਸਿਰਫ਼ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਲਈ",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "ਹਰ ਮਹੀਨੇ ਮਿਲਣ ਵਾਲਾ ਕਿਰਾਇਆ ਭਰੋ।",
    "Your share should be more than 0% and at most 100%.": "ਤੁਹਾਡਾ ਹਿੱਸਾ 0% ਤੋਂ ਵੱਧ ਅਤੇ ਵੱਧ ਤੋਂ ਵੱਧ 100% ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।",
    "Months let out should be between 0 and 12.": "ਕਿਰਾਏ ਦੇ ਮਹੀਨੇ 0 ਤੋਂ 12 ਦੇ ਵਿਚਕਾਰ ਹੋਣੇ ਚਾਹੀਦੇ ਹਨ।",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "ਮਕਾਨ ਤੋਂ ਆਪਣੀ ਆਮਦਨ ਵੇਖਣ ਲਈ ਮਿਲਣ ਵਾਲਾ ਮਹੀਨਾਵਾਰ ਕਿਰਾਇਆ, ਜਾਂ ਤੁਹਾਡਾ ਭਰਿਆ ਵਿਆਜ ਅਤੇ ਜਾਇਦਾਦ ਟੈਕਸ ਭਰੋ।",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "ਜੋ ਕਿਰਾਇਆ ਵਸੂਲ ਨਹੀਂ ਹੋਇਆ ਉਹ ਕਿਰਾਏ ਦੇ ਮਹੀਨਿਆਂ ਦੇ ਕਿਰਾਏ ਤੋਂ ਵੱਧ ਹੈ। ਦੋਵੇਂ ਅੰਕੜੇ ਜਾਂਚੋ।",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਘਾਟਾ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਨਹੀਂ ਘਟਾ ਸਕਦਾ, ਇਸ ਲਈ ਉੱਥੇ ਤੁਹਾਡਾ ਟੈਕਸ ਨਹੀਂ ਬਦਲਦਾ।",
    "Vacancy relief.": "ਖਾਲੀ ਰਹਿਣ ਦੀ ਰਾਹਤ।", "The annual value is the higher figure.": "ਸਾਲਾਨਾ ਮੁੱਲ ਵੱਡਾ ਅੰਕੜਾ ਹੈ।",
    "Your tenant should cut tax.": "ਤੁਹਾਡੇ ਕਿਰਾਏਦਾਰ ਨੂੰ ਟੈਕਸ ਕੱਟਣਾ ਚਾਹੀਦਾ ਹੈ।",
    "Annual value": "ਸਾਲਾਨਾ ਮੁੱਲ (annual value)", "Annual value, your share": "ਸਾਲਾਨਾ ਮੁੱਲ, ਤੁਹਾਡਾ ਹਿੱਸਾ",
    "Less property tax you paid": "ਘਟਾਓ: ਤੁਹਾਡਾ ਭਰਿਆ ਜਾਇਦਾਦ ਟੈਕਸ", "Less 30% standard deduction": "ਘਟਾਓ: 30% ਮਿਆਰੀ ਕਟੌਤੀ",
    "Less home-loan interest": "ਘਟਾਓ: ਹੋਮ ਲੋਨ ਦਾ ਵਿਆਜ", "Less loss brought forward": "ਘਟਾਓ: ਅੱਗੇ ਲਿਆਂਦਾ ਘਾਟਾ",
    "Loss from house property": "ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਤੋਂ ਘਾਟਾ", "Income or loss from house property": "ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਤੋਂ ਆਮਦਨ ਜਾਂ ਘਾਟਾ",
    "Carried forward, old regime": "ਅੱਗੇ ਲਿਜਾਇਆ ਗਿਆ, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ",
    "Earlier loss still to carry forward": "ਪਹਿਲਾਂ ਦਾ ਘਾਟਾ ਜੋ ਹਾਲੇ ਅੱਗੇ ਜਾਣਾ ਹੈ", "New regime tax": "ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ",
    "TDS your tenant may cut": "ਕਿਰਾਏਦਾਰ ਜੋ TDS ਕੱਟ ਸਕਦਾ ਹੈ",
    "Rent for the year": "ਸਾਲ ਦਾ ਕਿਰਾਇਆ", "Less rent you couldn’t recover": "ਘਟਾਓ: ਜੋ ਕਿਰਾਇਆ ਵਸੂਲ ਨਹੀਂ ਹੋਇਆ",
    "Left out if the tenant defaulted and you took the steps the rules ask": "ਛੱਡਿਆ ਗਿਆ, ਜੇ ਕਿਰਾਏਦਾਰ ਨੇ ਨਹੀਂ ਦਿੱਤਾ ਅਤੇ ਤੁਸੀਂ ਨਿਯਮਾਂ ਵਿੱਚ ਦੱਸੇ ਕਦਮ ਚੁੱਕੇ",
    "Rent it could fetch": "ਇਹ ਕਿੰਨਾ ਕਿਰਾਇਆ ਲਿਆ ਸਕਦਾ ਹੈ",
    "Empty part of the year and the rent is lower, so the rent received": "ਸਾਲ ਦੇ ਕੁਝ ਹਿੱਸੇ ਖਾਲੀ ਰਿਹਾ ਅਤੇ ਕਿਰਾਇਆ ਘੱਟ ਹੈ, ਇਸ ਲਈ ਮਿਲਿਆ ਕਿਰਾਇਆ",
    "The higher of the rent it could fetch and the rent received": "ਜਿੰਨਾ ਕਿਰਾਇਆ ਲਿਆ ਸਕਦਾ ਹੈ ਅਤੇ ਜੋ ਮਿਲਿਆ, ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਵੱਧ",
    "Your share": "ਤੁਹਾਡਾ ਹਿੱਸਾ", "Less property tax paid": "ਘਟਾਓ: ਭਰਿਆ ਜਾਇਦਾਦ ਟੈਕਸ",
    "Tax you paid to the local body in the year": "ਸਾਲ ਵਿੱਚ ਸਥਾਨਕ ਸੰਸਥਾ ਨੂੰ ਤੁਹਾਡਾ ਭਰਿਆ ਟੈਕਸ",
    "Tax you paid to the local body in the year, your share": "ਸਾਲ ਵਿੱਚ ਸਥਾਨਕ ਸੰਸਥਾ ਨੂੰ ਤੁਹਾਡਾ ਭਰਿਆ ਟੈਕਸ, ਤੁਹਾਡਾ ਹਿੱਸਾ",
    "Net annual value": "ਸ਼ੁੱਧ ਸਾਲਾਨਾ ਮੁੱਲ", "Less 30%": "ਘਟਾਓ: 30%", "A flat allowance for repairs; no bills needed": "ਮੁਰੰਮਤ ਦੀ ਸਿੱਧੀ ਛੋਟ; ਕੋਈ ਬਿੱਲ ਨਹੀਂ ਚਾਹੀਦਾ",
    "Less interest": "ਘਟਾਓ: ਵਿਆਜ", "In full for a let-out home": "ਕਿਰਾਏ ਦੇ ਘਰ 'ਤੇ ਪੂਰਾ", "In full for a let-out home, your share": "ਕਿਰਾਏ ਦੇ ਘਰ 'ਤੇ ਪੂਰਾ, ਤੁਹਾਡਾ ਹਿੱਸਾ",
    "Less pre-construction interest": "ਘਟਾਓ: ਉਸਾਰੀ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਵਿਆਜ",
    "Set off against house property income only": "ਸਿਰਫ਼ ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਦੀ ਆਮਦਨ ਤੋਂ ਘਟਦਾ ਹੈ", "A minus sign is a loss": "ਮਾਈਨਸ ਦਾ ਮਤਲਬ ਘਾਟਾ",
    "Set off this year, old regime": "ਇਸ ਸਾਲ ਘਟਿਆ, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ", "Up to ₹2 lakh against other income (section 109)": "ਹੋਰ ਆਮਦਨ ਤੋਂ ₹2 ਲੱਖ ਤੱਕ (ਧਾਰਾ 109)",
    "Carried forward": "ਅੱਗੇ ਲਿਜਾਇਆ ਗਿਆ", "Up to 8 years, against house property income (section 110)": "8 ਸਾਲ ਤੱਕ, ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਦੀ ਆਮਦਨ ਤੋਂ (ਧਾਰਾ 110)",
    "Old regime tax without the house": "ਮਕਾਨ ਤੋਂ ਬਿਨਾਂ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ", "New regime tax without the house": "ਮਕਾਨ ਤੋਂ ਬਿਨਾਂ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ",
    "A loss can’t reduce other income": "ਘਾਟਾ ਹੋਰ ਆਮਦਨ ਨਹੀਂ ਘਟਾ ਸਕਦਾ",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "ਤੁਹਾਡੀ ਦੁਕਾਨ ਜਾਂ ਦਫ਼ਤਰ ਦਾ ਕਿਰਾਇਆ ਵੀ ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਦੀ ਆਮਦਨ ਹੈ, ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਉੱਥੇ ਖ਼ੁਦ ਕਾਰੋਬਾਰ ਨਾ ਚਲਾਓ।",
    "To use the old regime a salaried person must file by the due date.":
        "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਲੈਣ ਲਈ ਤਨਖਾਹਦਾਰ ਨੂੰ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੱਕ ਰਿਟਰਨ ਭਰਨੀ ਪਵੇਗੀ।",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "ਹਰ ਸਹਿ-ਮਾਲਕ ਆਪਣਾ ਹਿੱਸਾ ਵਿਖਾਉਂਦਾ ਹੈ, ਜੇ ਡੀਡ ਵਿੱਚ ਹਿੱਸੇ ਲਿਖੇ ਹੋਣ ਅਤੇ ਹਰ ਇੱਕ ਨੇ ਆਪਣੇ ਪੈਸੇ ਨਾਲ ਭਰਿਆ ਹੋਵੇ।",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS ਪਹਿਲਾਂ ਤੋਂ ਭਰਿਆ ਟੈਕਸ ਹੈ: ਇਹ ਤੁਹਾਡੇ ਟੈਕਸ ਵਿੱਚ ਕ੍ਰੈਡਿਟ ਹੁੰਦਾ ਹੈ ਅਤੇ Form 26AS ਅਤੇ ਤੁਹਾਡੇ AIS ਵਿੱਚ ਦਿਸਦਾ ਹੈ। ਇਹ ਪੂਰੇ ਕਿਰਾਏ 'ਤੇ ਕੱਟਿਆ ਜਾਂਦਾ ਹੈ, ਇਸ ਲਈ ਸਹਿ-ਮਾਲਕਾਂ ਵਿੱਚ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ।",
    "Old regime": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ", "New regime": "ਨਵੀਂ ਪ੍ਰਣਾਲੀ", "House saves": "ਮਕਾਨ ਨਾਲ ਬੱਚਤ", "House adds": "ਮਕਾਨ ਨਾਲ ਵਧਿਆ",
    "Loss set off": "ਘਟਾਇਆ ਗਿਆ ਘਾਟਾ", "Loss used": "ਕੰਮ ਆਇਆ ਘਾਟਾ",
    "Item": "ਮੱਦ", "Amount": "ਰਕਮ", "Property tax": "ਜਾਇਦਾਦ ਟੈਕਸ", "30% deduction": "30% ਕਟੌਤੀ", "Annual value (your share)": "ਸਾਲਾਨਾ ਮੁੱਲ (ਤੁਹਾਡਾ ਹਿੱਸਾ)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "ਇਸ ਮਕਾਨ ਤੋਂ ਤੁਹਾਡੀ ਆਮਦਨ: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "ਇਸ ਮਕਾਨ ਤੋਂ ਤੁਹਾਡਾ ਘਾਟਾ: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "ਇਸ ਮਕਾਨ 'ਤੇ ਕੁਝ ਟੈਕਸਯੋਗ ਨਹੀਂ: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "ਇਹ ਕਿੰਨਾ ਟੈਕਸ ਜੋੜਦਾ ਹੈ, ਇਹ ਵੇਖਣ ਲਈ ਆਪਣੀ ਤਨਖਾਹ ਜਾਂ ਹੋਰ ਆਮਦਨ ਭਰੋ। 30% ਦੀ ਕਟੌਤੀ ਅਤੇ ਵਿਆਜ ਤੋਂ ਬਾਅਦ ਮਕਾਨ ਤੋਂ $1 ਹੈ।"),
    (r"^a loss of " + A + r"$", "$1 ਦਾ ਘਾਟਾ"),
    (r"^income of " + A + r"$", "$1 ਦੀ ਆਮਦਨ"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਇਹ ਤੁਹਾਡਾ ਟੈਕਸ $1 ਘਟਾਉਂਦਾ ਹੈ, ਕਿਉਂਕਿ ਘਾਟੇ ਦਾ ₹2 ਲੱਖ ਤੱਕ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਤੋਂ ਘਟਦਾ ਹੈ।"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਇਹ ਤੁਹਾਡਾ ਟੈਕਸ ਨਹੀਂ ਘਟਾਉਂਦਾ, ਜੋ ਘਾਟੇ ਸਮੇਤ ਜਾਂ ਬਿਨਾਂ $1 ਹੈ।"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "ਇਹ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਤੁਹਾਡੇ ਟੈਕਸ ਵਿੱਚ $1 ਅਤੇ ਨਵੀਂ ਵਿੱਚ $2 ਜੋੜਦਾ ਹੈ।"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਤੁਸੀਂ ਕੁੱਲ $1 ਭਰਦੇ ਹੋ$3।"),
    (r"^, " + A + r" less than in the other$", ", ਦੂਜੀ ਨਾਲੋਂ $1 ਘੱਟ"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 ਦਾ ਘਾਟਾ।</b> ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ: ਇਸ ਸਾਲ $2 ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਤੋਂ ਘਟਦਾ ਹੈ$3। ਨਵੀਂ ਪ੍ਰਣਾਲੀ: ਇਸ ਦਾ ਕੁਝ ਵੀ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਨਹੀਂ ਘਟਾ ਸਕਦਾ, ਅਤੇ ਐਕਟ ਇਸ ਨੂੰ ਖ਼ਤਮ ਮੰਨਦਾ ਹੈ, "
     "ਇਸ ਲਈ ਕੁਝ ਵੀ ਅੱਗੇ ਨਾ ਮੰਨ ਕੇ ਚੱਲੋ।"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " ਅਤੇ $1 8 ਸਾਲ ਅੱਗੇ ਜਾਂਦਾ ਹੈ, ਸਿਰਫ਼ ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਦੀ ਆਮਦਨ ਤੋਂ ਘਟਣ ਲਈ"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " ਅਤੇ $1 8 ਸਾਲ ਅੱਗੇ ਜਾਂਦਾ ਹੈ, ਸਿਰਫ਼ ਮਕਾਨ ਦੀ ਜਾਇਦਾਦ ਦੀ ਆਮਦਨ ਤੋਂ ਘਟਣ ਲਈ"),
    (r"^A loss of " + A + r"\.$", "$1 ਦਾ ਘਾਟਾ।"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>ਖਾਲੀ ਰਹਿਣ ਦੀ ਰਾਹਤ।</b> ਘਰ $1 ਮਹੀਨੇ ਖਾਲੀ ਰਿਹਾ ਅਤੇ ਕਿਰਾਇਆ ਉਸ ਤੋਂ ਘੱਟ ਰਿਹਾ ਜਿੰਨਾ ਮਿਲ ਸਕਦਾ ਸੀ, ਇਸ ਲਈ ਸਾਲਾਨਾ ਮੁੱਲ ਤੁਹਾਨੂੰ ਮਿਲਿਆ $2 ਹੈ, ਨਾ ਕਿ $3 ਜੋ ਇਹ ਕਮਾ ਸਕਦਾ ਸੀ।"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>ਸਾਲਾਨਾ ਮੁੱਲ ਵੱਡਾ ਅੰਕੜਾ ਹੈ।</b> ਘਰ $1 ਲਿਆ ਸਕਦਾ ਸੀ, ਤੁਹਾਨੂੰ ਮਿਲੇ $2 ਤੋਂ ਵੱਧ, ਅਤੇ ਖਾਲੀ ਰਹਿਣ ਦੀ ਰਾਹਤ ਤਾਂ ਹੀ ਮਿਲਦੀ ਹੈ ਜਦੋਂ ਘਰ ਸਾਲ ਦੇ ਕੁਝ ਹਿੱਸੇ ਖਾਲੀ ਰਿਹਾ ਹੋਵੇ।"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>ਤੁਹਾਡੇ ਕਿਰਾਏਦਾਰ ਨੂੰ ਟੈਕਸ ਕੱਟਣਾ ਚਾਹੀਦਾ ਹੈ।</b> ਮਹੀਨੇ ਵਿੱਚ ₹50,000 ਤੋਂ ਵੱਧ ਕਿਰਾਇਆ: $2 'ਤੇ ਲਗਭਗ $1, ਜਿਸ ਦਾ ਕ੍ਰੈਡਿਟ ਤੁਸੀਂ ਆਪਣੀ ਰਿਟਰਨ ਵਿੱਚ ਲੈਂਦੇ ਹੋ।"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "ਮਹੀਨੇ ਵਿੱਚ ₹50,000 ਤੋਂ ਵੱਧ ਕਿਰਾਇਆ: $2 'ਤੇ ਲਗਭਗ $1, ਜਿਸ ਦਾ ਕ੍ਰੈਡਿਟ ਤੁਸੀਂ ਆਪਣੀ ਰਿਟਰਨ ਵਿੱਚ ਲੈਂਦੇ ਹੋ।"),
    (r"^Less pre-construction interest, part (\d) of 5$", "ਘਟਾਓ: ਉਸਾਰੀ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਵਿਆਜ, 5 ਵਿੱਚੋਂ ਹਿੱਸਾ $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 ਮਹੀਨੇ"),
    (r"^([\d.]+%) of the annual value$", "ਸਾਲਾਨਾ ਮੁੱਲ ਦਾ $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; ਕਿਰਾਇਆ ਮਹੀਨੇ ਵਿੱਚ ₹50,000 ਤੋਂ ਵੱਧ ਹੈ"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% ਦੀ ਕਟੌਤੀ ਅਤੇ ਵਿਆਜ ਤੋਂ ਬਾਅਦ ਇਸ ਸਾਲ ਕਿਰਾਏ ਦੇ ਮਕਾਨ ਤੋਂ ਮੇਰੀ ਆਮਦਨ $1 ਹੈ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "ਸਿਰਫ਼ ਦੇਰ ਨਾਲ ਰਿਟਰਨ ਭਰਨ ਨਾਲ ਮਕਾਨ ਦਾ ਘਾਟਾ ਰੱਦ ਨਹੀਂ ਹੁੰਦਾ (ਧਾਰਾ 121 ਵਿੱਚ ਇਸ ਦਾ ਜ਼ਿਕਰ ਨਹੀਂ)। ਪਰ ਦੇਰ ਨਾਲ ਭਰਨ ਵਾਲੇ ਤਨਖਾਹਦਾਰ 'ਤੇ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਟੈਕਸ ਲੱਗਦਾ ਹੈ, ਜਿੱਥੇ ਇਹ ਪੰਨਾ ਘਾਟੇ ਨੂੰ ਅੱਗੇ ਜਾਂਦਾ ਨਹੀਂ ਮੰਨਦਾ।",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>ਦੇਖੋ ਕਿ ਪਹਿਲਾਂ ਦਾ ਘਾਟਾ ਕਿੱਥੋਂ ਆਇਆ।</b> ਜਿਸ ਘਰ ਵਿੱਚ ਤੁਸੀਂ ਆਪ ਰਹਿੰਦੇ ਹੋ, ਉਸ ਦੇ ਕਰਜ਼ੇ ਦੇ ਵਿਆਜ ਤੋਂ ਹੋਇਆ ਘਾਟਾ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਨਹੀਂ ਘਟਦਾ (ਧਾਰਾ 202(2)(b))। ਤੁਹਾਡਾ ਘਾਟਾ ਅਜਿਹਾ ਹੋਵੇ, ਤਾਂ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ ਇੱਥੇ ਦਿਖਾਏ ਤੋਂ ਵੱਧ ਹੋਵੇਗਾ।",
    "Empty months, co-owners or unpaid rent":
        "ਖਾਲੀ ਮਹੀਨੇ, ਸਹਿ-ਮਾਲਕ ਜਾਂ ਨਾ ਮਿਲਿਆ ਕਿਰਾਇਆ",
    "Also a rent below the market":
        "ਬਾਜ਼ਾਰ ਤੋਂ ਘੱਟ ਕਿਰਾਇਆ ਵੀ",
    "Earlier interest or loss":
        "ਪਹਿਲਾਂ ਦਾ ਵਿਆਜ ਜਾਂ ਘਾਟਾ",
    "Before it was finished":
        "ਘਰ ਪੂਰਾ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਦਾ",
    "Matters above ₹50,000 a month":
        "ਮਹੀਨੇ ਦੇ ₹50,000 ਤੋਂ ਵੱਧ ਹੋਵੇ ਤਾਂ ਅਹਿਮ",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "ਦੇਖੋ ਕਿ ਪਹਿਲਾਂ ਦਾ ਘਾਟਾ ਕਿੱਥੋਂ ਆਇਆ। ਜਿਸ ਘਰ ਵਿੱਚ ਤੁਸੀਂ ਆਪ ਰਹਿੰਦੇ ਹੋ, ਉਸ ਦੇ ਕਰਜ਼ੇ ਦੇ ਵਿਆਜ ਤੋਂ ਹੋਇਆ ਘਾਟਾ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਨਹੀਂ ਘਟਦਾ (ਧਾਰਾ 202(2)(b))। ਤੁਹਾਡਾ ਘਾਟਾ ਅਜਿਹਾ ਹੋਵੇ, ਤਾਂ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਦਾ ਟੈਕਸ ਇੱਥੇ ਦਿਖਾਏ ਤੋਂ ਵੱਧ ਹੋਵੇਗਾ।",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>ਇੱਕ ਹੋਰ ਵਿਆਖਿਆ।</b> ਧਾਰਾ 21(2) ਇਹ ਰਾਹਤ ਉਦੋਂ ਦਿੰਦੀ ਹੈ ਜਦੋਂ ਕਿਰਾਇਆ “ਇਸ ਤਰ੍ਹਾਂ ਖਾਲੀ ਰਹਿਣ ਕਰਕੇ” ਘੱਟ ਹੋਵੇ। ਖਾਲੀ ਮਹੀਨਿਆਂ ਤੋਂ ਬਿਨਾਂ ਵੀ ਤੁਹਾਡਾ ਕਿਰਾਇਆ $1 ਤੋਂ ਘੱਟ ਹੁੰਦਾ, ਇਸ ਲਈ ਅਧਿਕਾਰੀ ਕਹਿ ਸਕਦਾ ਹੈ ਕਿ ਖਾਲੀ ਰਹਿਣਾ ਕਾਰਨ ਨਹੀਂ, ਅਤੇ $2 ਨੂੰ ਸਾਲਾਨਾ ਮੁੱਲ ਮੰਨ ਸਕਦਾ ਹੈ। ਇਹ ਪੰਨਾ ਤੁਹਾਨੂੰ ਮਿਲਿਆ ਕਿਰਾਇਆ ਲੈਂਦਾ ਹੈ; $3ਖਾਲੀ ਘਰ ਅਤੇ ਨਾ ਮਿਲੇ ਕਿਰਾਏ ਦੀ ਜਾਂਚ</a> ਦੋਵੇਂ ਦਿਖਾਉਂਦੀ ਹੈ।"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "ਇੱਕ ਹੋਰ ਵਿਆਖਿਆ। ਧਾਰਾ 21(2) ਇਹ ਰਾਹਤ ਉਦੋਂ ਦਿੰਦੀ ਹੈ ਜਦੋਂ ਕਿਰਾਇਆ “ਇਸ ਤਰ੍ਹਾਂ ਖਾਲੀ ਰਹਿਣ ਕਰਕੇ” ਘੱਟ ਹੋਵੇ। ਖਾਲੀ ਮਹੀਨਿਆਂ ਤੋਂ ਬਿਨਾਂ ਵੀ ਤੁਹਾਡਾ ਕਿਰਾਇਆ $1 ਤੋਂ ਘੱਟ ਹੁੰਦਾ, ਇਸ ਲਈ ਅਧਿਕਾਰੀ ਕਹਿ ਸਕਦਾ ਹੈ ਕਿ ਖਾਲੀ ਰਹਿਣਾ ਕਾਰਨ ਨਹੀਂ, ਅਤੇ $2 ਨੂੰ ਸਾਲਾਨਾ ਮੁੱਲ ਮੰਨ ਸਕਦਾ ਹੈ। ਇਹ ਪੰਨਾ ਤੁਹਾਨੂੰ ਮਿਲਿਆ ਕਿਰਾਇਆ ਲੈਂਦਾ ਹੈ; ਖਾਲੀ ਘਰ ਅਤੇ ਨਾ ਮਿਲੇ ਕਿਰਾਏ ਦੀ ਜਾਂਚ ਦੋਵੇਂ ਦਿਖਾਉਂਦੀ ਹੈ।"),
]
