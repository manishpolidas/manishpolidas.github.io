"""Punjabi page pa/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/bond_debenture.py (the form and the page; the holding period, the section 76 date,
the carry-forward years and the TDS row in RULES, read here too), static/t/bond-tax.js (the results). Generated
for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.bond_debenture import LTR, NPR, RULES, THR, TDSR

# The figures, from the English page's data: 12 months, the 12.5% rate, the TDS rate, limit and no-PAN rate,
# the 23 July 2024 date of section 76 (day and year; the month is a word) and the carry-forward years.
_F = dict(M=RULES["listed"], R=LTR, T=TDSR, X=THR, N=NPR, CD=int(RULES["cut"][8:]), CY=RULES["cut"][:4],
          Y=RULES["carry"], TY=C.TAX_YEAR)

PAGE = dict(
    name='ਬਾਂਡ ਅਤੇ ਡਿਬੈਂਚਰ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ',
    title='ਬਾਂਡ ਅਤੇ ਡਿਬੈਂਚਰ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ: ਸੂਚੀਬੱਧ, ਗ਼ੈਰ-ਸੂਚੀਬੱਧ, ਮਾਰਕੀਟ-ਲਿੰਕਡ, ਪੰਜਾਬੀ ਵਿੱਚ' + " | " + C.SITE_NAME,
    desc="ਬਾਂਡ, ਡਿਬੈਂਚਰ, ਮਾਰਕੀਟ-ਲਿੰਕਡ ਡਿਬੈਂਚਰ ਜਾਂ ਜ਼ੀਰੋ-ਕੂਪਨ ਬਾਂਡ ਵੇਚਿਆ ਜਾਂ ਰਿਡੀਮ ਕੀਤਾ? ਵੇਖੋ ਲਾਭ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਹੈ ਜਾਂ ਲੰਮੇ ਸਮੇਂ ਦਾ, ਉਸ 'ਤੇ ਅਤੇ ਵਿਆਜ 'ਤੇ ਕਿੰਨਾ ਟੈਕਸ।",
    blurb="ਸੂਚੀਬੱਧ, ਗ਼ੈਰ-ਸੂਚੀਬੱਧ, ਮਾਰਕੀਟ-ਲਿੰਕਡ ਜਾਂ ਜ਼ੀਰੋ-ਕੂਪਨ: ਥੋੜ੍ਹੇ ਜਾਂ ਲੰਮੇ ਸਮੇਂ ਦਾ, ਲਾਭ ਅਤੇ ਵਿਆਜ 'ਤੇ ਟੈਕਸ, ਅਤੇ TDS।",
    h1='ਬਾਂਡ ਅਤੇ ਡਿਬੈਂਚਰ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ',
    lede="ਤੁਹਾਡੇ ਕੋਲ ਕੀ ਸੀ ਚੁਣੋ, ਕਿੰਨਾ ਦਿੱਤਾ, ਕਿੰਨਾ ਮਿਲਿਆ, ਤਾਰੀਖ਼ਾਂ ਅਤੇ ਸਾਲ ਦਾ ਵਿਆਜ ਭਰੋ। ਵੇਖੋ ਲਾਭ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਹੈ ਜਾਂ ਲੰਮੇ ਸਮੇਂ ਦਾ, ਹਰ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਉਸ 'ਤੇ ਅਤੇ ਵਿਆਜ 'ਤੇ ਟੈਕਸ, ਅਤੇ ਵਿਆਜ 'ਤੇ TDS।",
    small="ਨਿਵੇਸ਼ ਵਜੋਂ ਬਾਂਡ ਰੱਖਣ ਵਾਲੇ ਨਿਵਾਸੀ ਵਿਅਕਤੀ ਲਈ, {CD} ਜੁਲਾਈ {CY} ਤੋਂ ਟੈਕਸ ਸਾਲ {TY} ਦੇ ਅੰਤ ਤੱਕ ਦੀ ਵਿਕਰੀ 'ਤੇ। ਟੈਕਸ ਲਾਭ ਸਮੇਤ ਅਤੇ ਬਿਨਾਂ, ਫਿਰ ਵਿਆਜ ਜੋੜ ਕੇ, ਸਾਲ ਦੇ ਤੁਹਾਡੇ ਟੈਕਸ ਦਾ ਫ਼ਰਕ ਹੈ, ਛੋਟ (rebate), ਸਰਚਾਰਜ ਅਤੇ ਸੈੱਸ ਸਮੇਤ।".format(**_F) + " " + SHORT,
    secs=[
        ('ਹਿਸਾਬ ਕਿਵੇਂ ਹੁੰਦਾ ਹੈ', [
            "ਲਾਭ = ਜੋ ਮਿਲਿਆ, ਉਸ ਵਿੱਚੋਂ ਦਿੱਤੀ ਕੀਮਤ ਅਤੇ ਵੇਚਣ ਦਾ ਖ਼ਰਚ ਘਟਾ ਕੇ, ਇੰਡੈਕਸੇਸ਼ਨ ਤੋਂ ਬਿਨਾਂ (ਧਾਰਾ 72)। ਸੂਚੀਬੱਧ ਬਾਂਡ ਜਾਂ ਡਿਬੈਂਚਰ, ਜਾਂ ਜ਼ੀਰੋ-ਕੂਪਨ ਬਾਂਡ, {M} ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਰੱਖਿਆ ਤਾਂ ਲੰਮੇ ਸਮੇਂ ਦਾ (ਧਾਰਾ 2(101)) ਅਤੇ ਉਸ 'ਤੇ {R} ਟੈਕਸ (ਧਾਰਾ 197)।".format(**_F),
            "ਮਾਰਕੀਟ-ਲਿੰਕਡ ਡਿਬੈਂਚਰ, ਅਤੇ {CD} ਜੁਲਾਈ {CY} ਤੋਂ ਵੇਚਿਆ, ਰਿਡੀਮ ਹੋਇਆ ਜਾਂ ਮਿਆਦ ਪੂਰੀ ਹੋਇਆ ਗ਼ੈਰ-ਸੂਚੀਬੱਧ ਬਾਂਡ ਜਾਂ ਡਿਬੈਂਚਰ, ਹਮੇਸ਼ਾ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਹੈ (ਧਾਰਾ 76)। ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ ਤੁਹਾਡੀ ਆਮਦਨ ਵਿੱਚ ਜੁੜਦਾ ਹੈ ਅਤੇ ਸਲੈਬ ਦਰਾਂ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।".format(**_F),
            "ਵਿਆਜ 'ਤੇ ਉਸੇ ਸਾਲ ਸਲੈਬ ਦਰਾਂ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਮਿਲਿਆ। ਸਾਲ ਵਿੱਚ {X} ਤੋਂ ਵੱਧ ਹੋਣ 'ਤੇ ਦੇਣ ਵਾਲਾ {T} TDS ਕੱਟਦਾ ਹੈ (ਧਾਰਾ 393(1)), PAN ਨਾ ਹੋਵੇ ਤਾਂ {N}; ਇਹ ਤੁਹਾਡੇ ਟੈਕਸ ਵਿੱਚ ਹੀ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ।".format(**_F),
        ]),
        ('ਧਿਆਨ ਰੱਖੋ', [
            "ਇੱਥੇ ਜ਼ੀਰੋ-ਕੂਪਨ ਬਾਂਡ ਉਹ ਹੈ ਜਿਸ ਨੂੰ ਕੇਂਦਰ ਸਰਕਾਰ ਨੇ ਅਧਿਸੂਚਿਤ ਕੀਤਾ ਹੈ (ਧਾਰਾ 2(112))। ਇਹ ਪੰਨਾ ਧਾਰਾ 76 ਨੂੰ ਗ਼ੈਰ-ਸੂਚੀਬੱਧ ਜ਼ੀਰੋ-ਕੂਪਨ ਬਾਂਡ 'ਤੇ ਵੀ ਲਾਗੂ ਮੰਨਦਾ ਹੈ; ਟੈਕਸ ਸਲਾਹਕਾਰ ਨੂੰ ਪੁੱਛੋ।",
            "ਟੈਕਸ-ਮੁਕਤ ਬਾਂਡ ਦਾ ਵਿਆਜ ਛੋਟ ਵਿੱਚ ਹੈ: ਵਿਆਜ ਖ਼ਾਲੀ ਛੱਡੋ। ਦੋ ਕੂਪਨ ਤਾਰੀਖ਼ਾਂ ਦੇ ਵਿਚਕਾਰ ਵੇਚੇ ਸੂਚੀਬੱਧ ਬਾਂਡ ਦੀ ਕੀਮਤ ਕੰਟਰੈਕਟ ਨੋਟ ਮੁਤਾਬਕ ਭਰੋ; ਕੀਮਤ ਵਿੱਚ ਸ਼ਾਮਲ ਵਿਆਜ 'ਤੇ ਟੈਕਸ ਦਾ ਹਿਸਾਬ ਇੱਥੇ ਨਹੀਂ।",
            'ਘਾਟਾ ਪੂੰਜੀ ਲਾਭ ਵਿੱਚੋਂ ਘਟਾਇਆ ਜਾ ਸਕਦਾ ਹੈ (ਲੰਮੇ ਸਮੇਂ ਦਾ ਘਾਟਾ ਸਿਰਫ਼ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ਵਿੱਚੋਂ) ਅਤੇ {Y} ਟੈਕਸ ਸਾਲਾਂ ਤੱਕ ਅੱਗੇ ਲਿਜਾਇਆ ਜਾ ਸਕਦਾ ਹੈ। ਟੈਕਸ ਸਾਲ {TY} ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਵਿਕਰੀ ਲਈ ਇਹੀ ਨਿਯਮ ਆਮਦਨ ਕਰ ਐਕਟ, 1961 ਵਿੱਚ ਸਨ।'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'ਬਾਂਡ ਜਾਂ ਡਿਬੈਂਚਰ',
    'What you held':
        'ਤੁਹਾਡੇ ਕੋਲ ਕੀ ਸੀ',
    'Listed bond or debenture':
        'ਸੂਚੀਬੱਧ ਬਾਂਡ ਜਾਂ ਡਿਬੈਂਚਰ',
    'Unlisted bond or debenture':
        'ਗ਼ੈਰ-ਸੂਚੀਬੱਧ ਬਾਂਡ ਜਾਂ ਡਿਬੈਂਚਰ',
    'Market-linked debenture':
        'ਮਾਰਕੀਟ-ਲਿੰਕਡ ਡਿਬੈਂਚਰ',
    'Zero-coupon bond, listed':
        'ਜ਼ੀਰੋ-ਕੂਪਨ ਬਾਂਡ, ਸੂਚੀਬੱਧ',
    'Zero-coupon bond, not listed':
        'ਜ਼ੀਰੋ-ਕੂਪਨ ਬਾਂਡ, ਸੂਚੀਬੱਧ ਨਹੀਂ',
    'Date you bought it':
        'ਖ਼ਰੀਦਣ ਦੀ ਤਾਰੀਖ਼',
    'The day it was allotted to you, or the day you bought it':
        'ਜਿਸ ਦਿਨ ਤੁਹਾਨੂੰ ਅਲਾਟ ਹੋਇਆ, ਜਾਂ ਜਿਸ ਦਿਨ ਤੁਸੀਂ ਖ਼ਰੀਦਿਆ',
    'What you paid':
        'ਤੁਸੀਂ ਕਿੰਨਾ ਦਿੱਤਾ',
    'The price, plus brokerage when you bought':
        'ਕੀਮਤ, ਅਤੇ ਖ਼ਰੀਦਣ ਵੇਲੇ ਦੀ ਬ੍ਰੋਕਰੇਜ',
    'Date you sold it, or it was redeemed or matured':
        'ਵੇਚਣ, ਰਿਡੀਮ ਹੋਣ ਜਾਂ ਮਿਆਦ ਪੂਰੀ ਹੋਣ ਦੀ ਤਾਰੀਖ਼',
    'What you got':
        'ਤੁਹਾਨੂੰ ਕਿੰਨਾ ਮਿਲਿਆ',
    'The sale price or the redemption amount, without the interest':
        'ਵਿਕਰੀ ਕੀਮਤ ਜਾਂ ਰਿਡੀਮ ਦੀ ਰਕਮ, ਵਿਆਜ ਤੋਂ ਬਿਨਾਂ',
    'Costs of selling':
        'ਵੇਚਣ ਦਾ ਖ਼ਰਚ',
    'Brokerage and charges':
        'ਬ੍ਰੋਕਰੇਜ ਅਤੇ ਖ਼ਰਚੇ',
    'Interest you got in that tax year':
        'ਉਸ ਟੈਕਸ ਸਾਲ ਵਿੱਚ ਮਿਲਿਆ ਵਿਆਜ',
    'Coupons paid on this bond or debenture in the year; blank if none':
        "ਸਾਲ ਵਿੱਚ ਇਸ ਬਾਂਡ ਜਾਂ ਡਿਬੈਂਚਰ 'ਤੇ ਮਿਲੇ ਕੂਪਨ; ਨਾ ਮਿਲੇ ਹੋਣ ਤਾਂ ਖ਼ਾਲੀ ਛੱਡੋ",
    'Tax on your bond':
        "ਤੁਹਾਡੇ ਬਾਂਡ 'ਤੇ ਟੈਕਸ",
    'Pick what you held and enter the dates and the amounts.':
        'ਤੁਹਾਡੇ ਕੋਲ ਕੀ ਸੀ ਚੁਣੋ ਅਤੇ ਤਾਰੀਖ਼ਾਂ ਤੇ ਰਕਮਾਂ ਭਰੋ।',
    'TDS rates on interest and more':
        "ਵਿਆਜ ਅਤੇ ਹੋਰ ਭੁਗਤਾਨਾਂ 'ਤੇ TDS ਦਰਾਂ",
    'Short or long-term, any asset':
        "ਥੋੜ੍ਹੇ ਜਾਂ ਲੰਮੇ ਸਮੇਂ ਦਾ, ਕਿਸੇ ਵੀ ਜਾਇਦਾਦ 'ਤੇ",
    'Enter both dates, what you paid and what you got.':
        'ਦੋਵੇਂ ਤਾਰੀਖ਼ਾਂ, ਤੁਸੀਂ ਕਿੰਨਾ ਦਿੱਤਾ ਅਤੇ ਕਿੰਨਾ ਮਿਲਿਆ, ਭਰੋ।',
    'The sale date is before the purchase date. Check both dates.':
        'ਵੇਚਣ ਦੀ ਤਾਰੀਖ਼ ਖ਼ਰੀਦਣ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਪਹਿਲਾਂ ਹੈ। ਦੋਵੇਂ ਤਾਰੀਖ਼ਾਂ ਜਾਂਚੋ।',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'ਮਾਰਕੀਟ-ਲਿੰਕਡ ਡਿਬੈਂਚਰ ਦਾ ਲਾਭ ਹਮੇਸ਼ਾ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਹੁੰਦਾ ਹੈ (ਧਾਰਾ 76)।',
    'A short-term gain is added to your income and taxed at your slab rates.':
        "ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ ਤੁਹਾਡੀ ਆਮਦਨ ਵਿੱਚ ਜੁੜਦਾ ਹੈ ਅਤੇ ਤੁਹਾਡੀਆਂ ਸਲੈਬ ਦਰਾਂ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।",
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        "ਜ਼ੀਰੋ-ਕੂਪਨ ਬਾਂਡ 'ਤੇ ਵਿਆਜ ਨਹੀਂ ਮਿਲਦਾ: ਮਿਆਦ ਪੂਰੀ ਹੋਣ 'ਤੇ ਮਿਲਿਆ ਪੂਰਾ ਫ਼ਰਕ ਪੂੰਜੀ ਲਾਭ ਹੈ। ਸਿਰਫ਼ ਕੇਂਦਰ ਸਰਕਾਰ ਵੱਲੋਂ ਅਧਿਸੂਚਿਤ ਬਾਂਡ ਹੀ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ (ਧਾਰਾ 2(112))।",
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        "ਇਹ ਪੰਨਾ ਧਾਰਾ 76 ਨੂੰ ਗ਼ੈਰ-ਸੂਚੀਬੱਧ ਜ਼ੀਰੋ-ਕੂਪਨ ਬਾਂਡ 'ਤੇ ਵੀ ਲਾਗੂ ਮੰਨਦਾ ਹੈ। ਟੈਕਸ ਸਲਾਹਕਾਰ ਨੂੰ ਪੁੱਛੋ।",
    'No gain and no loss':
        'ਨਾ ਲਾਭ, ਨਾ ਘਾਟਾ',
    'Long-term loss':
        'ਲੰਮੇ ਸਮੇਂ ਦਾ ਘਾਟਾ',
    'Short-term loss':
        'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਘਾਟਾ',
    'Gain':
        'ਲਾਭ',
    'Loss':
        'ਘਾਟਾ',
    'Tax on the gain, new regime':
        "ਲਾਭ 'ਤੇ ਟੈਕਸ, ਨਵੀਂ ਪ੍ਰਣਾਲੀ",
    'Tax on the gain, old regime':
        "ਲਾਭ 'ਤੇ ਟੈਕਸ, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ",
    'Tax on the interest, new regime':
        "ਵਿਆਜ 'ਤੇ ਟੈਕਸ, ਨਵੀਂ ਪ੍ਰਣਾਲੀ",
    'Tax on the interest, old regime':
        "ਵਿਆਜ 'ਤੇ ਟੈਕਸ, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ",
    'TDS on the interest':
        "ਵਿਆਜ 'ਤੇ TDS",
    'On the gain':
        "ਲਾਭ 'ਤੇ",
    'On the interest':
        "ਵਿਆਜ 'ਤੇ",
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'ਇਹ ਕੈਲਕੁਲੇਟਰ $1 ਤੋਂ ਹੋਈ ਵਿਕਰੀ ਲਈ ਹੈ, ਜਦੋਂ ਮੌਜੂਦਾ ਨਿਯਮ ਸ਼ੁਰੂ ਹੋਏ।'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'ਇਹ ਕੈਲਕੁਲੇਟਰ ਟੈਕਸ ਸਾਲ $1 ਦੇ ਅੰਤ ਤੱਕ ਦੀ ਵਿਕਰੀ ਲਈ ਹੈ।'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 ਤੋਂ ਵੇਚਿਆ ਜਾਂ ਰਿਡੀਮ ਕੀਤਾ ਗ਼ੈਰ-ਸੂਚੀਬੱਧ ਬਾਂਡ ਜਾਂ ਡਿਬੈਂਚਰ ਹਮੇਸ਼ਾ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਹੁੰਦਾ ਹੈ (ਧਾਰਾ 76)।'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਰੱਖਿਆ, ਇਸ ਲਈ ਲੰਮੇ ਸਮੇਂ ਦਾ (ਧਾਰਾ 2(101))।'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 ਮਹੀਨੇ ਜਾਂ ਘੱਟ ਰੱਖਿਆ, ਇਸ ਲਈ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ (ਧਾਰਾ 2(101))।'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     "ਬਾਂਡ ਜਾਂ ਡਿਬੈਂਚਰ ਦੇ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ 'ਤੇ ਇੰਡੈਕਸੇਸ਼ਨ ਨਹੀਂ ਮਿਲਦਾ; ਉਸ 'ਤੇ $1 ਟੈਕਸ ਲੱਗਦਾ ਹੈ (ਧਾਰਾ 197)।"),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਘਾਟਾ ਕਿਸੇ ਵੀ ਪੂੰਜੀ ਲਾਭ ਵਿੱਚੋਂ ਘਟਾਇਆ ਜਾ ਸਕਦਾ ਹੈ, ਲੰਮੇ ਸਮੇਂ ਦਾ ਘਾਟਾ ਸਿਰਫ਼ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ਵਿੱਚੋਂ। ਬਾਕੀ $1 ਟੈਕਸ ਸਾਲਾਂ ਤੱਕ ਅੱਗੇ ਲਿਜਾਇਆ ਜਾ ਸਕਦਾ ਹੈ (ਧਾਰਾ 108 ਅਤੇ 111)।'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'ਇੱਕ ਦੇਣ ਵਾਲੇ ਤੋਂ ਸਾਲ ਵਿੱਚ ਵਿਆਜ $2 ਤੋਂ ਵੱਧ ਹੋਵੇ ਤਾਂ $1 TDS ਕੱਟਿਆ ਜਾਂਦਾ ਹੈ (ਧਾਰਾ 393(1)), PAN ਤੋਂ ਬਿਨਾਂ $3। ਇਹ ਤੁਹਾਡੇ ਟੈਕਸ ਦਾ ਹਿੱਸਾ ਹੈ, ਵਾਧੂ ਨਹੀਂ: ਰਿਟਰਨ ਵਿੱਚ ਕਲੇਮ ਕਰੋ।'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'ਲੰਮੇ ਸਮੇਂ ਦਾ ਲਾਭ: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'ਲੰਮੇ ਸਮੇਂ ਦਾ ਘਾਟਾ: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਘਾਟਾ: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਟੈਕਸ ਸਾਲਾਂ ਲਈ ਇਹੀ ਨਿਯਮ ਆਮਦਨ ਕਰ ਐਕਟ, $2 ਵਿੱਚ ਸਨ।'),
]
