"""Punjabi page pa/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ਕ੍ਰਿਪਟੋ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    title=f"ਕ੍ਰਿਪਟੋ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ: 30% ਟੈਕਸ, 1% TDS, ਪੰਜਾਬੀ ਵਿੱਚ, {Y} | {C.SITE_NAME}",
    desc="ਕ੍ਰਿਪਟੋ ਦੀ ਵਿਕਰੀ ਭਰੋ: ਹਰ ਲਾਭ 'ਤੇ 30% ਟੈਕਸ, ਸਿਰਫ਼ ਲਾਗਤ ਘਟਦੀ ਹੈ, ਘਾਟੇ ਦਾ ਕੋਈ ਸਮਾਯੋਜਨ ਨਹੀਂ, 1% TDS ਦਾ ਕ੍ਰੈਡਿਟ, ਅਤੇ ਸਟੇਕਿੰਗ, ਮਾਈਨਿੰਗ, ਏਅਰਡ੍ਰੌਪ ਅਤੇ ਤੋਹਫ਼ੇ।",
    blurb="ਹਰ ਕ੍ਰਿਪਟੋ ਲਾਭ 'ਤੇ 30%, ਘਾਟੇ ਦਾ ਕੋਈ ਸਮਾਯੋਜਨ ਨਹੀਂ, 1% TDS ਦਾ ਕ੍ਰੈਡਿਟ, ਸਟੇਕਿੰਗ ਅਤੇ ਤੋਹਫ਼ੇ।",
    h1="ਕ੍ਰਿਪਟੋ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    lede="ਕ੍ਰਿਪਟੋ ਅਤੇ ਹੋਰ ਵਰਚੁਅਲ ਡਿਜੀਟਲ ਐਸੇਟ (VDA) ਦੇ ਲਾਭ 'ਤੇ ਸਿੱਧਾ 30% ਟੈਕਸ ਲੱਗਦਾ ਹੈ, ਅਤੇ ਸਿਰਫ਼ ਖ਼ਰੀਦਣ ਦੀ ਲਾਗਤ ਘਟਦੀ ਹੈ। ਇੱਕ ਕੌਇਨ ਦਾ ਘਾਟਾ "
         "ਦੂਜੇ ਕੌਇਨ ਦੇ ਲਾਭ ਤੋਂ, ਜਾਂ ਕਿਸੇ ਹੋਰ ਆਮਦਨ ਤੋਂ ਨਹੀਂ ਘਟਦਾ। ਆਪਣੀ ਵਿਕਰੀ ਭਰੋ ਅਤੇ ਵੇਖੋ ਕਿੰਨਾ ਟੈਕਸ ਲੱਗਦਾ ਹੈ, ਕਿਹੜਾ ਘਾਟਾ ਬੇਕਾਰ ਜਾਂਦਾ ਹੈ ਅਤੇ ਕਿੰਨੇ TDS ਦਾ ਕ੍ਰੈਡਿਟ ਮਿਲਦਾ ਹੈ।",
    small="ਇੱਕ ਨਿਵਾਸੀ ਵਿਅਕਤੀ ਲਈ ਜੋ ਕ੍ਰਿਪਟੋ ਨੂੰ ਨਿਵੇਸ਼ ਮੰਨਦਾ ਹੈ (ਲਾਭ 'ਤੇ 30%)। ਸਟੇਕਿੰਗ, ਮਾਈਨਿੰਗ ਅਤੇ ਏਅਰਡ੍ਰੌਪ ਨੂੰ ਮਿਲਣ ਵਾਲੇ ਦਿਨ ਦੀ ਕੀਮਤ 'ਤੇ "
          "ਸਲੈਬ ਦਰ ਵਾਲੀ ਆਮਦਨ ਮੰਨਿਆ ਗਿਆ ਹੈ; ਕਾਨੂੰਨ ਵਿੱਚ ਇਸ ਦਾ ਵੱਖਰਾ ਨਿਯਮ ਨਹੀਂ ਹੈ ਅਤੇ ਕੋਈ CA ਮਾਈਨਿੰਗ ਨੂੰ ਕਾਰੋਬਾਰ ਦੀ ਆਮਦਨ ਮੰਨ ਸਕਦਾ ਹੈ। 1% TDS ਕੁੱਲ ਵਿਕਰੀ 'ਤੇ "
          "ਅਨੁਮਾਨਿਤ ਹੈ; ਐਕਸਚੇਂਜ ਹਰ ਸੌਦੇ 'ਤੇ ਵੱਖਰਾ ਕੱਟਦੇ ਹਨ। " + SHORT,
    secs=[("ਕ੍ਰਿਪਟੋ 'ਤੇ ਟੈਕਸ ਕਿਵੇਂ ਲੱਗਦਾ ਹੈ", [
        "ਲਾਭ 'ਤੇ 30%: ਵਰਚੁਅਲ ਡਿਜੀਟਲ ਐਸੇਟ ਵੇਚਣ ਦੀ ਆਮਦਨ 'ਤੇ 30% ਟੈਕਸ (ਧਾਰਾ 115BBH, ਨਵੇਂ ਐਕਟ ਵਿੱਚ ਵੀ), ਨਾਲ ਹੀ 4% ਸੈੱਸ (cess) ਅਤੇ ਸਰਚਾਰਜ (surcharge) ਜੇ ਲੱਗੇ। "
        "ਇਹ ਸਲੈਬ ਵਿੱਚ ਨਹੀਂ ਜੁੜਦਾ, ਇਸ ਲਈ ₹12 ਲੱਖ ਤੱਕ ਦੀ ਛੋਟ (rebate) ਇਸ ਨੂੰ ਨਹੀਂ ਢੱਕਦੀ।",
        "ਸਿਰਫ਼ ਲਾਗਤ ਘਟਦੀ ਹੈ: ਲਾਭ = ਜੋ ਮਿਲਿਆ ਘਟਾਓ ਜੋ ਦਿੱਤਾ, ਖ਼ਰੀਦਣ ਦੀ ਫ਼ੀਸ ਲਾਗਤ ਵਿੱਚ ਸ਼ਾਮਲ। ਵੇਚਣ ਦੀ ਐਕਸਚੇਂਜ ਫ਼ੀਸ, ਗੈਸ ਫ਼ੀਸ, ਇੰਟਰਨੈੱਟ ਅਤੇ ਬਿਜਲੀ ਨਹੀਂ ਘਟਦੇ।",
        "ਘਾਟਾ ਬੇਕਾਰ ਜਾਂਦਾ ਹੈ: ਕਿਸੇ ਸੌਦੇ ਦਾ ਘਾਟਾ ਕਿਸੇ ਹੋਰ ਆਮਦਨ ਤੋਂ, ਇੱਥੋਂ ਤੱਕ ਕਿ ਦੂਜੇ ਕ੍ਰਿਪਟੋ ਦੇ ਲਾਭ ਤੋਂ ਵੀ ਨਹੀਂ ਘਟਦਾ, ਅਤੇ ਅੱਗੇ ਵੀ ਨਹੀਂ ਜਾਂਦਾ। ਹਰ ਵਿਕਰੀ ਵੱਖਰੀ ਹੈ।",
        "ਵਿਕਰੀ 'ਤੇ 1% TDS: ਐਕਸਚੇਂਜ, ਜਾਂ ਸਿੱਧੇ ਸੌਦੇ ਵਿੱਚ ਖ਼ਰੀਦਦਾਰ, ਵਿਕਰੀ ਦੀ ਰਕਮ ਦਾ 1% ਕੱਟਦਾ ਹੈ (ਧਾਰਾ 194S, ਹੁਣ 393(1))। ਇਹ ਕ੍ਰੈਡਿਟ ਹੈ, ਵੱਖਰਾ ਟੈਕਸ ਨਹੀਂ: "
        "ਇਹ ਤੁਹਾਡੇ ਟੈਕਸ ਵਿੱਚੋਂ ਘਟਦਾ ਹੈ ਜਾਂ ਰਿਫੰਡ ਹੁੰਦਾ ਹੈ।",
        "Schedule VDA ਵਿੱਚ ਵਿਖਾਓ: ITR-2 ਜਾਂ ITR-3 ਭਰੋ। ਹਰ ਵਿਕਰੀ ਦੀਆਂ ਤਾਰੀਖ਼ਾਂ, ਲਾਗਤ, ਵਿਕਰੀ ਦੀ ਰਕਮ ਅਤੇ ਆਮਦਨ ਦੱਸਣੀ ਪੈਂਦੀ ਹੈ। ITR-1 ਅਤੇ ITR-4 ਨਹੀਂ ਚੱਲਦੇ।"]),
          ("ਸਟੇਕਿੰਗ, ਮਾਈਨਿੰਗ, ਏਅਰਡ੍ਰੌਪ ਅਤੇ ਤੋਹਫ਼ੇ", [
        "ਸਟੇਕਿੰਗ, ਮਾਈਨਿੰਗ ਅਤੇ ਏਅਰਡ੍ਰੌਪ: ਇਨ੍ਹਾਂ ਦਾ ਵੱਖਰਾ ਨਿਯਮ ਨਹੀਂ ਹੈ। ਆਮ ਰਾਏ ਹੈ ਕਿ ਮਿਲਣ ਵਾਲੇ ਦਿਨ ਦੀ ਕੀਮਤ ਸਲੈਬ ਦਰ 'ਤੇ ਆਮਦਨ ਹੈ, ਅਤੇ ਉਹੀ ਬਾਅਦ ਵਿੱਚ ਵੇਚਣ 'ਤੇ ਤੁਹਾਡੀ ਲਾਗਤ ਬਣਦੀ ਹੈ। "
        "ਰਕਮ ਵੱਡੀ ਹੋਵੇ ਤਾਂ CA ਨੂੰ ਪੁੱਛੋ।",
        "ਕ੍ਰਿਪਟੋ ਦੇ ਤੋਹਫ਼ੇ: ਰਿਸ਼ਤੇਦਾਰਾਂ ਤੋਂ ਮਿਲੇ ਤੋਹਫ਼ਿਆਂ 'ਤੇ ਟੈਕਸ ਨਹੀਂ। ਕਿਸੇ ਹੋਰ ਤੋਂ ਮਿਲਿਆ ਕ੍ਰਿਪਟੋ ਹੋਰ ਜਾਇਦਾਦ (ਜਿਵੇਂ ਗਹਿਣੇ ਜਾਂ ਸ਼ੇਅਰ) ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ: ਸਾਲ ਵਿੱਚ "
        "ਇਨ੍ਹਾਂ ਦਾ ਕੁੱਲ ₹50,000 ਤੋਂ ਉੱਪਰ ਜਾਵੇ ਤਾਂ ਪੂਰਾ ਸਲੈਬ ਦਰ 'ਤੇ ਟੈਕਸਯੋਗ ਹੈ। ਪੈਸੇ ਦੇ ਤੋਹਫ਼ਿਆਂ ਦੀ ਆਪਣੀ ₹50,000 ਦੀ ਹੱਦ ਹੈ।",
        "ਇੱਕ ਕੌਇਨ ਨੂੰ ਦੂਜੇ ਨਾਲ ਬਦਲਣਾ ਉਸ ਦਿਨ ਦੀ ਕੀਮਤ 'ਤੇ ਪਹਿਲੇ ਕੌਇਨ ਦੀ ਵਿਕਰੀ ਹੈ।",
        "₹50,000 ਦੀ TDS ਹੱਦ ਛੋਟ ਨਹੀਂ ਹੈ: ਇਸ ਤੋਂ ਉੱਪਰ ਹੀ ਐਕਸਚੇਂਜ 1% ਕੱਟਣਾ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ। 30% ਟੈਕਸ ਲਾਭ ਦੇ ਪਹਿਲੇ ਰੁਪਏ ਤੋਂ ਲੱਗਦਾ ਹੈ, ਭਾਵੇਂ ਤੁਸੀਂ ਇੱਕ ਦਿਨ ਰੱਖਿਆ ਹੋਵੇ ਜਾਂ ਦਸ ਸਾਲ।"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "ਵੇਚੀ ਗਈ, ਜਾਂ ਦੂਜੇ ਕੌਇਨ ਨਾਲ ਬਦਲੀ ਗਈ, ਹਰ ਐਸੇਟ ਦੀ ਇੱਕ ਕਤਾਰ।",
    "Add a sale": "ਵਿਕਰੀ ਜੋੜੋ", "Asset": "ਐਸੇਟ", "Bitcoin, an NFT or a token. Only for your own reference": "ਬਿਟਕੌਇਨ, ਕੋਈ NFT ਜਾਂ ਟੋਕਨ। ਸਿਰਫ਼ ਤੁਹਾਡੀ ਪਛਾਣ ਲਈ",
    "Bought for": "ਖ਼ਰੀਦ ਦੀ ਰਕਮ", "What you paid for what you sold": "ਜੋ ਵੇਚਿਆ ਉਸ ਲਈ ਤੁਸੀਂ ਕਿੰਨਾ ਦਿੱਤਾ",
    "Sold for": "ਵਿਕਰੀ ਦੀ ਰਕਮ", "What you got, before the fee": "ਤੁਹਾਨੂੰ ਕਿੰਨਾ ਮਿਲਿਆ, ਫ਼ੀਸ ਤੋਂ ਪਹਿਲਾਂ",
    "Fee when buying": "ਖ਼ਰੀਦਣ ਵੇਲੇ ਦੀ ਫ਼ੀਸ", "Counts as part of the cost": "ਲਾਗਤ ਦਾ ਹਿੱਸਾ ਗਿਣੀ ਜਾਂਦੀ ਹੈ",
    "Fee when selling": "ਵੇਚਣ ਵੇਲੇ ਦੀ ਫ਼ੀਸ", "Not deductible: shown so you can see it is left out": "ਘਟਦੀ ਨਹੀਂ: ਸਿਰਫ਼ ਇਹ ਵਿਖਾਉਣ ਲਈ ਕਿ ਇਹ ਛੱਡੀ ਗਈ ਹੈ",
    "Staking, mining, airdrops and gifts": "ਸਟੇਕਿੰਗ, ਮਾਈਨਿੰਗ, ਏਅਰਡ੍ਰੌਪ ਅਤੇ ਤੋਹਫ਼ੇ",
    "Staking, mining and airdrop income": "ਸਟੇਕਿੰਗ, ਮਾਈਨਿੰਗ ਅਤੇ ਏਅਰਡ੍ਰੌਪ ਦੀ ਆਮਦਨ",
    "The value in rupees on the day you got each reward, added up": "ਹਰ ਇਨਾਮ ਮਿਲਣ ਵਾਲੇ ਦਿਨ ਦੀ ਰੁਪਏ ਵਿੱਚ ਕੀਮਤ, ਜੋੜ ਕੇ",
    "Gifts of crypto from people who are not relatives": "ਗ਼ੈਰ-ਰਿਸ਼ਤੇਦਾਰਾਂ ਤੋਂ ਮਿਲੇ ਕ੍ਰਿਪਟੋ ਦੇ ਤੋਹਫ਼ੇ",
    "The value on the day, added up. Gifts from relatives are not taxed": "ਉਸ ਦਿਨ ਦੀ ਕੀਮਤ, ਜੋੜ ਕੇ। ਰਿਸ਼ਤੇਦਾਰਾਂ ਦੇ ਤੋਹਫ਼ਿਆਂ 'ਤੇ ਟੈਕਸ ਨਹੀਂ",
    "Only if you have them": "ਸਿਰਫ਼ ਜੇ ਹੋਣ", "TDS already deducted": "ਪਹਿਲਾਂ ਹੀ ਕੱਟਿਆ TDS",
    "TDS limit that applies to you": "ਤੁਹਾਡੇ 'ਤੇ ਲਾਗੂ TDS ਹੱਦ", "₹50,000 a year (most people)": "ਸਾਲ ਵਿੱਚ ₹50,000 (ਬਹੁਤੇ ਲੋਕ)", "₹10,000 a year": "ਸਾਲ ਵਿੱਚ ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "ਬਿਨਾਂ ਕਾਰੋਬਾਰੀ ਆਮਦਨ ਵਾਲੇ ਵਿਅਕਤੀ ਅਤੇ HUF, ਜਾਂ ₹1 ਕਰੋੜ ਤੱਕ ਟਰਨਓਵਰ (ਪੇਸ਼ੇ ਵਿੱਚ ₹50 ਲੱਖ) ਵਾਲਿਆਂ ਲਈ ₹50,000; ਬਾਕੀ ਸਾਰਿਆਂ ਲਈ ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS ਜਾਂ ਤੁਹਾਡੇ AIS ਵਿੱਚ ਦਿਸਦਾ TDS", "Blank: 1% of your sales is estimated": "ਖਾਲੀ: ਤੁਹਾਡੀ ਵਿਕਰੀ ਦਾ 1% ਅੰਦਾਜ਼ਾ ਲਾਇਆ ਜਾਂਦਾ ਹੈ",
    "Your other income": "ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ", "For the year, before the standard deduction. Blank if none": "ਸਾਲ ਦੀ, ਮਿਆਰੀ ਕਟੌਤੀ ਤੋਂ ਪਹਿਲਾਂ। ਨਾ ਹੋਵੇ ਤਾਂ ਖਾਲੀ",
    "Interest, rent after its 30% deduction, business profit": "ਵਿਆਜ, 30% ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ ਕਿਰਾਇਆ, ਕਾਰੋਬਾਰ ਦਾ ਮੁਨਾਫ਼ਾ",
    "Your regime": "ਤੁਹਾਡੀ ਪ੍ਰਣਾਲੀ", "60 and 80 change the old regime only": "60 ਅਤੇ 80 ਦੀ ਉਮਰ ਸਿਰਫ਼ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਨੂੰ ਬਦਲਦੀ ਹੈ",
    "Deductions in the old regime": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਕਟੌਤੀਆਂ", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D ਅਤੇ ਬਾਕੀ। ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਨਹੀਂ ਗਿਣੀਆਂ ਜਾਂਦੀਆਂ", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D ਅਤੇ ਬਾਕੀ (ਹੁਣ ਧਾਰਾ 123 ਤੋਂ 154)। ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਨਹੀਂ ਗਿਣੀਆਂ ਜਾਂਦੀਆਂ",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "ਇਹ ਪਤਾ ਕਰਨ ਲਈ ਕਿ ਤੁਹਾਡੇ ਲਾਭ ਕਿਸ ਟੈਕਸ ਦਰ 'ਤੇ ਆਉਂਦੇ ਹਨ। ਤੁਹਾਨੂੰ ਭਾਰਤ ਦਾ ਨਿਵਾਸੀ ਮੰਨਿਆ ਗਿਆ ਹੈ।",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "ਟੈਕਸ ਵੇਖਣ ਲਈ ਆਪਣੀ ਕ੍ਰਿਪਟੋ ਵਿਕਰੀ ਜੋੜੋ।",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "ਤੋਹਫ਼ੇ ਵਿੱਚ ਮਿਲਿਆ ਕ੍ਰਿਪਟੋ ਹੋਰ ਜਾਇਦਾਦ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ, ਜਿਵੇਂ ਗਹਿਣੇ ਜਾਂ ਸ਼ੇਅਰ: ਗ਼ੈਰ-ਰਿਸ਼ਤੇਦਾਰਾਂ ਤੋਂ ਸਾਲ ਵਿੱਚ ₹50,000 ਜਾਂ ਘੱਟ 'ਤੇ ਟੈਕਸ ਨਹੀਂ। ਪੈਸੇ ਦੇ ਤੋਹਫ਼ਿਆਂ ਦੀ ਆਪਣੀ "
        "₹50,000 ਦੀ ਹੱਦ ਹੈ। ਟੈਕਸ ਵੇਖਣ ਲਈ ਆਪਣੇ ਸੌਦੇ, ਜਾਂ ਸਟੇਕਿੰਗ, ਮਾਈਨਿੰਗ ਜਾਂ ਏਅਰਡ੍ਰੌਪ ਦੀ ਆਮਦਨ ਭਰੋ।",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "ਹਰ ਵਿਕਰੀ ਜੋੜੋ: ਤੁਸੀਂ ਕਿੰਨਾ ਦਿੱਤਾ ਅਤੇ ਕਿੰਨਾ ਮਿਲਿਆ। ਜਿਸ ਸੌਦੇ ਵਿੱਚ ਦੋਵੇਂ ਨਾ ਹੋਣ, ਉਹ ਕੁਝ ਨਹੀਂ ਜੋੜਦਾ। ਤੁਸੀਂ ਸਟੇਕਿੰਗ, ਮਾਈਨਿੰਗ ਜਾਂ ਏਅਰਡ੍ਰੌਪ ਦੀ ਆਮਦਨ ਵੀ ਭਰ ਸਕਦੇ ਹੋ।",
    "Cost is what you paid. Nothing else is deducted": "ਲਾਗਤ ਉਹੀ ਹੈ ਜੋ ਤੁਸੀਂ ਦਿੱਤਾ। ਹੋਰ ਕੁਝ ਨਹੀਂ ਘਟਦਾ",
    "Gains that are taxed": "ਟੈਕਸਯੋਗ ਲਾਭ", "Every trade that made money, added up. A trade that lost counts as nil": "ਮੁਨਾਫ਼ੇ ਵਾਲਾ ਹਰ ਸੌਦਾ, ਜੋੜ ਕੇ। ਘਾਟੇ ਵਾਲਾ ਸੌਦਾ ਸਿਫ਼ਰ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ",
    "Losses ignored": "ਛੱਡੇ ਗਏ ਘਾਟੇ", "They can’t be set off against any gain or carried forward": "ਇਹ ਕਿਸੇ ਲਾਭ ਤੋਂ ਨਹੀਂ ਘਟਦੇ ਅਤੇ ਅੱਗੇ ਵੀ ਨਹੀਂ ਜਾਂਦੇ",
    "Tax on the gains at 30%": "ਲਾਭ 'ਤੇ 30% ਟੈਕਸ", "Flat rate, no slab, no exemption, no rebate": "ਸਿੱਧੀ ਦਰ, ਕੋਈ ਸਲੈਬ ਨਹੀਂ, ਕੋਈ ਛੋਟ ਜਾਂ rebate ਨਹੀਂ",
    "Tax on staking, mining, airdrops and gifts": "ਸਟੇਕਿੰਗ, ਮਾਈਨਿੰਗ, ਏਅਰਡ੍ਰੌਪ ਅਤੇ ਤੋਹਫ਼ਿਆਂ 'ਤੇ ਟੈਕਸ",
    "Added to your other income and taxed at your slab rate": "ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਵਿੱਚ ਜੁੜ ਕੇ ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ 'ਤੇ ਟੈਕਸ",
    "Total extra tax": "ਕੁੱਲ ਵਾਧੂ ਟੈਕਸ",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "ਕ੍ਰਿਪਟੋ ਸਮੇਤ ਟੈਕਸ, ਘਟਾਓ ਉਸ ਤੋਂ ਬਿਨਾਂ ਟੈਕਸ (ਸਰਚਾਰਜ ਅਤੇ 4% ਸੈੱਸ ਸਮੇਤ)",
    "Less TDS deducted (from your statement)": "ਘਟਾਓ: ਕੱਟਿਆ TDS (ਤੁਹਾਡੀ ਸਟੇਟਮੈਂਟ ਤੋਂ)", "Less 1% TDS (estimated)": "ਘਟਾਓ: 1% TDS (ਅਨੁਮਾਨਿਤ)",
    "As shown in Form 26AS or your AIS": "ਜਿਵੇਂ Form 26AS ਜਾਂ ਤੁਹਾਡੇ AIS ਵਿੱਚ ਦਿਸਦਾ ਹੈ", "Refund due": "ਮਿਲਣ ਵਾਲਾ ਰਿਫੰਡ",
    "Losses don’t offset gains.": "ਘਾਟੇ ਲਾਭ ਤੋਂ ਨਹੀਂ ਘਟਦੇ।", "No tax, and no relief.": "ਨਾ ਟੈਕਸ, ਨਾ ਰਾਹਤ।",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>ਨਾ ਟੈਕਸ, ਨਾ ਰਾਹਤ।</b> ਕ੍ਰਿਪਟੋ ਦਾ ਘਾਟਾ ਤਨਖਾਹ, ਸ਼ੇਅਰ ਜਾਂ ਦੂਜੇ ਕ੍ਰਿਪਟੋ ਤੋਂ ਨਹੀਂ ਘਟਦਾ, ਅਤੇ ਅੱਗੇ ਵੀ ਨਹੀਂ ਜਾਂਦਾ।",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "ਕ੍ਰਿਪਟੋ ਦਾ ਘਾਟਾ ਤਨਖਾਹ, ਸ਼ੇਅਰ ਜਾਂ ਦੂਜੇ ਕ੍ਰਿਪਟੋ ਤੋਂ ਨਹੀਂ ਘਟਦਾ, ਅਤੇ ਅੱਗੇ ਵੀ ਨਹੀਂ ਜਾਂਦਾ।",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "ਵੇਚਣ ਵੇਲੇ ਦਿੱਤੀ ਫ਼ੀਸ ਨਹੀਂ ਘਟਦੀ: ਸਿਰਫ਼ ਖ਼ਰੀਦ ਦੀ ਲਾਗਤ ਗਿਣੀ ਜਾਂਦੀ ਹੈ। TDS ਵਿਕਰੀ ਦੀ ਰਕਮ 'ਤੇ ਅਤੇ 30% ਲਾਭ 'ਤੇ ਹੈ।",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "ਸੌਦਾ ਕਰਾਉਣ ਵਾਲਾ ਐਕਸਚੇਂਜ 1% TDS ਕੱਟਦਾ ਹੈ ਅਤੇ ਉਹ Form 26AS ਅਤੇ ਤੁਹਾਡੇ AIS ਵਿੱਚ ਦਿਸਦਾ ਹੈ। ਉੱਥੋਂ ਦਾ ਅੰਕੜਾ ਲਓ; ਹਰ ਸੌਦੇ 'ਤੇ ਵੱਖਰਾ ਕੱਟਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਉੱਪਰ ਦਾ ਅੰਦਾਜ਼ਾ ਮੋਟਾ ਹੈ।",
    "No tax on your crypto this year": "ਇਸ ਸਾਲ ਤੁਹਾਡੇ ਕ੍ਰਿਪਟੋ 'ਤੇ ਕੋਈ ਟੈਕਸ ਨਹੀਂ", "Taxed at your slab rate, not 30%.": "30% 'ਤੇ ਨਹੀਂ, ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ 'ਤੇ ਟੈਕਸ।",
    "Advance tax on the gain": "ਲਾਭ 'ਤੇ ਅਗਾਊਂ ਟੈਕਸ", "Which ITR form to file": "ਕਿਹੜਾ ITR ਫ਼ਾਰਮ ਭਰੀਏ",
    "Tax on more than one house": "ਇੱਕ ਤੋਂ ਵੱਧ ਮਕਾਨਾਂ 'ਤੇ ਟੈਕਸ", "Home loan tax benefit": "ਹੋਮ ਲੋਨ ਤੋਂ ਟੈਕਸ ਲਾਭ",
    "A rate above 100% is not allowed here, so we used 100%.": "ਇੱਥੇ 100% ਤੋਂ ਵੱਧ ਦੀ ਦਰ ਨਹੀਂ ਚੱਲਦੀ, ਇਸ ਲਈ ਅਸੀਂ 100% ਲਿਆ।",
    "Trade": "ਸੌਦਾ", "Tax at 30%": "30% 'ਤੇ ਟੈਕਸ", "Taxed gains": "ਟੈਕਸਯੋਗ ਲਾਭ",
    "Tax on gains": "ਲਾਭ 'ਤੇ ਟੈਕਸ", "Tax on staking, mining, airdrops, gifts": "ਸਟੇਕਿੰਗ, ਮਾਈਨਿੰਗ, ਏਅਰਡ੍ਰੌਪ, ਤੋਹਫ਼ਿਆਂ 'ਤੇ ਟੈਕਸ", "TDS credit": "TDS ਕ੍ਰੈਡਿਟ",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 ਵਿੱਚ ਵੇਚਿਆ, ਘਟਾਓ ਲਾਗਤ $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "ਲਾਗਤ: ਤੁਹਾਡਾ ਦਿੱਤਾ $1 ਅਤੇ ਖ਼ਰੀਦ ਦੀ ਫ਼ੀਸ $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "ਵਿਕਰੀ ਦੀ ਰਕਮ ਦਾ 1%, ਜਦੋਂ ਸਾਲ ਵਿੱਚ ਵਿਕਰੀ $1 ਤੋਂ ਉੱਪਰ ਜਾਵੇ"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>ਘਾਟੇ ਲਾਭ ਤੋਂ ਨਹੀਂ ਘਟਦੇ।</b> ਦੂਜੇ ਸੌਦਿਆਂ ਵਿੱਚ $2 ਗੁਆਉਣ ਦੇ ਬਾਵਜੂਦ ਤੁਸੀਂ $1 ਦੇ ਲਾਭ 'ਤੇ 30% ਭਰਦੇ ਹੋ। ਘਾਟਾ ਘਟ ਸਕਦਾ ਤਾਂ ਤੁਸੀਂ $3 ਭਰਦੇ; ਇਹ ਨਿਯਮ ਤੁਹਾਨੂੰ $4 ਦਾ ਪੈਂਦਾ ਹੈ।"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "ਦੂਜੇ ਸੌਦਿਆਂ ਵਿੱਚ $2 ਗੁਆਉਣ ਦੇ ਬਾਵਜੂਦ ਤੁਸੀਂ $1 ਦੇ ਲਾਭ 'ਤੇ 30% ਭਰਦੇ ਹੋ। ਘਾਟਾ ਘਟ ਸਕਦਾ ਤਾਂ ਤੁਸੀਂ $3 ਭਰਦੇ; ਇਹ ਨਿਯਮ ਤੁਹਾਨੂੰ $4 ਦਾ ਪੈਂਦਾ ਹੈ।"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "ਵੇਚਣ ਵੇਲੇ ਦਿੱਤੀ ਫ਼ੀਸ, ਇੱਥੇ $1, ਨਹੀਂ ਘਟਦੀ: ਸਿਰਫ਼ ਖ਼ਰੀਦ ਦੀ ਲਾਗਤ ਗਿਣੀ ਜਾਂਦੀ ਹੈ। TDS ਵਿਕਰੀ ਦੀ ਰਕਮ 'ਤੇ ਅਤੇ 30% ਲਾਭ 'ਤੇ ਹੈ।"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "ਗ਼ੈਰ-ਰਿਸ਼ਤੇਦਾਰਾਂ ਤੋਂ ਕ੍ਰਿਪਟੋ ਵਿੱਚ ਮਿਲੇ $1 ਦੇ ਤੋਹਫ਼ੇ ਸਾਲ ਵਿੱਚ ₹50,000 ਜਾਂ ਘੱਟ ਹਨ, ਇਸ ਲਈ ਕੋਈ ਟੈਕਸ ਨਹੀਂ। ਕ੍ਰਿਪਟੋ ਹੋਰ ਜਾਇਦਾਦ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ: ਸਾਲ ਵਿੱਚ ਉਨ੍ਹਾਂ ਤੋਂ ਮਿਲੇ ਗਹਿਣੇ, "
     "ਸ਼ੇਅਰ ਜਾਂ ਅਜਿਹੇ ਤੋਹਫ਼ੇ ਇਸ ਜੋੜ ਵਿੱਚ ਮਿਲਾਓ; ਪੈਸੇ ਦੇ ਤੋਹਫ਼ਿਆਂ ਦੀ ਆਪਣੀ ₹50,000 ਦੀ ਹੱਦ ਹੈ। ਰਿਸ਼ਤੇਦਾਰਾਂ ਦੇ ਤੋਹਫ਼ਿਆਂ 'ਤੇ ਕਦੇ ਟੈਕਸ ਨਹੀਂ।"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "ਤੁਹਾਡੀ ਕ੍ਰਿਪਟੋ ਆਮਦਨ 'ਤੇ ਟੈਕਸ: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "ਤੁਹਾਡੇ ਕ੍ਰਿਪਟੋ 'ਤੇ ਟੈਕਸ: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 ਦੇ ਲਾਭ 'ਤੇ 30% ਟੈਕਸ$2। $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 ਦੇ ਲਾਭ 'ਤੇ 30% ਟੈਕਸ$2।"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", ਅਤੇ ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ 'ਤੇ $1 ਦੀ ਸਟੇਕਿੰਗ, ਮਾਈਨਿੰਗ, ਏਅਰਡ੍ਰੌਪ ਜਾਂ ਤੋਹਫ਼ਿਆਂ ਦੀ ਆਮਦਨ 'ਤੇ ਟੈਕਸ"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 ਦੇ TDS ਤੋਂ ਬਾਅਦ ਤੁਸੀਂ $2 ਭਰਦੇ ਹੋ।"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 ਦਾ TDS ਟੈਕਸ ਤੋਂ ਵੱਧ ਹੈ: $2 ਦਾ ਰਿਫੰਡ ਮਿਲਣਾ ਚਾਹੀਦਾ ਹੈ।"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 ਲਈ ਮੇਰਾ ਕ੍ਰਿਪਟੋ ਟੈਕਸ: $2 ($3 ਦੇ ਲਾਭ 'ਤੇ 30%)।"),
]
