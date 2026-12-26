"""Manipuri page mni/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='ꯕꯣꯟꯗ ꯑꯃꯁꯨꯡ ꯗꯤꯕꯦꯟꯆꯔ ꯇꯦꯛꯁ ꯀꯦꯜꯀꯨꯂꯦꯇꯔ',
    title='ꯕꯣꯟꯗ ꯑꯃꯁꯨꯡ ꯗꯤꯕꯦꯟꯆꯔ ꯇꯦꯛꯁ ꯀꯦꯜꯀꯨꯂꯦꯇꯔ: ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ, ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ, ꯃꯥꯔꯀꯦꯠ-ꯂꯤꯉ꯭ꯀꯗ, ꯃꯤꯇꯩꯂꯣꯟꯗ' + " | " + C.SITE_NAME,
    desc='ꯕꯣꯟꯗ, ꯗꯤꯕꯦꯟꯆꯔ, ꯃꯥꯔꯀꯦꯠ-ꯂꯤꯉ꯭ꯀꯗ ꯗꯤꯕꯦꯟꯆꯔ ꯅꯠꯇ꯭ꯔꯒ ꯖꯤꯔꯣ-ꯀꯨꯄꯟ ꯕꯣꯟꯗ ꯌꯣꯟꯈꯤꯕꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯗꯤꯝ ꯇꯧꯈꯤꯕꯔꯥ? ꯒꯦꯟ ꯁꯣꯔꯠ-ꯇꯔꯝꯅꯤ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯡ-ꯇꯔꯝꯅꯤ, ꯃꯗꯨꯗ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠꯇ ꯇꯦꯛꯁ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    blurb='ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ, ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ, ꯃꯥꯔꯀꯦꯠ-ꯂꯤꯉ꯭ꯀꯗ ꯅꯠꯇ꯭ꯔꯒ ꯖꯤꯔꯣ-ꯀꯨꯄꯟ: ꯁꯣꯔꯠ-ꯇꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯡ-ꯇꯔꯝ, ꯒꯦꯟ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠꯇ ꯇꯦꯛꯁ, ꯑꯃꯁꯨꯡ TDS꯫',
    h1='ꯕꯣꯟꯗ ꯑꯃꯁꯨꯡ ꯗꯤꯕꯦꯟꯆꯔ ꯇꯦꯛꯁ ꯀꯦꯜꯀꯨꯂꯦꯇꯔ',
    lede='ꯅꯍꯥꯛꯀꯤ ꯀꯔꯤ ꯂꯩꯔꯝꯕꯒꯦ ꯈꯅꯕꯤꯌꯨ, ꯀꯌꯥ ꯄꯤꯈꯤꯕꯒꯦ, ꯀꯌꯥ ꯐꯪꯈꯤꯕꯒꯦ, ꯇꯥꯡ ꯑꯃꯁꯨꯡ ꯆꯍꯤꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯒꯦꯟ ꯁꯣꯔꯠ-ꯇꯔꯝꯅꯤ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯡ-ꯇꯔꯝꯅꯤ, ꯔꯦꯖꯤꯝ ꯈꯨꯗꯤꯡꯗ ꯃꯗꯨꯗ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠꯇ ꯇꯦꯛꯁ, ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠꯇ TDS ꯌꯦꯡꯕꯤꯌꯨ꯫',
    small='ꯏꯅꯚꯦꯁ꯭ꯠꯃꯦꯟꯠ ꯑꯣꯏꯅ ꯕꯣꯟꯗ ꯊꯝꯂꯤꯕ ꯃꯐꯝ ꯑꯗꯨꯗ ꯂꯩꯕ ꯃꯤꯑꯣꯏꯒꯤꯗꯃꯛ, {CD} ꯖꯨꯂꯥꯏ {CY} ꯗꯒꯤ ꯇꯦꯛꯁ ꯆꯍꯤ {TY} ꯂꯣꯏꯕ ꯐꯥꯑꯣꯕꯒꯤ ꯌꯣꯟꯕꯗ꯫ ꯇꯦꯛꯁ ꯍꯥꯌꯕꯁꯤ ꯒꯦꯟ ꯌꯥꯎꯅ ꯑꯃꯁꯨꯡ ꯌꯥꯎꯗꯅ, ꯃꯇꯨꯡꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯍꯥꯞꯆꯤꯟꯗꯨꯅ, ꯆꯍꯤꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯀꯤ ꯈꯦꯠꯅꯕꯅꯤ, ꯔꯤꯕꯦꯠ, ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯁꯦꯁ ꯌꯥꯎꯅ꯫'.format(**_F) + " " + SHORT,
    secs=[
        ('ꯃꯁꯤꯡ ꯀꯔꯝꯅ ꯊꯤꯕꯒꯦ', [
            'ꯒꯦꯟ = ꯐꯪꯈꯤꯕ ꯁꯦꯂꯗꯒꯤ ꯄꯤꯈꯤꯕ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯕꯒꯤ ꯁꯦꯜ ꯊꯥꯗꯣꯛꯇꯨꯅ, ꯏꯟꯗꯦꯛꯁꯦꯁꯟ ꯌꯥꯎꯗꯅ (ꯁꯦꯛꯁꯟ 72)꯫ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯕꯣꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯕꯦꯟꯆꯔ, ꯅꯠꯇ꯭ꯔꯒ ꯖꯤꯔꯣ-ꯀꯨꯄꯟ ꯕꯣꯟꯗ, ꯊꯥ {M} ꯍꯦꯟꯅ ꯊꯃꯂꯕꯗꯤ ꯂꯣꯡ-ꯇꯔꯝ (ꯁꯦꯛꯁꯟ 2(101)), ꯃꯗꯨꯗ {R} ꯇꯦꯛꯁ (ꯁꯦꯛꯁꯟ 197)꯫'.format(**_F),
            'ꯃꯥꯔꯀꯦꯠ-ꯂꯤꯉ꯭ꯀꯗ ꯗꯤꯕꯦꯟꯆꯔ, ꯑꯃꯁꯨꯡ {CD} ꯖꯨꯂꯥꯏ {CY} ꯗꯒꯤ ꯌꯣꯟꯈꯤꯕ, ꯔꯤꯗꯤꯝ ꯇꯧꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯃꯇꯝ ꯂꯣꯏꯈꯤꯕ ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ ꯕꯣꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯕꯦꯟꯆꯔ, ꯃꯇꯝ ꯄꯨꯝꯅꯃꯛꯇ ꯁꯣꯔꯠ-ꯇꯔꯝ (ꯁꯦꯛꯁꯟ 76)꯫ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ ꯑꯁꯤ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝꯗ ꯍꯥꯞꯆꯤꯜꯂꯤ ꯑꯃꯁꯨꯡ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯊꯥꯏ꯫'.format(**_F),
            'ꯏꯟꯇꯔꯦꯁꯠ ꯐꯪꯈꯤꯕ ꯆꯍꯤ ꯑꯗꯨꯗꯥ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯊꯥꯏ꯫ ꯆꯍꯤꯗ {X} ꯍꯦꯟꯂꯕꯗꯤ ꯄꯤꯕ ꯃꯤꯑꯣꯏꯅ {T} TDS ꯀꯀꯏ (ꯁꯦꯛꯁꯟ 393(1)), PAN ꯂꯩꯇ꯭ꯔꯕꯗꯤ {N}; ꯃꯁꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯇꯥ ꯊꯤꯏ꯫'.format(**_F),
        ]),
        ('ꯃꯁꯤ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ', [
            'ꯃꯐꯝ ꯑꯁꯤꯗ ꯖꯤꯔꯣ-ꯀꯨꯄꯟ ꯕꯣꯟꯗ ꯍꯥꯌꯕꯁꯤ ꯁꯦꯟꯠꯔꯦꯜ ꯒꯚꯔꯅꯃꯦꯟꯇꯅ ꯅꯣꯇꯤꯐꯥꯏ ꯇꯧꯈꯔꯕ ꯕꯣꯟꯗꯅꯤ (ꯁꯦꯛꯁꯟ 2(112))꯫ ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯁꯦꯛꯁꯟ 76 ꯑꯁꯤ ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ ꯖꯤꯔꯣ-ꯀꯨꯄꯟ ꯕꯣꯟꯗꯇꯁꯨ ꯆꯠꯂꯤ ꯍꯥꯌꯅ ꯄꯥꯏ; ꯇꯦꯛꯁ ꯈꯉꯕ ꯃꯤꯗ ꯍꯪꯕꯤꯌꯨ꯫',
            'ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯕꯣꯟꯗꯀꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯦꯛꯖꯦꯝꯁꯟꯗ ꯂꯩ: ꯏꯟꯇꯔꯦꯁꯠ ꯑꯗꯨ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ꯫ ꯀꯨꯄꯟ ꯇꯥꯡ ꯑꯅꯤꯒꯤ ꯃꯔꯛꯇ ꯌꯣꯟꯈꯤꯕ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯕꯣꯟꯗꯀꯤ ꯃꯃꯜ ꯀꯟꯠꯔꯥꯛꯠ ꯅꯣꯠꯇ ꯂꯩꯕꯒꯨꯝꯅ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ; ꯃꯃꯂꯗ ꯌꯥꯎꯕ ꯏꯟꯇꯔꯦꯁꯠꯀꯤ ꯇꯦꯛꯁ ꯃꯐꯝ ꯑꯁꯤꯗ ꯊꯤꯗꯦ꯫',
            'ꯃꯡꯕ ꯑꯁꯤ ꯀꯦꯄꯤꯇꯦꯜ ꯒꯦꯟꯗꯒꯤ ꯊꯥꯗꯣꯛꯄ ꯌꯥꯏ (ꯂꯣꯡ-ꯇꯔꯝ ꯃꯡꯕ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟꯗꯒꯤ ꯈꯛꯇꯗ) ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯆꯍꯤ {Y} ꯐꯥꯑꯣꯕ ꯃꯥꯡꯗ ꯄꯨꯊꯣꯛꯄ ꯌꯥꯏ꯫ ꯇꯦꯛꯁ ꯆꯍꯤ {TY} ꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯌꯣꯟꯕꯒꯤꯗꯃꯛ ꯅꯤꯌꯝ ꯑꯁꯤꯁꯤꯡ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, 1961 ꯗ ꯂꯩꯔꯝꯃꯤ꯫'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'ꯕꯣꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯕꯦꯟꯆꯔ',
    'What you held':
        'ꯅꯍꯥꯛꯀꯤ ꯀꯔꯤ ꯂꯩꯔꯝꯕꯒꯦ',
    'Listed bond or debenture':
        'ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯕꯣꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯕꯦꯟꯆꯔ',
    'Unlisted bond or debenture':
        'ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ ꯕꯣꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯕꯦꯟꯆꯔ',
    'Market-linked debenture':
        'ꯃꯥꯔꯀꯦꯠ-ꯂꯤꯉ꯭ꯀꯗ ꯗꯤꯕꯦꯟꯆꯔ',
    'Zero-coupon bond, listed':
        'ꯖꯤꯔꯣ-ꯀꯨꯄꯟ ꯕꯣꯟꯗ, ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ',
    'Zero-coupon bond, not listed':
        'ꯖꯤꯔꯣ-ꯀꯨꯄꯟ ꯕꯣꯟꯗ, ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ',
    'Date you bought it':
        'ꯂꯩꯈꯤꯕ ꯇꯥꯡ',
    'The day it was allotted to you, or the day you bought it':
        'ꯅꯍꯥꯛꯇ ꯑꯦꯂꯣꯠ ꯇꯧꯈꯤꯕ ꯅꯨꯃꯤꯠ, ꯅꯠꯇ꯭ꯔꯒ ꯅꯍꯥꯛꯅ ꯂꯩꯈꯤꯕ ꯅꯨꯃꯤꯠ',
    'What you paid':
        'ꯅꯍꯥꯛꯅ ꯀꯌꯥ ꯄꯤꯈꯤꯕꯒꯦ',
    'The price, plus brokerage when you bought':
        'ꯃꯃꯜ, ꯑꯃꯁꯨꯡ ꯂꯩꯕ ꯃꯇꯝꯒꯤ ꯕ꯭ꯔꯣꯀꯔꯦꯖ',
    'Date you sold it, or it was redeemed or matured':
        'ꯌꯣꯟꯈꯤꯕ, ꯔꯤꯗꯤꯝ ꯇꯧꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯃꯇꯝ ꯂꯣꯏꯈꯤꯕ ꯇꯥꯡ',
    'What you got':
        'ꯅꯍꯥꯛꯅ ꯀꯌꯥ ꯐꯪꯈꯤꯕꯒꯦ',
    'The sale price or the redemption amount, without the interest':
        'ꯌꯣꯟꯕꯒꯤ ꯃꯃꯜ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯗꯤꯃꯒꯤ ꯁꯦꯜ, ꯏꯟꯇꯔꯦꯁꯠ ꯌꯥꯎꯗꯅ',
    'Costs of selling':
        'ꯌꯣꯟꯕꯒꯤ ꯁꯦꯜ',
    'Brokerage and charges':
        'ꯕ꯭ꯔꯣꯀꯔꯦꯖ ꯑꯃꯁꯨꯡ ꯆꯥꯔꯖ',
    'Interest you got in that tax year':
        'ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯗꯨꯗ ꯐꯪꯈꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'ꯆꯍꯤꯗ ꯕꯣꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯕꯦꯟꯆꯔ ꯑꯁꯤꯗ ꯐꯪꯈꯤꯕ ꯀꯨꯄꯟ; ꯐꯪꯈꯤꯗꯔꯕꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ',
    'Tax on your bond':
        'ꯅꯍꯥꯛꯀꯤ ꯕꯣꯟꯗꯇ ꯇꯦꯛꯁ',
    'Pick what you held and enter the dates and the amounts.':
        'ꯅꯍꯥꯛꯀꯤ ꯀꯔꯤ ꯂꯩꯔꯝꯕꯒꯦ ꯈꯅꯕꯤꯌꯨ ꯑꯃꯁꯨꯡ ꯇꯥꯡ ꯑꯃꯁꯨꯡ ꯁꯦꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'TDS rates on interest and more':
        'ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯄꯦꯃꯦꯟꯇꯇ TDS ꯔꯦꯠ',
    'Short or long-term, any asset':
        'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯡ-ꯇꯔꯝ, ꯀꯔꯤꯒꯨꯝꯕ ꯄꯣꯠꯂꯝ ꯑꯃꯗ',
    'Enter both dates, what you paid and what you got.':
        'ꯇꯥꯡ ꯑꯅꯤꯃꯛ, ꯅꯍꯥꯛꯅ ꯀꯌꯥ ꯄꯤꯈꯤꯕꯒꯦ ꯑꯃꯁꯨꯡ ꯀꯌꯥ ꯐꯪꯈꯤꯕꯒꯦ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'The sale date is before the purchase date. Check both dates.':
        'ꯌꯣꯟꯈꯤꯕ ꯇꯥꯡ ꯑꯗꯨ ꯂꯩꯈꯤꯕ ꯇꯥꯡꯒꯤ ꯃꯃꯥꯡꯗ ꯂꯩ꯫ ꯇꯥꯡ ꯑꯅꯤꯃꯛ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'ꯃꯥꯔꯀꯦꯠ-ꯂꯤꯉ꯭ꯀꯗ ꯗꯤꯕꯦꯟꯆꯔꯒꯤ ꯒꯦꯟ ꯑꯁꯤ ꯃꯇꯝ ꯄꯨꯝꯅꯃꯛꯇ ꯁꯣꯔꯠ-ꯇꯔꯝꯅꯤ (ꯁꯦꯛꯁꯟ 76)꯫',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ ꯑꯁꯤ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝꯗ ꯍꯥꯞꯆꯤꯜꯂꯤ ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯊꯥꯏ꯫',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'ꯖꯤꯔꯣ-ꯀꯨꯄꯟ ꯕꯣꯟꯗꯇ ꯏꯟꯇꯔꯦꯁꯠ ꯂꯩꯇꯦ: ꯃꯇꯝ ꯂꯣꯏꯕ ꯃꯇꯃꯗ ꯐꯪꯕ ꯈꯦꯠꯅꯕ ꯄꯨꯝꯅꯃꯛ ꯀꯦꯄꯤꯇꯦꯜ ꯒꯦꯟꯅꯤ꯫ ꯁꯦꯟꯠꯔꯦꯜ ꯒꯚꯔꯅꯃꯦꯟꯇꯅ ꯅꯣꯇꯤꯐꯥꯏ ꯇꯧꯈꯔꯕ ꯕꯣꯟꯗ ꯈꯛꯇꯃꯛ ꯊꯤꯏ (ꯁꯦꯛꯁꯟ 2(112))꯫',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯁꯦꯛꯁꯟ 76 ꯑꯁꯤ ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ ꯖꯤꯔꯣ-ꯀꯨꯄꯟ ꯕꯣꯟꯗꯇꯁꯨ ꯆꯠꯂꯤ ꯍꯥꯌꯅ ꯄꯥꯏ꯫ ꯇꯦꯛꯁ ꯈꯉꯕ ꯃꯤꯗ ꯍꯪꯕꯤꯌꯨ꯫',
    'No gain and no loss':
        'ꯒꯦꯟꯁꯨ ꯂꯩꯇꯦ, ꯃꯡꯕꯁꯨ ꯂꯩꯇꯦ',
    'Long-term loss':
        'ꯂꯣꯡ-ꯇꯔꯝ ꯃꯡꯕ',
    'Short-term loss':
        'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯃꯡꯕ',
    'Gain':
        'ꯒꯦꯟ',
    'Loss':
        'ꯃꯡꯕ',
    'Tax on the gain, new regime':
        'ꯒꯦꯟꯗ ꯇꯦꯛꯁ, ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ',
    'Tax on the gain, old regime':
        'ꯒꯦꯟꯗ ꯇꯦꯛꯁ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ',
    'Tax on the interest, new regime':
        'ꯏꯟꯇꯔꯦꯁꯠꯇ ꯇꯦꯛꯁ, ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ',
    'Tax on the interest, old regime':
        'ꯏꯟꯇꯔꯦꯁꯠꯇ ꯇꯦꯛꯁ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ',
    'TDS on the interest':
        'ꯏꯟꯇꯔꯦꯁꯠꯇ TDS',
    'On the gain':
        'ꯒꯦꯟꯗ',
    'On the interest':
        'ꯏꯟꯇꯔꯦꯁꯠꯇ',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'ꯀꯦꯜꯀꯨꯂꯦꯇꯔ ꯑꯁꯤ $1 ꯗꯒꯤ ꯌꯣꯟꯈꯤꯕꯁꯤꯡꯒꯤꯗꯃꯛꯅꯤ, ꯍꯧꯖꯤꯛꯀꯤ ꯅꯤꯌꯃꯁꯤꯡ ꯍꯧꯈꯤꯕ ꯃꯇꯝ꯫'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'ꯀꯦꯜꯀꯨꯂꯦꯇꯔ ꯑꯁꯤ ꯇꯦꯛꯁ ꯆꯍꯤ $1 ꯂꯣꯏꯕ ꯐꯥꯑꯣꯕꯒꯤ ꯌꯣꯟꯕꯒꯤꯗꯃꯛꯅꯤ꯫'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 ꯗꯒꯤ ꯌꯣꯟꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯗꯤꯝ ꯇꯧꯈꯤꯕ ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ ꯕꯣꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯕꯦꯟꯆꯔ ꯃꯇꯝ ꯄꯨꯝꯅꯃꯛꯇ ꯁꯣꯔꯠ-ꯇꯔꯝꯅꯤ (ꯁꯦꯛꯁꯟ 76)꯫'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     'ꯊꯥ $1 ꯍꯦꯟꯅ ꯊꯃꯈꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯣꯡ-ꯇꯔꯝ (ꯁꯦꯛꯁꯟ 2(101))꯫'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     'ꯊꯥ $1 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ ꯊꯃꯈꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯁꯣꯔꯠ-ꯇꯔꯝ (ꯁꯦꯛꯁꯟ 2(101))꯫'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'ꯕꯣꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯕꯦꯟꯆꯔꯒꯤ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟꯗ ꯏꯟꯗꯦꯛꯁꯦꯁꯟ ꯂꯩꯇꯦ; ꯃꯗꯨꯗ $1 ꯇꯦꯛꯁ (ꯁꯦꯛꯁꯟ 197)꯫'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯃꯡꯕ ꯑꯁꯤ ꯀꯔꯤꯒꯨꯝꯕ ꯀꯦꯄꯤꯇꯦꯜ ꯒꯦꯟ ꯑꯃꯗꯒꯤ ꯊꯥꯗꯣꯛꯄ ꯌꯥꯏ, ꯂꯣꯡ-ꯇꯔꯝ ꯃꯡꯕ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟꯗꯒꯤ ꯈꯛꯇꯗ꯫ ꯑꯔꯦꯝꯕ ꯑꯗꯨ ꯇꯦꯛꯁ ꯆꯍꯤ $1 ꯐꯥꯑꯣꯕ ꯃꯥꯡꯗ ꯄꯨꯊꯣꯛꯄ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 108 ꯑꯃꯁꯨꯡ 111)꯫'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'ꯄꯤꯕ ꯃꯤꯑꯣꯏ ꯑꯃꯗꯒꯤ ꯆꯍꯤꯗ ꯏꯟꯇꯔꯦꯁꯠ $2 ꯍꯦꯟꯂꯕꯗꯤ $1 TDS ꯀꯀꯏ (ꯁꯦꯛꯁꯟ 393(1)), PAN ꯌꯥꯎꯗꯅ $3꯫ ꯃꯁꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯀꯤ ꯁꯔꯨꯛꯅꯤ, ꯍꯦꯟꯕ ꯅꯠꯇꯦ: ꯔꯤꯇꯔꯟꯗ ꯀ꯭ꯂꯦꯝ ꯇꯧꯕꯤꯌꯨ꯫'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'ꯂꯣꯡ-ꯇꯔꯝ ꯃꯡꯕ: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯃꯡꯕ: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯇꯦꯛꯁ ꯆꯍꯤꯁꯤꯡꯒꯤꯗꯃꯛ ꯅꯤꯌꯝ ꯑꯁꯤꯁꯤꯡ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, $2 ꯗ ꯂꯩꯔꯝꯃꯤ꯫'),
]
