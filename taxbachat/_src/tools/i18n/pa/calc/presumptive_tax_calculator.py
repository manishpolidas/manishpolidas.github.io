"""Punjabi page pa/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="ਅਨੁਮਾਨਿਤ ਟੈਕਸ (presumptive tax) ਕੈਲਕੁਲੇਟਰ",
    title=f"ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ: 44AD, 44ADA, 44AE, ਪੰਜਾਬੀ ਵਿੱਚ, {Y} | {C.SITE_NAME}",
    desc="ਛੋਟੇ ਕਾਰੋਬਾਰ, ਪੇਸ਼ੇ ਜਾਂ ਮਾਲ ਗੱਡੀਆਂ ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਭਰੋ: 44AD, 44ADA ਜਾਂ 44AE ਵਿੱਚ ਮੰਨਿਆ ਗਿਆ ਮੁਨਾਫ਼ਾ, ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਟੈਕਸ ਅਤੇ ਅਸਲ ਮੁਨਾਫ਼ੇ ਨਾਲ ਤੁਲਨਾ।",
    blurb="44AD, 44ADA ਜਾਂ 44AE ਵਿੱਚ ਮੰਨਿਆ ਗਿਆ ਮੁਨਾਫ਼ਾ ਅਤੇ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਟੈਕਸ।",
    h1="ਅਨੁਮਾਨਿਤ ਟੈਕਸ (presumptive tax) ਕੈਲਕੁਲੇਟਰ",
    lede="ਛੋਟੇ ਕਾਰੋਬਾਰੀ, ਸੂਚੀਬੱਧ ਪੇਸ਼ੇਵਰ ਅਤੇ 10 ਤੱਕ ਮਾਲ ਗੱਡੀਆਂ ਦੇ ਮਾਲਕ ਖਾਤੇ-ਵਹੀ ਰੱਖਣ ਦੀ ਬਜਾਏ ਆਪਣੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਦੇ ਇੱਕ ਤੈਅ ਹਿੱਸੇ 'ਤੇ ਟੈਕਸ "
         "ਭਰ ਸਕਦੇ ਹਨ। ਆਪਣੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਭਰੋ ਅਤੇ ਵੇਖੋ ਕਿ ਕਾਨੂੰਨ ਕਿੰਨਾ ਮੁਨਾਫ਼ਾ ਮੰਨਦਾ ਹੈ, ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਤੁਹਾਡਾ ਟੈਕਸ ਕਿੰਨਾ ਹੈ, ਅਤੇ "
         "ਕੀ ਅਸਲ ਮੁਨਾਫ਼ਾ ਐਲਾਨਣ 'ਤੇ ਘੱਟ ਟੈਕਸ ਲੱਗੇਗਾ।",
    small=f"ਇੱਕ ਵਿਅਕਤੀ (individual) ਲਈ, ਟੈਕਸ ਸਾਲ {Y} ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਨਾਲ। ਕਾਰੋਬਾਰ ਦਾ ਘਾਟਾ ਤਨਖਾਹ ਤੋਂ ਨਹੀਂ ਘਟਾਇਆ ਗਿਆ। " + SHORT,
    secs=[("ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ", [
        "ਖਾਤੇ-ਵਹੀ ਤੋਂ ਮੁਨਾਫ਼ਾ ਕੱਢਣ ਦੀ ਬਜਾਏ ਤੁਸੀਂ ਪ੍ਰਾਪਤੀਆਂ ਦਾ ਇੱਕ ਤੈਅ ਹਿੱਸਾ ਮੁਨਾਫ਼ਾ ਐਲਾਨਦੇ ਹੋ: ਕਾਰੋਬਾਰ ਵਿੱਚ 6% ਜਾਂ 8%, ਪੇਸ਼ੇ ਵਿੱਚ 50%, "
        "ਜਾਂ ਹਰ ਮਾਲ ਗੱਡੀ ਲਈ ਹਰ ਮਹੀਨੇ ਇੱਕ ਤੈਅ ਰਕਮ। ਖ਼ਰਚੇ ਅਤੇ ਘਿਸਾਈ (depreciation) ਪਹਿਲਾਂ ਹੀ ਮੰਨੇ ਹੋਏ ਹਨ।",
        "ਕਾਰੋਬਾਰ: ਬੈਂਕ, UPI ਜਾਂ ਕਾਰਡ ਨਾਲ ਆਈ ਰਕਮ ਦਾ 6% ਅਤੇ ਬਾਕੀ (ਨਕਦ) ਦਾ 8%। ਹੱਦ ₹2 ਕਰੋੜ, ਜਾਂ ₹3 ਕਰੋੜ ਜੇ ਨਕਦ 5% ਜਾਂ ਘੱਟ ਹੋਵੇ।",
        "ਪੇਸ਼ਾ (ਡਾਕਟਰ, ਵਕੀਲ, ਇੰਜੀਨੀਅਰ, ਆਰਕੀਟੈਕਟ, ਅਕਾਊਂਟੈਂਟ ਵਗੈਰਾ): ਪ੍ਰਾਪਤੀਆਂ ਦਾ 50%। ਹੱਦ ₹50 ਲੱਖ, ਜਾਂ ₹75 ਲੱਖ ਜੇ ਨਕਦ 5% ਜਾਂ ਘੱਟ ਹੋਵੇ।",
        "ਮਾਲ ਗੱਡੀਆਂ: 12,000 ਕਿਲੋ ਤੋਂ ਭਾਰੀ ਗੱਡੀ ਲਈ ਹਰ ਟਨ ਹਰ ਮਹੀਨੇ ₹1,000, ਬਾਕੀ ਹਰ ਗੱਡੀ ਲਈ ਹਰ ਮਹੀਨੇ ₹7,500। ਸਾਲ ਵਿੱਚ ਕਦੇ ਵੀ 10 ਤੋਂ ਵੱਧ ਨਾ ਹੋਣ।",
        "ਇਹ ਮੁਨਾਫ਼ਾ ਤੁਹਾਡੀ ਤਨਖਾਹ ਅਤੇ ਹੋਰ ਆਮਦਨ ਵਿੱਚ ਜੁੜ ਕੇ ਸਲੈਬ ਦਰਾਂ 'ਤੇ ਟੈਕਸਯੋਗ ਹੈ। ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਵਿੱਚ ਤਿੰਨੇ ਸਕੀਮਾਂ ਹੁਣ ਧਾਰਾ 58 ਵਿੱਚ ਹਨ।"]),
          ("ਧਿਆਨ ਰੱਖੋ", [
        "ਕਾਰੋਬਾਰ ਜਾਂ ਪੇਸ਼ੇ 'ਤੇ ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਵਾਲੇ ਪੂਰਾ ਅਗਾਊਂ ਟੈਕਸ 15 ਮਾਰਚ 2027 ਤੱਕ ਇੱਕੋ ਵਾਰ ਵਿੱਚ ਭਰ ਸਕਦੇ ਹਨ; ਮਾਲ ਗੱਡੀਆਂ ਵਾਲੇ ਚਾਰ ਕਿਸ਼ਤਾਂ ਵਿੱਚ ਭਰਦੇ ਹਨ।",
        "ਮੰਨੇ ਗਏ ਮੁਨਾਫ਼ੇ ਤੋਂ ਘੱਟ ਐਲਾਨੋ ਅਤੇ ਕੁੱਲ ਆਮਦਨ ਮੂਲ ਛੋਟ ਤੋਂ ਉੱਪਰ ਹੋਵੇ, ਤਾਂ ਖਾਤੇ-ਵਹੀ ਅਤੇ ਟੈਕਸ ਆਡਿਟ (tax audit) ਜ਼ਰੂਰੀ ਹੈ (ਧਾਰਾ 58(3))।",
        "ਕਾਰੋਬਾਰ ਦੀ ਆਮਦਨ ਨਾਲ ਤੁਸੀਂ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਰਹਿੰਦੇ ਹੋ, ਜਦੋਂ ਤੱਕ ਸਮੇਂ ਸਿਰ ਭਰੀ ਰਿਟਰਨ ਵਿੱਚ ਪੁਰਾਣੀ ਨਾ ਚੁਣੋ; ਨਵੀਂ ਵਿੱਚ ਵਾਪਸੀ ਸਿਰਫ਼ ਇੱਕ ਵਾਰ ਹੋ ਸਕਦੀ ਹੈ।",
        "ਗ਼ੈਰ-ਨਿਵਾਸੀ (non-resident) ਕਾਰੋਬਾਰ ਅਤੇ ਪੇਸ਼ੇ ਦੀ ਸਕੀਮ ਨਹੀਂ ਲੈ ਸਕਦੇ; LLP ਅਤੇ ਕੰਪਨੀਆਂ ਵੀ ਨਹੀਂ।"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "ਮੰਨੇ ਗਏ ਮੁਨਾਫ਼ੇ", "your actual profit": "ਤੁਹਾਡੇ ਅਸਲ ਮੁਨਾਫ਼ੇ",
    "not change your tax": "ਤੁਹਾਡਾ ਟੈਕਸ ਨਹੀਂ ਬਦਲੇਗਾ", "5% or less": "5% ਜਾਂ ਘੱਟ", "more than 5%": "5% ਤੋਂ ਵੱਧ",
    "business": "ਕਾਰੋਬਾਰ", "profession": "ਪੇਸ਼ੇ", "goods vehicles": "ਮਾਲ ਗੱਡੀਆਂ", ", salary": ", ਤਨਖਾਹ", ", other income": ", ਹੋਰ ਆਮਦਨ",
}

E = {
    # shared by the three pages
    "Tax with cess": "ਸੈੱਸ (cess) ਸਮੇਤ ਟੈਕਸ", "new regime": "ਨਵੀਂ ਪ੍ਰਣਾਲੀ", "old regime": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ",
    "Step": "ਕਦਮ", "How": "ਕਿਵੇਂ", "Share": "ਹਿੱਸਾ", "All of it": "ਪੂਰਾ", "Advance tax": "ਅਗਾਊਂ ਟੈਕਸ",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "ਤੁਹਾਡਾ ਕੰਮ", "What you do": "ਤੁਸੀਂ ਕੀ ਕਰਦੇ ਹੋ",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "ਪੇਸ਼ਾ: ਡਾਕਟਰ, ਵਕੀਲ, ਇੰਜੀਨੀਅਰ, ਆਰਕੀਟੈਕਟ, ਅਕਾਊਂਟੈਂਟ, ਤਕਨੀਕੀ ਸਲਾਹਕਾਰ, ਇੰਟੀਰੀਅਰ ਡੈਕੋਰੇਟਰ, IT ਪੇਸ਼ੇਵਰ, ਫ਼ਿਲਮ ਕਲਾਕਾਰ, ਕੰਪਨੀ ਸਕੱਤਰ",
    "Business": "ਕਾਰੋਬਾਰ", "Profession": "ਪੇਸ਼ਾ", "Vehicles": "ਮਾਲ ਗੱਡੀਆਂ",
    "Receipts for tax year 2026-27": "ਟੈਕਸ ਸਾਲ 2026-27 ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ",
    "Received by bank, UPI or card": "ਬੈਂਕ, UPI ਜਾਂ ਕਾਰਡ ਨਾਲ ਮਿਲਿਆ",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "ਬੈਂਕ ਟ੍ਰਾਂਸਫ਼ਰ, UPI, ਕਾਰਡ ਅਤੇ ਅਕਾਊਂਟ-ਪੇਯੀ ਚੈੱਕ, ਜੋ ਸਾਲ ਵਿੱਚ ਜਾਂ ਰਿਟਰਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੱਕ ਮਿਲੇ",
    "Received in cash": "ਨਕਦ ਮਿਲਿਆ",
    "Cash, and cheques or drafts that aren’t account payee": "ਨਕਦ, ਅਤੇ ਅਜਿਹੇ ਚੈੱਕ ਜਾਂ ਡਰਾਫ਼ਟ ਜੋ ਅਕਾਊਂਟ-ਪੇਯੀ ਨਹੀਂ ਹਨ",
    "Your goods vehicles": "ਤੁਹਾਡੀਆਂ ਮਾਲ ਗੱਡੀਆਂ",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ਟਰੱਕ, ਟੈਂਪੂ ਅਤੇ ਹੋਰ ਮਾਲ ਗੱਡੀਆਂ ਜੋ ਤੁਹਾਡੀਆਂ ਹਨ, ਜਾਂ ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਸੀਂ ਕਿਰਾਏ ਜਾਂ ਲੀਜ਼ 'ਤੇ ਦਿੰਦੇ ਹੋ। ਟੈਕਸੀ ਜਾਂ ਬੱਸਾਂ ਨਹੀਂ।",
    "Vehicle": "ਗੱਡੀ", "Type": "ਕਿਸਮ", "Weight": "ਭਾਰ", "Profit taken": "ਮੰਨਿਆ ਗਿਆ ਮੁਨਾਫ਼ਾ",
    "Gross vehicle weight on the registration certificate": "ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਸਰਟੀਫ਼ਿਕੇਟ (RC) 'ਤੇ ਲਿਖਿਆ ਕੁੱਲ ਵਾਹਨ ਭਾਰ",
    "Over 12,000 kg": "12,000 ਕਿਲੋ ਤੋਂ ਵੱਧ", "12,000 kg or less": "12,000 ਕਿਲੋ ਜਾਂ ਘੱਟ",
    "Gross vehicle weight in tonnes": "ਕੁੱਲ ਵਾਹਨ ਭਾਰ, ਟਨ ਵਿੱਚ",
    "Heavy vehicles only, for example 16.2": "ਸਿਰਫ਼ ਭਾਰੀ ਗੱਡੀਆਂ ਲਈ, ਜਿਵੇਂ 16.2",
    "Months you owned it in 2026-27": "2026-27 ਵਿੱਚ ਕਿੰਨੇ ਮਹੀਨੇ ਇਹ ਤੁਹਾਡੀ ਰਹੀ",
    "A part of a month counts as a whole month": "ਮਹੀਨੇ ਦਾ ਕੁਝ ਹਿੱਸਾ ਵੀ ਪੂਰਾ ਮਹੀਨਾ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ",
    "Add a vehicle": "ਗੱਡੀ ਜੋੜੋ",
    "Your actual profit": "ਤੁਹਾਡਾ ਅਸਲ ਮੁਨਾਫ਼ਾ",
    "Profit from your books, if you keep them": "ਤੁਹਾਡੇ ਖਾਤੇ-ਵਹੀ ਤੋਂ ਮੁਨਾਫ਼ਾ, ਜੇ ਤੁਸੀਂ ਰੱਖਦੇ ਹੋ",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "ਪ੍ਰਾਪਤੀਆਂ ਘਟਾਓ ਅਸਲ ਕਾਰੋਬਾਰੀ ਖ਼ਰਚੇ। ਘਾਟਾ ਮਾਈਨਸ ਵਿੱਚ ਭਰੋ। ਪਤਾ ਨਾ ਹੋਵੇ ਤਾਂ ਖਾਲੀ ਛੱਡੋ",
    "Your other income, deductions and tax paid": "ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ, ਕਟੌਤੀਆਂ ਅਤੇ ਭਰਿਆ ਹੋਇਆ ਟੈਕਸ",
    "Salary for the year": "ਸਾਲ ਦੀ ਤਨਖਾਹ",
    "Gross salary, before the standard deduction": "ਕੁੱਲ ਤਨਖਾਹ, ਮਿਆਰੀ ਕਟੌਤੀ ਤੋਂ ਪਹਿਲਾਂ",
    "Interest, rent after its 30% deduction, and the rest": "ਵਿਆਜ, 30% ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ ਕਿਰਾਇਆ, ਅਤੇ ਬਾਕੀ",
    "Deductions, old regime only": "ਕਟੌਤੀਆਂ, ਸਿਰਫ਼ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ",
    "80C, 80D and the rest": "80C, 80D ਅਤੇ ਬਾਕੀ",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D ਅਤੇ ਬਾਕੀ (ਹੁਣ ਧਾਰਾ 123 ਤੋਂ 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "ਪਹਿਲਾਂ ਹੀ ਭਰਿਆ TDS ਅਤੇ ਅਗਾਊਂ ਟੈਕਸ",
    "From your AIS or Form 26AS": "ਆਪਣੇ AIS ਜਾਂ Form 26AS ਤੋਂ",
    "Do you need a tax audit?": "ਕੀ ਤੁਹਾਨੂੰ ਟੈਕਸ ਆਡਿਟ (tax audit) ਚਾਹੀਦਾ ਹੈ?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "ਹਰ ਮਾਲ ਗੱਡੀ ਜੋੜੋ: ਉਸ ਦੀ ਕਿਸਮ, ਉਸ ਦਾ ਭਾਰ ਅਤੇ 2026-27 ਵਿੱਚ ਕਿੰਨੇ ਮਹੀਨੇ ਉਹ ਤੁਹਾਡੀ ਰਹੀ।",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 ਦਾ ਆਪਣਾ ਟਰਨਓਵਰ ਭਰੋ: ਬੈਂਕ, UPI ਜਾਂ ਕਾਰਡ ਨਾਲ ਕਿੰਨਾ ਆਇਆ, ਅਤੇ ਨਕਦ ਕਿੰਨਾ।",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 ਦੀ ਆਪਣੀ ਫ਼ੀਸ ਭਰੋ: ਬੈਂਕ, UPI ਜਾਂ ਕਾਰਡ ਨਾਲ ਕਿੰਨੀ ਆਈ, ਅਤੇ ਨਕਦ ਕਿੰਨੀ।",
    "Limit for presumptive tax": "ਅਨੁਮਾਨਿਤ ਟੈਕਸ: ਹੱਦ", "Presumptive profit": "ਮੰਨਿਆ ਗਿਆ ਮੁਨਾਫ਼ਾ", "No turnover limit for goods vehicles": "ਮਾਲ ਗੱਡੀਆਂ ਲਈ ਟਰਨਓਵਰ ਦੀ ਕੋਈ ਹੱਦ ਨਹੀਂ",
    "Up to 12 tonnes": "12 ਟਨ ਤੱਕ", "Up to 10 vehicles at any time.": "ਕਿਸੇ ਵੀ ਸਮੇਂ 10 ਗੱਡੀਆਂ ਤੱਕ।",
    "Not a heavy vehicle.": "ਭਾਰੀ ਗੱਡੀ ਨਹੀਂ।",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 ਟਨ ਜਾਂ ਘੱਟ ਕੁੱਲ ਭਾਰ ਵਾਲੀ ਗੱਡੀ ਹਰ ਮਹੀਨੇ ₹7,500 'ਤੇ ਮੰਨੀ ਜਾਂਦੀ ਹੈ, ਇਸ ਲਈ ਉਹੀ ਲਿਆ ਗਿਆ ਹੈ।",
    "A year has 12 months, so months above 12 are left out.": "ਸਾਲ ਵਿੱਚ 12 ਮਹੀਨੇ ਹੁੰਦੇ ਹਨ, ਇਸ ਲਈ 12 ਤੋਂ ਉੱਪਰ ਦੇ ਮਹੀਨੇ ਛੱਡ ਦਿੱਤੇ ਗਏ ਹਨ।",
    "Turnover": "ਟਰਨਓਵਰ", "Gross receipts": "ਕੁੱਲ ਪ੍ਰਾਪਤੀਆਂ",
    "6% of what came in by bank, UPI or card": "ਬੈਂਕ, UPI ਜਾਂ ਕਾਰਡ ਨਾਲ ਆਈ ਰਕਮ ਦਾ 6%",
    "8% of what came in cash": "ਨਕਦ ਆਈ ਰਕਮ ਦਾ 8%", "The two added together": "ਦੋਹਾਂ ਦਾ ਜੋੜ",
    "Presumptive tax isn’t open to you": "ਅਨੁਮਾਨਿਤ ਟੈਕਸ (presumptive tax) ਤੁਹਾਡੇ ਲਈ ਉਪਲਬਧ ਨਹੀਂ",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "ਕਾਰੋਬਾਰ ਜਾਂ ਪੇਸ਼ੇ ਦੀਆਂ ਸਕੀਮਾਂ ਸਿਰਫ਼ ਨਿਵਾਸੀਆਂ ਲਈ ਹਨ; ਗ਼ੈਰ-ਨਿਵਾਸੀ ਖਾਤੇ-ਵਹੀ ਦੇ ਅਸਲ ਮੁਨਾਫ਼ੇ 'ਤੇ ਟੈਕਸ ਭਰਦੇ ਹਨ।",
    "Keep books instead.": "ਇਸ ਦੀ ਬਜਾਏ ਖਾਤੇ-ਵਹੀ ਰੱਖੋ।",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "ਤੁਹਾਡਾ ਮੁਨਾਫ਼ਾ ਉਹੀ ਹੈ ਜੋ ਤੁਹਾਡੇ ਖਾਤੇ ਵਿਖਾਉਂਦੇ ਹਨ। ਕਿਸੇ CA ਨੂੰ ਪੁੱਛੋ ਕਿ ਕੀ ਤੁਹਾਨੂੰ ਟੈਕਸ ਆਡਿਟ (tax audit) ਵੀ ਚਾਹੀਦਾ ਹੈ।",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "ਤੁਹਾਡਾ ਮੁਨਾਫ਼ਾ ਉਹੀ ਹੈ ਜੋ ਤੁਹਾਡੇ ਖਾਤੇ ਵਿਖਾਉਂਦੇ ਹਨ। ਟਰਨਓਵਰ ₹1 ਕਰੋੜ ਤੋਂ ਵੱਧ ਹੋਵੇ ਤਾਂ ਟੈਕਸ ਆਡਿਟ (tax audit) ਜ਼ਰੂਰੀ ਹੈ, ਜਾਂ ₹10 ਕਰੋੜ ਤੋਂ ਵੱਧ, "
        "ਜੇ ਨਕਦ ਪ੍ਰਾਪਤੀਆਂ ਅਤੇ ਨਕਦ ਭੁਗਤਾਨ ਦੋਵੇਂ 5% ਜਾਂ ਘੱਟ ਹੋਣ: ਟੈਕਸ ਆਡਿਟ ਜਾਂਚ ਨਾਲ ਵੇਖੋ।",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "ਤੁਹਾਡਾ ਮੁਨਾਫ਼ਾ ਉਹੀ ਹੈ ਜੋ ਤੁਹਾਡੇ ਖਾਤੇ ਵਿਖਾਉਂਦੇ ਹਨ, ਅਤੇ ₹50 ਲੱਖ ਤੋਂ ਵੱਧ ਪ੍ਰਾਪਤੀਆਂ 'ਤੇ ਟੈਕਸ ਆਡਿਟ (tax audit) ਜ਼ਰੂਰੀ ਹੈ।",
    "Enter your actual profit to see the tax on it.": "ਉਸ 'ਤੇ ਟੈਕਸ ਵੇਖਣ ਲਈ ਆਪਣਾ ਅਸਲ ਮੁਨਾਫ਼ਾ ਭਰੋ।",
    "TDS and advance tax paid": "ਭਰਿਆ ਹੋਇਆ TDS ਅਤੇ ਅਗਾਊਂ ਟੈਕਸ", "Advance tax still to pay": "ਹਾਲੇ ਭਰਨਾ ਬਾਕੀ ਅਗਾਊਂ ਟੈਕਸ",
    "Tax still to pay, no advance tax needed": "ਭਰਨਾ ਬਾਕੀ ਟੈਕਸ, ਅਗਾਊਂ ਟੈਕਸ ਦੀ ਲੋੜ ਨਹੀਂ",
    "Less TDS and advance tax paid": "ਘਟਾਓ: ਭਰਿਆ ਹੋਇਆ TDS ਅਤੇ ਅਗਾਊਂ ਟੈਕਸ",
    "Advance tax to pay": "ਭਰਨ ਵਾਲਾ ਅਗਾਊਂ ਟੈਕਸ", "Left to pay with your return": "ਰਿਟਰਨ ਨਾਲ ਭਰਨਾ ਬਾਕੀ",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "ਅਨੁਮਾਨਿਤ ਟੈਕਸ 'ਤੇ ਇਹ 15 ਮਾਰਚ 2027 ਤੱਕ ਬਣਦਾ ਸੀ; ਘਾਟ 'ਤੇ ਵਿਆਜ ਲੱਗ ਸਕਦਾ ਹੈ",
    "All by 15 March 2027 on presumptive tax": "ਅਨੁਮਾਨਿਤ ਟੈਕਸ 'ਤੇ ਪੂਰਾ 15 ਮਾਰਚ 2027 ਤੱਕ",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 ਜੂਨ, ਸਤੰਬਰ, ਦਸੰਬਰ ਅਤੇ ਮਾਰਚ ਤੱਕ 15%, 45%, 75% ਅਤੇ 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 ਤੋਂ ਘੱਟ, ਇਸ ਲਈ ਅਗਾਊਂ ਟੈਕਸ ਨਹੀਂ",
    "TDS is more than the tax": "TDS ਟੈਕਸ ਤੋਂ ਵੱਧ ਹੈ",
    "The old regime costs less.": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਸਸਤੀ ਹੈ।",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "ਕਾਰੋਬਾਰ ਦੀ ਆਮਦਨ ਨਾਲ ਤੁਸੀਂ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਰਹਿੰਦੇ ਹੋ, ਜਦੋਂ ਤੱਕ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੱਕ ਭਰੀ ਰਿਟਰਨ ਵਿੱਚ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਨਾ ਚੁਣੋ (ਪੁਰਾਣੇ ਨਿਯਮਾਂ ਵਿੱਚ Form 10-IEA; "
        "ਹੁਣ ਇਹ ਚੋਣ ਰਿਟਰਨ ਵਿੱਚ ਹੀ ਹੁੰਦੀ ਹੈ), ਅਤੇ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਤੁਸੀਂ ਸਿਰਫ਼ ਇੱਕ ਵਾਰ ਵਾਪਸ ਆ ਸਕਦੇ ਹੋ।",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "ਦੇਰ ਨਾਲ ਭਰੇ ਅਗਾਊਂ ਟੈਕਸ 'ਤੇ 1% ਵਿਆਜ ਲੱਗਦਾ ਹੈ; 31 ਮਾਰਚ ਤੋਂ ਬਾਅਦ ਭੁਗਤਾਨ ਹੋਣ ਤੱਕ ਹਰ ਮਹੀਨੇ 1% ਲੱਗਦਾ ਹੈ।",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "ਗੱਡੀ $1"),
    (r"^Vehicle (\d+), heavy$", "ਗੱਡੀ $1, ਭਾਰੀ"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "ਗੱਡੀ $1, ਭਾਰੀ, $2 ਟਨ"),
    (r"^Vehicle (\d+), not heavy$", "ਗੱਡੀ $1, ਭਾਰੀ ਨਹੀਂ"),
    (r"^([\d.]+) tonnes$", "$1 ਟਨ"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 ਟਨ × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "ਗੱਡੀ $1 $2 ਵਿੱਚ ਕਿੰਨੇ ਮਹੀਨੇ ਤੁਹਾਡੀ ਰਹੀ, ਉਹ ਭਰੋ।"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "ਗੱਡੀ $1 ਦਾ ਕੁੱਲ ਵਾਹਨ ਭਾਰ ਟਨ ਵਿੱਚ ਭਰੋ।"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "ਇਹ ਸਕੀਮ ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਲਈ ਹੈ ਜਿਨ੍ਹਾਂ ਕੋਲ ਸਾਲ ਵਿੱਚ ਹਰ ਸਮੇਂ 10 ਜਾਂ ਘੱਟ ਗੱਡੀਆਂ ਹੋਣ। ਇਹ $1 ਗੱਡੀਆਂ ਠੀਕ ਹਨ, ਜੇ ਇਕੱਠੀਆਂ ਕਦੇ 10 ਤੋਂ ਵੱਧ ਨਹੀਂ ਰਹੀਆਂ।"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "ਤੁਸੀਂ $1 ਮਾਲ ਗੱਡੀਆਂ ਲਿਖੀਆਂ। ਇਹ ਸਕੀਮ ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਲਈ ਹੈ ਜਿਨ੍ਹਾਂ ਕੋਲ ਸਾਲ ਵਿੱਚ ਕਿਸੇ ਵੀ ਸਮੇਂ 10 ਜਾਂ ਘੱਟ ਗੱਡੀਆਂ ਹੋਣ, ਇਸ ਲਈ ਇਕੱਠੀਆਂ 10 ਤੋਂ ਵੱਧ ਰਹੀਆਂ ਤਾਂ ਇਹ ਉਪਲਬਧ ਨਹੀਂ।"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "ਇਸ ਵਿੱਚ ਨਕਦ $1 ਹੈ, $2, ਇਸ ਲਈ ਹੱਦ $3 ਹੈ"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 ਦਾ 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "ਤੁਹਾਡਾ ਟਰਨਓਵਰ $1 ਹੈ, ਜੋ $2 ਦੀ ਹੱਦ ਤੋਂ ਵੱਧ ਹੈ।"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "ਤੁਹਾਡਾ ਟਰਨਓਵਰ $1 ਹੈ, ਜੋ $2 ਦੀ ਹੱਦ ਤੋਂ ਵੱਧ ਹੈ; ਇਹ ਹੱਦ ਇਸ ਲਈ ਲਾਗੂ ਹੈ ਕਿਉਂਕਿ 5% ਤੋਂ ਵੱਧ ਰਕਮ ਨਕਦ ਆਈ।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "ਤੁਹਾਡੀਆਂ ਪ੍ਰਾਪਤੀਆਂ $1 ਹਨ, ਜੋ $2 ਦੀ ਹੱਦ ਤੋਂ ਵੱਧ ਹਨ।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "ਤੁਹਾਡੀਆਂ ਪ੍ਰਾਪਤੀਆਂ $1 ਹਨ, ਜੋ $2 ਦੀ ਹੱਦ ਤੋਂ ਵੱਧ ਹਨ; ਇਹ ਹੱਦ ਇਸ ਲਈ ਲਾਗੂ ਹੈ ਕਿਉਂਕਿ 5% ਤੋਂ ਵੱਧ ਰਕਮ ਨਕਦ ਆਈ।"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 ਲਈ ਅਨੁਮਾਨਿਤ ਟੈਕਸ (presumptive tax) ਮੇਰੇ ਲਈ ਉਪਲਬਧ ਨਹੀਂ।"),
    (r"^Your tax: <em>" + A + r"</em>$", "ਤੁਹਾਡਾ ਟੈਕਸ: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "ਤੁਹਾਡਾ ਟੈਕਸ: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 'ਤੇ, $3 ਪ੍ਰਣਾਲੀ ਵਿੱਚ, ਜੋ $5 ਪ੍ਰਣਾਲੀ ਨਾਲੋਂ $4 ਘੱਟ ਹੈ।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 'ਤੇ, ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਬਰਾਬਰ।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 'ਤੇ। ਕਿਸੇ ਵੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਟੈਕਸ ਨਹੀਂ।"),
    (r"^Tax, (new|old) regime$", "ਟੈਕਸ, $1 ਪ੍ਰਣਾਲੀ"),
    (r"^Tax in the (new|old) regime$", "$1 ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਟੈਕਸ"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "ਤੁਹਾਡੇ $1 ਦਾ ਮੁਨਾਫ਼ਾ$2$3, ਸਲੈਬ ਦਰਾਂ 'ਤੇ"),
    (r"^Your books show less: " + A + r"\.$", "ਤੁਹਾਡੇ ਖਾਤੇ ਘੱਟ ਵਿਖਾਉਂਦੇ ਹਨ: $1।"),
    (r"^cut your tax by " + A + r"$", "ਤੁਹਾਡਾ ਟੈਕਸ $1 ਘਟ ਜਾਵੇਗਾ"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "ਤੁਹਾਨੂੰ ਖਾਤੇ-ਵਹੀ ਰੱਖਣੀ ਪਵੇਗੀ ਅਤੇ ਟੈਕਸ ਆਡਿਟ (tax audit) ਕਰਾਉਣਾ ਪਵੇਗਾ, ਕਿਉਂਕਿ ਤੁਹਾਡੀ ਕੁੱਲ ਆਮਦਨ $1 ਹੈ, ਜੋ $2 ਦੀ ਮੂਲ ਛੋਟ ਤੋਂ ਵੱਧ ਹੈ (ਧਾਰਾ 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "ਤੁਹਾਨੂੰ ਖਾਤੇ-ਵਹੀ ਰੱਖਣੀ ਪਵੇਗੀ; ਆਡਿਟ ਨਹੀਂ, ਕਿਉਂਕਿ ਤੁਹਾਡੀ ਕੁੱਲ ਆਮਦਨ $1 ਦੀ ਮੂਲ ਛੋਟ ਦੇ ਅੰਦਰ ਹੈ"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 ਦੀ ਥਾਂ ਇਹ ਐਲਾਨਣ ਨਾਲ $2, ਪਰ $3। ਜੇ ਤੁਸੀਂ ਪਿਛਲੇ ਪੰਜ ਸਾਲਾਂ ਵਿੱਚ ਕਿਸੇ ਸਾਲ ਇਹ ਸਕੀਮ ਲਈ ਸੀ, ਤਾਂ ਅਗਲੇ ਪੰਜ ਸਾਲ ਵੀ ਇਸ ਨੂੰ ਨਹੀਂ ਲੈ ਸਕੋਗੇ।"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 ਦੀ ਥਾਂ ਇਹ ਐਲਾਨਣ ਨਾਲ $2, ਪਰ $3।"),
    (r"^Your books show more: " + A + r"\.$", "ਤੁਹਾਡੇ ਖਾਤੇ ਵੱਧ ਵਿਖਾਉਂਦੇ ਹਨ: $1।"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "ਤੁਹਾਡੀ ਅਸਲ ਕਮਾਈ ਜੋ ਵੀ ਹੋਵੇ, ਸਕੀਮ $1 ਨੂੰ ਤੁਹਾਡਾ ਮੁਨਾਫ਼ਾ ਮੰਨਦੀ ਹੈ; ਤੁਸੀਂ ਚਾਹੋ ਤਾਂ ਵੱਧ ਐਲਾਨ ਸਕਦੇ ਹੋ।"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 ਤੱਕ: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 ਤੱਕ"),
    (r"^(\d+%) in all$", "ਕੁੱਲ $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 ਤੱਕ"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "ਦੇਰ ਨਾਲ: ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਲੰਘ ਚੁੱਕੀ ਹੈ, ਅਤੇ ਦੇਰ ਵਾਲੀ ਰਿਟਰਨ $1 ਤੱਕ ਭਰੀ ਜਾ ਸਕਦੀ ਹੈ, ₹1,000 ਦੀ ਫ਼ੀਸ ਨਾਲ, ਜਾਂ ਆਮਦਨ ₹5 ਲੱਖ ਤੋਂ ਵੱਧ ਹੋਵੇ ਤਾਂ ₹5,000 ਨਾਲ"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "ਖਾਤੇ-ਵਹੀ ਜਾਂ ਆਡਿਟ ਦੀ ਲੋੜ ਨਹੀਂ, ਬਸ਼ਰਤੇ ਤੁਸੀਂ ਘੱਟੋ-ਘੱਟ $1 ਐਲਾਨੋ। $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "ਖਾਤੇ-ਵਹੀ ਜਾਂ ਆਡਿਟ ਦੀ ਲੋੜ ਨਹੀਂ। $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "ਜੇ ਤੁਹਾਡੀ ਕੁੱਲ ਆਮਦਨ $1 ਤੱਕ ਹੈ, ਕੋਈ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਲਾਭ ਨਹੀਂ, ਦੋ ਤੋਂ ਵੱਧ ਮਕਾਨ ਨਹੀਂ ਅਤੇ ਖੇਤੀ ਦੀ ਆਮਦਨ $2 ਤੋਂ ਵੱਧ ਨਹੀਂ, "
     "ਤਾਂ ITR-4 (ਸੁਗਮ) ਭਰੋ (ਬਾਕੀ ਸ਼ਰਤਾਂ $3ITR ਫ਼ਾਰਮ ਖੋਜਕ$4 ਜਾਂਚਦਾ ਹੈ); ਨਹੀਂ ਤਾਂ ITR-3, $5।"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 ਲੱਖ ਤੋਂ ਵੱਧ ਟਰਨਓਵਰ: $1GST ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਜਾਂਚ$2 ਨਾਲ ਵੇਖੋ ਕਿ ਕੀ ਤੁਹਾਨੂੰ GST ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦੀ ਹੈ।"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 ਲੱਖ ਤੋਂ ਵੱਧ ਟਰਨਓਵਰ: ਮਣੀਪੁਰ, ਮਿਜ਼ੋਰਮ, ਨਾਗਾਲੈਂਡ ਅਤੇ ਤ੍ਰਿਪੁਰਾ ਵਿੱਚ ਸੇਵਾਵਾਂ ਦੇਣ ਵਾਲੇ ਕਾਰੋਬਾਰ ਨੂੰ ₹10 ਲੱਖ ਤੋਂ GST ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦੀ ਹੈ; $1GST ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਜਾਂਚ$2 ਨਾਲ ਵੇਖੋ।"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 ਲਈ ਮੇਰਾ ਮੰਨਿਆ ਗਿਆ ਮੁਨਾਫ਼ਾ $2 ਹੈ। ਮੇਰਾ ਇਨਕਮ ਟੈਕਸ: $4 ਪ੍ਰਣਾਲੀ ਵਿੱਚ $3।"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "ਮੇਰਾ ਇਨਕਮ ਟੈਕਸ: $2 ਪ੍ਰਣਾਲੀ ਵਿੱਚ $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "ਦੁਕਾਨ, ਵਪਾਰ, ਵਰਕਸ਼ਾਪ, ਖਾਣ-ਪੀਣ ਦੀ ਰੇੜ੍ਹੀ ਜਾਂ ਠੇਕੇ ਦਾ ਕੰਮ: ਕਾਰੋਬਾਰ ਚੁਣੋ। ਤੁਹਾਡੇ ਆਪਣੇ ਟਰੱਕ ਜਾਂ ਟੈਂਪੂ: ਮਾਲ ਗੱਡੀਆਂ ਚੁਣੋ।",
})
