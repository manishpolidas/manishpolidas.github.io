"""Santali page sat/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='ᱵᱚᱱᱰ ᱟᱨ ᱰᱤᱵᱮᱧᱪᱟᱨ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    title='ᱵᱚᱱᱰ ᱟᱨ ᱰᱤᱵᱮᱧᱪᱟᱨ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ: ᱞᱤᱥᱴᱮᱰ, ᱟᱱ-ᱞᱤᱥᱴᱮᱰ, ᱢᱟᱨᱠᱮᱴ-ᱞᱤᱝᱠᱰ, ᱥᱟᱱᱛᱟᱲᱤ ᱛᱮ' + " | " + C.SITE_NAME,
    desc='ᱵᱚᱱᱰ, ᱰᱤᱵᱮᱧᱪᱟᱨ, ᱢᱟᱨᱠᱮᱴ-ᱞᱤᱝᱠᱰ ᱰᱤᱵᱮᱧᱪᱟᱨ ᱥᱮ ᱡᱤᱨᱳ-ᱠᱩᱯᱚᱱ ᱵᱚᱱᱰ ᱟᱠᱷᱨᱤᱧ ᱥᱮ ᱨᱤᱰᱤᱢ ᱠᱮᱜᱼᱟᱢ? ᱞᱟᱵᱷ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱥᱮ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ, ᱚᱱᱟ ᱨᱮ ᱟᱨ ᱥᱩᱫ ᱨᱮ ᱴᱮᱠᱥ ᱧᱮᱞ ᱢᱮ᱾',
    blurb='ᱞᱤᱥᱴᱮᱰ, ᱟᱱ-ᱞᱤᱥᱴᱮᱰ, ᱢᱟᱨᱠᱮᱴ-ᱞᱤᱝᱠᱰ ᱥᱮ ᱡᱤᱨᱳ-ᱠᱩᱯᱚᱱ: ᱦᱩᱰᱤᱧ ᱥᱮ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ, ᱞᱟᱵᱷ ᱟᱨ ᱥᱩᱫ ᱨᱮ ᱴᱮᱠᱥ, ᱟᱨ TDS᱾',
    h1='ᱵᱚᱱᱰ ᱟᱨ ᱰᱤᱵᱮᱧᱪᱟᱨ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    lede='ᱟᱢ ᱴᱷᱮᱱ ᱪᱮᱫ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ ᱵᱟᱪᱷᱟᱣ ᱢᱮ, ᱛᱤᱱᱟᱹᱜ ᱮᱢᱠᱮᱫᱟ, ᱛᱤᱱᱟᱹᱜ ᱧᱟᱢᱠᱮᱫᱟ, ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱚᱞ ᱢᱮ᱾ ᱞᱟᱵᱷ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱥᱮ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ, ᱡᱚᱛᱚ ᱨᱤᱡᱤᱢ ᱨᱮ ᱚᱱᱟ ᱨᱮ ᱟᱨ ᱥᱩᱫ ᱨᱮ ᱴᱮᱠᱥ, ᱟᱨ ᱥᱩᱫ ᱨᱮ TDS ᱧᱮᱞ ᱢᱮ᱾',
    small='ᱵᱤᱱᱤᱭᱚᱜ ᱞᱮᱠᱟᱛᱮ ᱵᱚᱱᱰ ᱫᱚᱦᱚᱭᱤᱡ ᱛᱟᱦᱮᱸᱱᱤᱡ ᱦᱚᱲ ᱞᱟᱹᱜᱤᱫ, {CD} ᱡᱩᱞᱟᱭ {CY} ᱠᱷᱚᱱ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ {TY} ᱢᱩᱪᱟᱹᱫ ᱦᱟᱹᱵᱤᱡ ᱟᱠᱷᱨᱤᱧ ᱨᱮ᱾ ᱴᱮᱠᱥ ᱫᱚ ᱞᱟᱵᱷ ᱥᱟᱶ ᱟᱨ ᱵᱟᱹᱦᱤ, ᱛᱟᱭᱚᱢ ᱥᱩᱫ ᱥᱮᱞᱮᱫ ᱛᱮ, ᱥᱮᱨᱢᱟ ᱨᱮ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ ᱠᱟᱱᱟ, ᱨᱤᱵᱮᱴ, ᱥᱚᱨᱪᱟᱨᱡ ᱟᱨ ᱥᱮᱥ ᱥᱟᱶ᱾'.format(**_F) + " " + SHORT,
    secs=[
        ('ᱦᱤᱥᱟᱹᱵ ᱪᱮᱫ ᱞᱮᱠᱟ', [
            'ᱞᱟᱵᱷ = ᱡᱟᱦᱟᱸ ᱧᱟᱢᱠᱮᱫᱟ, ᱚᱱᱟ ᱠᱷᱚᱱ ᱮᱢ ᱟᱠᱟᱱ ᱜᱚᱱᱚᱝ ᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ ᱠᱟᱹᱴᱤᱡ ᱠᱟᱛᱮ, ᱤᱱᱰᱮᱠᱥᱮᱥᱚᱱ ᱵᱟᱹᱦᱤ (ᱫᱷᱟᱨᱟ 72)᱾ ᱞᱤᱥᱴᱮᱰ ᱵᱚᱱᱰ ᱥᱮ ᱰᱤᱵᱮᱧᱪᱟᱨ, ᱥᱮ ᱡᱤᱨᱳ-ᱠᱩᱯᱚᱱ ᱵᱚᱱᱰ, {M} ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱫᱚᱦᱚ ᱞᱮᱱᱠᱷᱟᱱ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ (ᱫᱷᱟᱨᱟ 2(101)) ᱟᱨ ᱚᱱᱟ ᱨᱮ {R} ᱴᱮᱠᱥ (ᱫᱷᱟᱨᱟ 197)᱾'.format(**_F),
            'ᱢᱟᱨᱠᱮᱴ-ᱞᱤᱝᱠᱰ ᱰᱤᱵᱮᱧᱪᱟᱨ, ᱟᱨ {CD} ᱡᱩᱞᱟᱭ {CY} ᱠᱷᱚᱱ ᱟᱠᱷᱨᱤᱧ, ᱨᱤᱰᱤᱢ ᱥᱮ ᱢᱤᱭᱟᱫ ᱯᱩᱨᱟᱹᱣ ᱟᱱ-ᱞᱤᱥᱴᱮᱰ ᱵᱚᱱᱰ ᱥᱮ ᱰᱤᱵᱮᱧᱪᱟᱨ, ᱡᱟᱣᱜᱮ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ (ᱫᱷᱟᱨᱟ 76)᱾ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮ ᱥᱮᱞᱮᱫᱚᱜᱼᱟ ᱟᱨ ᱥᱞᱟᱵ ᱨᱮᱴ ᱛᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱟ᱾'.format(**_F),
            'ᱥᱩᱫ ᱨᱮ ᱡᱟᱦᱟᱸ ᱥᱮᱨᱢᱟ ᱧᱟᱢᱚᱜ ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱜᱮ ᱥᱞᱟᱵ ᱨᱮᱴ ᱛᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱟ᱾ ᱥᱮᱨᱢᱟ ᱨᱮ {X} ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱦᱩᱭ ᱞᱮᱱᱠᱷᱟᱱ ᱮᱢᱚᱜᱤᱡ {T} TDS ᱠᱟᱴᱟᱣᱟᱭ (ᱫᱷᱟᱨᱟ 393(1)), PAN ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ {N}; ᱱᱚᱣᱟ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱨᱮ ᱜᱮ ᱞᱮᱠᱷᱟᱜᱼᱟ᱾'.format(**_F),
        ]),
        ('ᱱᱚᱣᱟ ᱧᱮᱞ ᱢᱮ', [
            'ᱱᱚᱸᱰᱮ ᱡᱤᱨᱳ-ᱠᱩᱯᱚᱱ ᱵᱚᱱᱰ ᱫᱚ ᱥᱮᱱᱴᱨᱟᱞ ᱥᱚᱨᱠᱟᱨ ᱥᱩᱪᱤᱛ ᱟᱠᱟᱫ ᱵᱚᱱᱰ ᱠᱟᱱᱟ (ᱫᱷᱟᱨᱟ 2(112))᱾ ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱫᱷᱟᱨᱟ 76 ᱫᱚ ᱟᱱ-ᱞᱤᱥᱴᱮᱰ ᱡᱤᱨᱳ-ᱠᱩᱯᱚᱱ ᱵᱚᱱᱰ ᱨᱮᱦᱚᱸ ᱞᱟᱹᱜᱩ ᱢᱮᱱᱟᱜᱼᱟ ᱢᱮᱱᱛᱮ ᱯᱟᱲᱦᱟᱣᱟ; ᱴᱮᱠᱥ ᱵᱤᱥᱮᱥᱚᱜ ᱵᱟᱰᱟᱭᱤᱡ ᱠᱩᱞᱤ ᱢᱮ᱾',
            'ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ ᱵᱚᱱᱰ ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱪᱷᱩᱴ ᱨᱮ ᱢᱮᱱᱟᱜᱼᱟ: ᱥᱩᱫ ᱠᱷᱟᱹᱞᱤ ᱵᱟᱹᱜᱤ ᱢᱮ᱾ ᱵᱟᱨ ᱠᱩᱯᱚᱱ ᱢᱟᱹᱦᱤᱛ ᱛᱟᱞᱟ ᱨᱮ ᱟᱠᱷᱨᱤᱧ ᱞᱤᱥᱴᱮᱰ ᱵᱚᱱᱰ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ ᱠᱚᱱᱴᱨᱮᱠᱴ ᱱᱚᱴ ᱞᱮᱠᱟᱛᱮ ᱚᱞ ᱢᱮ; ᱜᱚᱱᱚᱝ ᱨᱮ ᱢᱮᱱᱟᱜ ᱥᱩᱫ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱦᱤᱥᱟᱹᱵ ᱱᱚᱸᱰᱮ ᱵᱟᱹᱱᱩᱜᱼᱟ᱾',
            'ᱞᱚᱥ ᱫᱚ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱟᱵᱷ ᱠᱷᱚᱱ ᱠᱟᱹᱴᱤᱡ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ (ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ ᱫᱚ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ ᱠᱷᱚᱱ ᱜᱮ) ᱟᱨ {Y} ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱦᱟᱹᱵᱤᱡ ᱢᱟᱲᱟᱝ ᱤᱫᱤ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ {TY} ᱞᱟᱦᱟ ᱨᱮᱭᱟᱜ ᱟᱠᱷᱨᱤᱧ ᱞᱟᱹᱜᱤᱫ ᱱᱚᱣᱟ ᱜᱮ ᱱᱤᱭᱚᱢ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, 1961 ᱨᱮ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ᱾'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'ᱵᱚᱱᱰ ᱥᱮ ᱰᱤᱵᱮᱧᱪᱟᱨ',
    'What you held':
        'ᱟᱢ ᱴᱷᱮᱱ ᱪᱮᱫ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ',
    'Listed bond or debenture':
        'ᱞᱤᱥᱴᱮᱰ ᱵᱚᱱᱰ ᱥᱮ ᱰᱤᱵᱮᱧᱪᱟᱨ',
    'Unlisted bond or debenture':
        'ᱟᱱ-ᱞᱤᱥᱴᱮᱰ ᱵᱚᱱᱰ ᱥᱮ ᱰᱤᱵᱮᱧᱪᱟᱨ',
    'Market-linked debenture':
        'ᱢᱟᱨᱠᱮᱴ-ᱞᱤᱝᱠᱰ ᱰᱤᱵᱮᱧᱪᱟᱨ',
    'Zero-coupon bond, listed':
        'ᱡᱤᱨᱳ-ᱠᱩᱯᱚᱱ ᱵᱚᱱᱰ, ᱞᱤᱥᱴᱮᱰ',
    'Zero-coupon bond, not listed':
        'ᱡᱤᱨᱳ-ᱠᱩᱯᱚᱱ ᱵᱚᱱᱰ, ᱞᱤᱥᱴᱮᱰ ᱵᱟᱝ',
    'Date you bought it':
        'ᱠᱤᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ',
    'The day it was allotted to you, or the day you bought it':
        'ᱡᱟᱦᱟᱸ ᱢᱟᱦᱟᱸ ᱟᱢ ᱮᱞᱚᱴ ᱮᱢ ᱮᱱᱟ, ᱥᱮ ᱡᱟᱦᱟᱸ ᱢᱟᱦᱟᱸ ᱟᱢ ᱠᱤᱨᱤᱧ ᱠᱮᱫᱟ',
    'What you paid':
        'ᱟᱢ ᱛᱤᱱᱟᱹᱜ ᱮᱢᱠᱮᱫᱟ',
    'The price, plus brokerage when you bought':
        'ᱜᱚᱱᱚᱝ, ᱟᱨ ᱠᱤᱨᱤᱧ ᱡᱚᱠᱷᱚᱱ ᱵᱨᱳᱠᱟᱨᱮᱡ',
    'Date you sold it, or it was redeemed or matured':
        'ᱟᱠᱷᱨᱤᱧ, ᱨᱤᱰᱤᱢ ᱥᱮ ᱢᱤᱭᱟᱫ ᱯᱩᱨᱟᱹᱣ ᱢᱟᱹᱦᱤᱛ',
    'What you got':
        'ᱟᱢ ᱛᱤᱱᱟᱹᱜ ᱧᱟᱢᱠᱮᱫᱟ',
    'The sale price or the redemption amount, without the interest':
        'ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ ᱥᱮ ᱨᱤᱰᱤᱢ ᱴᱟᱠᱟ, ᱥᱩᱫ ᱵᱟᱹᱦᱤ',
    'Costs of selling':
        'ᱟᱠᱷᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ',
    'Brokerage and charges':
        'ᱵᱨᱳᱠᱟᱨᱮᱡ ᱟᱨ ᱪᱟᱨᱡ',
    'Interest you got in that tax year':
        'ᱚᱱᱟ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮ ᱧᱟᱢ ᱥᱩᱫ',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'ᱥᱮᱨᱢᱟ ᱨᱮ ᱱᱚᱣᱟ ᱵᱚᱱᱰ ᱥᱮ ᱰᱤᱵᱮᱧᱪᱟᱨ ᱨᱮ ᱧᱟᱢ ᱠᱩᱯᱚᱱ; ᱵᱟᱝ ᱧᱟᱢ ᱞᱮᱱᱠᱷᱟᱱ ᱠᱷᱟᱹᱞᱤ ᱵᱟᱹᱜᱤ ᱢᱮ',
    'Tax on your bond':
        'ᱟᱢᱟᱜ ᱵᱚᱱᱰ ᱨᱮ ᱴᱮᱠᱥ',
    'Pick what you held and enter the dates and the amounts.':
        'ᱟᱢ ᱴᱷᱮᱱ ᱪᱮᱫ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ ᱵᱟᱪᱷᱟᱣ ᱢᱮ ᱟᱨ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱴᱟᱠᱟ ᱚᱞ ᱢᱮ᱾',
    'TDS rates on interest and more':
        'ᱥᱩᱫ ᱟᱨ ᱮᱴᱟᱜ ᱯᱮᱢᱮᱱᱴ ᱨᱮ TDS ᱨᱮᱴ',
    'Short or long-term, any asset':
        'ᱦᱩᱰᱤᱧ ᱥᱮ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ, ᱡᱟᱦᱟᱱ ᱜᱮ ᱥᱚᱢᱯᱚᱛᱛᱤ ᱨᱮ',
    'Enter both dates, what you paid and what you got.':
        'ᱵᱟᱨᱭᱟ ᱢᱟᱹᱦᱤᱛ, ᱟᱢ ᱛᱤᱱᱟᱹᱜ ᱮᱢᱠᱮᱫᱟ ᱟᱨ ᱛᱤᱱᱟᱹᱜ ᱧᱟᱢᱠᱮᱫᱟ, ᱚᱞ ᱢᱮ᱾',
    'The sale date is before the purchase date. Check both dates.':
        'ᱟᱠᱷᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱠᱤᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱞᱟᱦᱟ ᱨᱮ ᱢᱮᱱᱟᱜᱼᱟ᱾ ᱵᱟᱨᱭᱟ ᱢᱟᱹᱦᱤᱛ ᱧᱮᱞ ᱢᱮ᱾',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'ᱢᱟᱨᱠᱮᱴ-ᱞᱤᱝᱠᱰ ᱰᱤᱵᱮᱧᱪᱟᱨ ᱨᱮᱭᱟᱜ ᱞᱟᱵᱷ ᱡᱟᱣᱜᱮ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ (ᱫᱷᱟᱨᱟ 76)᱾',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮ ᱥᱮᱞᱮᱫᱚᱜᱼᱟ ᱟᱨ ᱟᱢᱟᱜ ᱥᱞᱟᱵ ᱨᱮᱴ ᱛᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱟ᱾',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'ᱡᱤᱨᱳ-ᱠᱩᱯᱚᱱ ᱵᱚᱱᱰ ᱨᱮ ᱥᱩᱫ ᱵᱟᱹᱱᱩᱜᱼᱟ: ᱢᱤᱭᱟᱫ ᱯᱩᱨᱟᱹᱣ ᱡᱚᱠᱷᱚᱱ ᱧᱟᱢ ᱡᱚᱛᱚ ᱯᱷᱟᱨᱟᱠ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱟᱵᱷ ᱠᱟᱱᱟ᱾ ᱥᱮᱱᱴᱨᱟᱞ ᱥᱚᱨᱠᱟᱨ ᱥᱩᱪᱤᱛ ᱟᱠᱟᱫ ᱵᱚᱱᱰ ᱜᱮ ᱞᱮᱠᱷᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 2(112))᱾',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱫᱷᱟᱨᱟ 76 ᱫᱚ ᱟᱱ-ᱞᱤᱥᱴᱮᱰ ᱡᱤᱨᱳ-ᱠᱩᱯᱚᱱ ᱵᱚᱱᱰ ᱨᱮᱦᱚᱸ ᱞᱟᱹᱜᱩ ᱢᱮᱱᱟᱜᱼᱟ ᱢᱮᱱᱛᱮ ᱯᱟᱲᱦᱟᱣᱟ᱾ ᱴᱮᱠᱥ ᱵᱤᱥᱮᱥᱚᱜ ᱵᱟᱰᱟᱭᱤᱡ ᱠᱩᱞᱤ ᱢᱮ᱾',
    'No gain and no loss':
        'ᱞᱟᱵᱷ ᱦᱚᱸ ᱵᱟᱹᱱᱩᱜᱼᱟ, ᱞᱚᱥ ᱦᱚᱸ ᱵᱟᱹᱱᱩᱜᱼᱟ',
    'Long-term loss':
        'ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ',
    'Short-term loss':
        'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ',
    'Gain':
        'ᱞᱟᱵᱷ',
    'Loss':
        'ᱞᱚᱥ',
    'Tax on the gain, new regime':
        'ᱞᱟᱵᱷ ᱨᱮ ᱴᱮᱠᱥ, ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ',
    'Tax on the gain, old regime':
        'ᱞᱟᱵᱷ ᱨᱮ ᱴᱮᱠᱥ, ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ',
    'Tax on the interest, new regime':
        'ᱥᱩᱫ ᱨᱮ ᱴᱮᱠᱥ, ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ',
    'Tax on the interest, old regime':
        'ᱥᱩᱫ ᱨᱮ ᱴᱮᱠᱥ, ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ',
    'TDS on the interest':
        'ᱥᱩᱫ ᱨᱮ TDS',
    'On the gain':
        'ᱞᱟᱵᱷ ᱨᱮ',
    'On the interest':
        'ᱥᱩᱫ ᱨᱮ',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'ᱱᱚᱣᱟ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱫᱚ $1 ᱠᱷᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱞᱟᱹᱜᱤᱫ ᱠᱟᱱᱟ, ᱡᱚᱠᱷᱚᱱ ᱱᱤᱛᱚᱜᱟᱜ ᱱᱤᱭᱚᱢ ᱮᱛᱦᱚᱵᱮᱱᱟ᱾'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'ᱱᱚᱣᱟ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱫᱚ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $1 ᱢᱩᱪᱟᱹᱫ ᱦᱟᱹᱵᱤᱡ ᱟᱠᱷᱨᱤᱧ ᱞᱟᱹᱜᱤᱫ ᱠᱟᱱᱟ᱾'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 ᱠᱷᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱥᱮ ᱨᱤᱰᱤᱢ ᱟᱱ-ᱞᱤᱥᱴᱮᱰ ᱵᱚᱱᱰ ᱥᱮ ᱰᱤᱵᱮᱧᱪᱟᱨ ᱡᱟᱣᱜᱮ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ (ᱫᱷᱟᱨᱟ 76)᱾'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱫᱚᱦᱚ ᱞᱮᱫᱟ, ᱚᱱᱟᱛᱮ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ (ᱫᱷᱟᱨᱟ 2(101))᱾'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 ᱪᱟᱸᱫᱚ ᱥᱮ ᱠᱚᱢ ᱫᱚᱦᱚ ᱞᱮᱫᱟ, ᱚᱱᱟᱛᱮ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ (ᱫᱷᱟᱨᱟ 2(101))᱾'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'ᱵᱚᱱᱰ ᱥᱮ ᱰᱤᱵᱮᱧᱪᱟᱨ ᱨᱮᱭᱟᱜ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ ᱨᱮ ᱤᱱᱰᱮᱠᱥᱮᱥᱚᱱ ᱵᱟᱹᱱᱩᱜᱼᱟ; ᱚᱱᱟ ᱨᱮ $1 ᱴᱮᱠᱥ (ᱫᱷᱟᱨᱟ 197)᱾'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ ᱡᱟᱦᱟᱱ ᱜᱮ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱟᱵᱷ ᱠᱷᱚᱱ ᱠᱟᱹᱴᱤᱡ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ, ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ ᱫᱚ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ ᱠᱷᱚᱱ ᱜᱮ᱾ ᱵᱟᱠᱤ ᱫᱚ $1 ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱦᱟᱹᱵᱤᱡ ᱢᱟᱲᱟᱝ ᱤᱫᱤ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 108 ᱟᱨ 111)᱾'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'ᱢᱤᱫ ᱮᱢᱚᱜᱤᱡ ᱠᱷᱚᱱ ᱥᱮᱨᱢᱟ ᱨᱮ ᱥᱩᱫ $2 ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱦᱩᱭ ᱞᱮᱱᱠᱷᱟᱱ $1 TDS ᱠᱟᱴᱟᱣᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 393(1)), PAN ᱵᱟᱹᱦᱤ $3᱾ ᱱᱚᱣᱟ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱦᱟᱹᱴᱤᱧ ᱠᱟᱱᱟ, ᱵᱟᱹᱲᱛᱤ ᱫᱚ ᱵᱟᱝ: ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱫᱟᱵᱤ ᱢᱮ᱾'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ᱞᱟᱦᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱞᱟᱹᱜᱤᱫ ᱱᱚᱣᱟ ᱜᱮ ᱱᱤᱭᱚᱢ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, $2 ᱨᱮ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ᱾'),
]
