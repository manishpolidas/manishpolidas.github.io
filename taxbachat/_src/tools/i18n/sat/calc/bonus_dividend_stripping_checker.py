"""Santali page sat/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='ᱵᱚᱱᱟᱥ ᱟᱨ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱴᱨᱤᱯᱤᱝ ᱧᱮᱞ ᱪᱤᱱᱦᱟᱹᱣ',
    title='ᱵᱚᱱᱟᱥ ᱟᱨ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱴᱨᱤᱯᱤᱝ: ᱟᱢᱟᱜ ᱞᱚᱥ ᱵᱟᱝ ᱞᱮᱠᱷᱟ ᱦᱩᱭᱩᱜᱼᱟ ᱥᱮ? (ᱫᱷᱟᱨᱟ 175), ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ' + " | " + C.SITE_NAME,
    desc='ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱞᱟᱦᱟ ᱨᱮ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱠᱤᱨᱤᱧ ᱠᱟᱛᱮ ᱞᱚᱥ ᱨᱮ ᱟᱠᱷᱨᱤᱧ ᱠᱮᱜᱼᱟᱢ? ᱫᱷᱟᱨᱟ 175 ᱞᱚᱥ ᱵᱟᱹᱜᱤᱭᱟ ᱥᱮ ᱵᱟᱝ ᱟᱨ ᱵᱚᱱᱟᱥ ᱭᱩᱱᱤᱴ ᱫᱚ ᱛᱤᱱᱟᱹᱜ ᱫᱟᱢ ᱧᱟᱢᱟ ᱧᱮᱞ ᱢᱮ᱾',
    blurb='ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱞᱟᱦᱟ ᱨᱮ ᱠᱤᱨᱤᱧ, ᱞᱚᱥ ᱨᱮ ᱟᱠᱷᱨᱤᱧ? ᱞᱚᱥ ᱞᱮᱠᱷᱟ ᱦᱩᱭᱩᱜᱼᱟ ᱥᱮ ᱵᱟᱝ ᱟᱨ ᱵᱚᱱᱟᱥ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱫᱟᱢ ᱧᱮᱞ ᱢᱮ᱾',
    h1='ᱵᱚᱱᱟᱥ ᱟᱨ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱴᱨᱤᱯᱤᱝ ᱧᱮᱞ ᱪᱤᱱᱦᱟᱹᱣ',
    lede='ᱥᱮᱨᱢᱟ ᱪᱟᱵᱟ ᱞᱟᱦᱟ ᱨᱮ ᱞᱚᱥ ᱵᱩᱠ ᱮᱢ ᱠᱟᱹᱢᱤ ᱮᱫᱟ ᱥᱮ? ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱞᱟᱦᱟ ᱨᱮ ᱠᱤᱨᱤᱧ ᱟᱨ ᱚᱱᱟ ᱛᱟᱭᱚᱢ ᱞᱚᱜᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱞᱚᱥ ᱵᱟᱝ ᱞᱮᱠᱷᱟ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱴᱟᱠᱟ ᱚᱞ ᱢᱮ ᱟᱨ ᱧᱮᱞ ᱢᱮ ᱫᱷᱟᱨᱟ 175 ᱞᱟᱹᱜᱩᱜᱼᱟ ᱥᱮ ᱵᱟᱝ, ᱞᱚᱥ ᱨᱮᱭᱟᱜ ᱛᱤᱱᱟᱹᱜ ᱦᱟᱹᱴᱤᱧ ᱵᱟᱝ ᱞᱮᱠᱷᱟ ᱦᱩᱭᱩᱜᱼᱟ, ᱛᱤᱱᱟᱹᱜ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ, ᱟᱨ ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱛᱤᱱᱟᱹᱜ ᱫᱟᱢ ᱧᱟᱢᱟ᱾',
    small='ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, 2025 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 175(8) ᱠᱷᱚᱱ (10) ᱦᱟᱹᱵᱤᱡ ᱞᱮᱠᱟᱛᱮ, ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27 ᱥᱮ ᱚᱱᱟ ᱛᱟᱭᱚᱢ ᱨᱮᱭᱟᱜ ᱟᱠᱷᱨᱤᱧ ᱞᱟᱹᱜᱤᱫ᱾ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ ᱟᱢ ᱞᱟᱹᱜᱤᱫ ᱴᱮᱠᱥ ᱪᱷᱩᱴ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ ᱥᱮ ᱵᱟᱝ, ᱱᱚᱣᱟ ᱫᱚ ᱟᱢᱟᱜ ᱛᱮᱞᱟ ᱠᱟᱱᱟ; ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱚᱱᱟ ᱵᱟᱝ ᱧᱮᱞ ᱪᱤᱱᱦᱟᱹᱣᱟ᱾' + " " + SHORT,
    secs=[
        ('ᱦᱤᱥᱟᱹᱵ ᱪᱮᱫ ᱞᱮᱠᱟ ᱦᱩᱭᱩᱜᱼᱟ', [
            'ᱠᱤᱨᱤᱧ ᱚᱠᱛᱚ: ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ {P} ᱪᱟᱸᱫᱚ ᱞᱟᱦᱟ ᱠᱷᱚᱱ ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱹᱵᱤᱡ᱾ ᱟᱠᱷᱨᱤᱧ ᱚᱠᱛᱚ: ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ, ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ ᱨᱮ ᱥᱮᱭᱟᱨ ᱟᱨ ᱮᱴᱟᱜ ᱥᱤᱠᱭᱩᱨᱤᱴᱤ ᱞᱟᱹᱜᱤᱫ {S} ᱪᱟᱸᱫᱚ, ᱭᱩᱱᱤᱴ ᱞᱟᱹᱜᱤᱫ {U} ᱪᱟᱸᱫᱚ, ᱟᱨ ᱵᱚᱱᱟᱥ ᱨᱮ {B} ᱪᱟᱸᱫᱚ ᱦᱟᱹᱵᱤᱡ᱾ ᱡᱟᱦᱟᱱ ᱚᱠᱛᱚ ᱵᱟᱦᱨᱮ ᱫᱚ ᱱᱤᱭᱚᱢ ᱵᱟᱝ ᱞᱟᱹᱜᱩᱜᱼᱟ ᱟᱨ ᱟᱢᱟᱜ ᱞᱚᱥ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ᱾'.format(**_F),
            'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ: ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, 2025 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 175(8) ᱫᱚ ᱞᱚᱥ ᱮᱥᱮᱫ ᱵᱟᱹᱜᱤᱭᱟ ᱡᱩᱫᱤ ᱚᱱᱟ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ ᱟᱢ ᱞᱟᱹᱜᱤᱫ ᱴᱮᱠᱥ ᱪᱷᱩᱴ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ, ᱟᱨ ᱚᱱᱟ ᱴᱟᱠᱟ ᱦᱟᱹᱵᱤᱡ ᱜᱮ᱾ ᱵᱟᱹᱠᱤ ᱞᱚᱥ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ᱾',
            'ᱵᱚᱱᱟᱥ: ᱟᱠᱷᱨᱤᱧ ᱢᱟᱦᱟᱸ ᱟᱢ ᱴᱷᱮᱱ ᱛᱤᱱᱟᱹᱜ ᱜᱟᱱ ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ ᱫᱷᱟᱨᱟ 175(9) ᱡᱚᱛᱚ ᱞᱚᱥ ᱵᱟᱹᱜᱤᱭᱟ᱾ ᱫᱷᱟᱨᱟ 175(10) ᱱᱚᱣᱟ ᱞᱚᱥ ᱚᱱᱟ ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱫᱟᱢ ᱵᱮᱱᱟᱣᱟ, ᱚᱱᱟᱛᱮ ᱩᱱᱠᱩ ᱟᱠᱷᱨᱤᱧ ᱚᱠᱛᱮ ᱱᱚᱣᱟ ᱨᱩᱣᱟᱹᱲ ᱦᱤᱡᱩᱜᱼᱟ᱾',
        ]),
        ('ᱱᱚᱣᱟ ᱧᱮᱞ ᱢᱮ', [
            'ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱥᱮ ᱡᱟᱦᱟᱱ ᱚᱠᱛᱚ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱦᱟᱸ ᱠᱤᱨᱤᱧ ᱥᱮ ᱟᱠᱷᱨᱤᱧ ᱫᱚ ᱱᱚᱸᱰᱮ ᱚᱠᱛᱚ ᱵᱷᱤᱛᱨᱤ ᱨᱮ ᱞᱮᱠᱷᱟ ᱟᱠᱟᱱᱟ; ᱢᱟᱦᱟᱸ ᱪᱮᱫ ᱞᱮᱠᱟ ᱞᱮᱠᱷᱟ ᱦᱩᱭᱩᱜ ᱟᱹᱭᱤᱱ ᱵᱟᱝ ᱢᱮᱱᱟᱜᱼᱟ, ᱚᱱᱟᱛᱮ ᱢᱤᱫ ᱢᱟᱦᱟᱸ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ ᱥᱚᱱᱫᱮᱦ ᱚᱪᱚᱜᱼᱟ᱾ ᱫᱟᱢ ᱡᱚᱛᱚ ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱨᱮ ᱥᱚᱢᱟᱱ ᱦᱟᱹᱴᱤᱧ ᱟᱠᱟᱱᱟ᱾',
            'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱟᱨ ᱢᱤᱭᱩᱪᱩᱭᱟᱞ ᱯᱷᱟᱱᱰ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮ ᱥᱟᱫᱷᱟᱨᱚᱬ ᱛᱮ ᱟᱢ ᱛᱤ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱟ; ᱚᱱᱟ ᱚᱠᱛᱮ ᱫᱷᱟᱨᱟ 175(8) ᱵᱟᱝ ᱞᱟᱹᱜᱩᱜᱼᱟ᱾ 1 ᱮᱯᱨᱤᱞ 2026 ᱞᱟᱦᱟ ᱨᱮᱭᱟᱜ ᱟᱠᱷᱨᱤᱧ ᱞᱟᱹᱜᱤᱫ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, 1961 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 94(7) ᱟᱨ (8) ᱨᱮ ᱱᱚᱶᱟ ᱞᱮᱠᱟᱱ ᱱᱤᱭᱚᱢ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ᱾',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'ᱟᱢ ᱪᱮᱫ ᱠᱤᱨᱤᱧ ᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱠᱮᱜᱼᱟᱢ',
    'What came on the record date?':
        'ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱪᱮᱫ ᱦᱮᱡ ᱮᱱᱟ?',
    'A dividend or income':
        'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ',
    'Bonus shares or units':
        'ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ',
    'What did you buy?':
        'ᱟᱢ ᱪᱮᱫ ᱠᱤᱨᱤᱧ ᱞᱮᱜᱼᱟᱢ?',
    'Shares or other securities':
        'ᱥᱮᱭᱟᱨ ᱥᱮ ᱮᱴᱟᱜ ᱥᱤᱠᱭᱩᱨᱤᱴᱤ',
    'Units':
        'ᱭᱩᱱᱤᱴ',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'ᱭᱩᱱᱤᱴ: ᱢᱤᱭᱩᱪᱩᱭᱟᱞ ᱯᱷᱟᱱᱰ, REIT ᱥᱮ InvIT, ᱥᱮ AIF ᱨᱮᱭᱟᱜ',
    'Date you bought':
        'ᱠᱤᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ',
    'Record date':
        'ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ, ᱟᱨᱡᱟᱣ ᱥᱮ ᱵᱚᱱᱟᱥ ᱞᱟᱹᱜᱤᱫ ᱠᱚᱢᱯᱟᱱᱤ ᱥᱮ ᱯᱷᱟᱱᱰ ᱛᱮ ᱛᱷᱤᱠ ᱟᱠᱟᱱ ᱢᱟᱹᱦᱤᱛ',
    'Date you sold':
        'ᱟᱠᱷᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ',
    'Leave it blank to see what happens if you sell today.':
        'ᱠᱷᱟᱹᱞᱤ ᱵᱟᱹᱜᱤ ᱠᱷᱟᱱ ᱛᱮᱦᱮᱧ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱟᱱ ᱪᱮᱫ ᱦᱩᱭᱩᱜᱼᱟ ᱩᱫᱩᱜᱚᱜᱼᱟ᱾',
    'The amounts':
        'ᱴᱟᱠᱟ',
    'Loss on the sale':
        'ᱟᱠᱷᱨᱤᱧ ᱨᱮ ᱞᱚᱥ',
    'What you paid for the shares or units you sold, minus what you got for them':
        'ᱟᱠᱷᱨᱤᱧ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱞᱟᱹᱜᱤᱫ ᱟᱢ ᱮᱢ ᱟᱠᱟᱱ ᱴᱟᱠᱟ ᱠᱷᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱨᱮ ᱧᱟᱢ ᱴᱟᱠᱟ ᱠᱟᱴᱟᱣ ᱠᱟᱛᱮ',
    'Dividend or income received on them':
        'ᱩᱱᱠᱩ ᱨᱮ ᱧᱟᱢ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ',
    'Dividend: what was paid on the shares or units you sold':
        'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ: ᱟᱠᱷᱨᱤᱧ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱨᱮ ᱡᱟᱦᱟᱸ ᱮᱢ ᱮᱱᱟ',
    'Was that dividend or income exempt from tax for you?':
        'ᱚᱱᱟ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ ᱟᱢ ᱞᱟᱹᱜᱤᱫ ᱴᱮᱠᱥ ᱪᱷᱩᱴ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ ᱥᱮ?',
    'No, it is taxed':
        'ᱵᱟᱝ, ᱚᱱᱟ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱟ',
    'Yes, it is exempt':
        'ᱦᱮᱸ, ᱴᱮᱠᱥ ᱪᱷᱩᱴ ᱠᱟᱱᱟ',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱟᱨ ᱢᱤᱭᱩᱪᱩᱭᱟᱞ ᱯᱷᱟᱱᱰ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱥᱟᱫᱷᱟᱨᱚᱬ ᱛᱮ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮ ᱥᱮᱞᱮᱫᱚᱜᱼᱟ ᱟᱨ ᱚᱱᱟ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱟ',
    'Bonus shares or units you still hold on the sale day':
        'ᱟᱠᱷᱨᱤᱧ ᱢᱟᱦᱟᱸ ᱟᱢ ᱴᱷᱮᱱ ᱵᱟᱹᱠᱤ ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ',
    'Bonus: how many of the free ones you kept':
        'ᱵᱚᱱᱟᱥ: ᱫᱟᱢ ᱵᱟᱝ ᱮᱢ ᱠᱟᱛᱮ ᱧᱟᱢ ᱠᱚ ᱛᱮᱫ ᱛᱤᱱᱟᱹᱜ ᱫᱚᱦᱚ ᱠᱮᱜᱼᱟᱢ',
    'Enter the date you bought, the record date and the date you sold.':
        'ᱠᱤᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ, ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾',
    'Is the loss ignored?':
        'ᱞᱚᱥ ᱵᱟᱝ ᱞᱮᱠᱷᱟ ᱦᱩᱭᱩᱜᱼᱟ ᱥᱮ?',
    'Plan your tax-loss harvesting':
        'ᱴᱮᱠᱥ-ᱞᱚᱥ ᱦᱟᱨᱵᱷᱮᱥᱴᱤᱝ ᱨᱮᱭᱟᱜ ᱯᱞᱟᱱ ᱵᱮᱱᱟᱣ ᱢᱮ',
    'Tax on your dividends':
        'ᱟᱢᱟᱜ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱨᱮ ᱴᱮᱠᱥ',
    'The rules did not load. Reload the page.':
        'ᱱᱤᱭᱚᱢ ᱠᱚ ᱵᱟᱝ ᱞᱚᱰᱚᱜ ᱞᱮᱱᱟ᱾ ᱥᱟᱦᱴᱟ ᱫᱚᱦᱲᱟ ᱡᱷᱤᱡ ᱢᱮ᱾',
    'The sale date is before the date you bought.':
        'ᱟᱠᱷᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱠᱤᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱞᱟᱦᱟ ᱨᱮᱭᱟᱜ ᱠᱟᱱᱟ᱾',
    'The amount can’t be below zero.':
        'ᱴᱟᱠᱟ ᱥᱩᱱᱭᱚ ᱠᱷᱚᱱ ᱠᱚᱢ ᱵᱟᱝ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
    'Enter your loss on the sale.':
        'ᱟᱠᱷᱨᱤᱧ ᱨᱮ ᱟᱢᱟᱜ ᱞᱚᱥ ᱚᱞ ᱢᱮ᱾',
    'No sale date entered, so today’s date is used.':
        'ᱟᱠᱷᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱵᱟᱝ ᱚᱞ ᱟᱠᱟᱱᱟ, ᱚᱱᱟᱛᱮ ᱛᱮᱦᱮᱧ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱛᱟᱣ ᱟᱠᱟᱱᱟ᱾',
    'You bought after the record date, so this record date does not touch the sale.':
        'ᱟᱢ ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱛᱟᱭᱚᱢ ᱠᱤᱨᱤᱧ ᱞᱮᱜᱼᱟᱢ, ᱚᱱᱟᱛᱮ ᱱᱚᱣᱟ ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱱᱚᱣᱟ ᱟᱠᱷᱨᱤᱧ ᱨᱮ ᱵᱟᱝ ᱞᱟᱹᱜᱩᱜᱼᱟ᱾',
    'You sold before the record date.':
        'ᱟᱢ ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱞᱟᱦᱟ ᱨᱮ ᱟᱠᱷᱨᱤᱧ ᱞᱮᱜᱼᱟᱢ᱾',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ ᱨᱮ ᱟᱢ ᱛᱤ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱟ, ᱚᱱᱟᱛᱮ ᱫᱷᱟᱨᱟ 175(8) ᱵᱟᱝ ᱞᱟᱹᱜᱩᱜᱼᱟ᱾',
    'No dividend or income was received on these, so nothing is ignored.':
        'ᱱᱚᱣᱟ ᱠᱚ ᱨᱮ ᱡᱟᱦᱟᱱᱟᱜ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ ᱵᱟᱝ ᱧᱟᱢ ᱞᱮᱱᱟ, ᱚᱱᱟᱛᱮ ᱡᱟᱦᱟᱱᱟᱜ ᱵᱟᱝ ᱵᱟᱹᱜᱤᱭᱩᱜᱼᱟ᱾',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'ᱟᱢ ᱴᱷᱮᱱ ᱱᱤᱛᱚᱜ ᱡᱟᱦᱟᱱ ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱵᱟᱹᱱᱩᱜᱼᱟ, ᱚᱱᱟᱛᱮ ᱫᱷᱟᱨᱟ 175(9) ᱵᱟᱝ ᱞᱟᱹᱜᱩᱜᱼᱟ᱾',
    'Exempt dividend or income':
        'ᱴᱮᱠᱥ ᱪᱷᱩᱴ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ',
    'Dividend or income (taxed)':
        'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ (ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ)',
    'Loss ignored':
        'ᱵᱟᱹᱜᱤ ᱞᱚᱥ',
    'Loss you can still set off':
        'ᱟᱢ ᱱᱤᱛᱚᱜ ᱦᱚᱸ ᱥᱮᱴ ᱚᱯᱷ (set off) ᱫᱟᱲᱮᱭᱟᱜ ᱞᱚᱥ',
    'Cost of the bonus shares or units you hold':
        'ᱟᱢ ᱴᱷᱮᱱ ᱢᱮᱱᱟᱜ ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱫᱟᱢ',
    'Cost per bonus share or unit':
        'ᱯᱨᱚᱛᱤ ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱫᱟᱢ',
    'Buying window':
        'ᱠᱤᱨᱤᱧ ᱚᱠᱛᱚ',
    'Selling window':
        'ᱟᱠᱷᱨᱤᱧ ᱚᱠᱛᱚ',
    'Safe to sell from':
        'ᱱᱚᱣᱟ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱵᱟᱹᱧᱪᱟᱣ',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'ᱫᱷᱟᱨᱟ 175(9) ᱞᱟᱹᱜᱩᱜᱼᱟ: ᱡᱚᱛᱚ ᱞᱚᱥ ᱵᱟᱹᱜᱤᱭᱩᱜᱼᱟ ᱟᱨ ᱚᱱᱟ ᱟᱢᱟᱜ ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱫᱟᱢ ᱦᱩᱭᱩᱜᱼᱟ᱾',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'ᱫᱷᱟᱨᱟ 175(8) ᱞᱟᱹᱜᱩᱜᱼᱟ: ᱴᱮᱠᱥ ᱪᱷᱩᱴ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱴᱟᱠᱟ ᱦᱟᱹᱵᱤᱡ ᱞᱚᱥ ᱵᱟᱹᱜᱤᱭᱩᱜᱼᱟ᱾',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'ᱞᱚᱥ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱪᱷᱩᱴ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱥᱮ ᱟᱨᱡᱟᱣ ᱦᱟᱹᱵᱤᱡ ᱦᱟᱹᱴᱤᱧ ᱜᱮ ᱵᱟᱹᱜᱤᱭᱩᱜᱼᱟ; ᱵᱟᱹᱠᱤ ᱫᱚ ᱯᱩᱧᱡᱤ ᱞᱚᱥ ᱞᱮᱠᱟᱛᱮ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ᱾',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱟᱠᱷᱨᱤᱧ ᱚᱠᱛᱮ ᱱᱚᱣᱟ ᱫᱟᱢ ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ ᱠᱷᱚᱱ ᱠᱟᱴᱟᱣᱚᱜᱼᱟ, ᱚᱱᱟᱛᱮ ᱵᱟᱹᱜᱤ ᱞᱚᱥ ᱚᱱᱟ ᱚᱠᱛᱮ ᱨᱩᱣᱟᱹᱲ ᱦᱤᱡᱩᱜᱼᱟ᱾',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'ᱫᱟᱢ ᱵᱚᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱭᱩᱱᱤᱴ ᱨᱮ ᱪᱮᱫ ᱞᱮᱠᱟ ᱦᱟᱹᱴᱤᱧ ᱦᱩᱭᱩᱜ ᱟᱹᱭᱤᱱ ᱵᱟᱝ ᱢᱮᱱᱟᱜᱼᱟ; ᱱᱚᱸᱰᱮ ᱥᱚᱢᱟᱱ ᱦᱟᱹᱴᱤᱧ ᱟᱠᱟᱱᱟ᱾',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'ᱨᱮᱠᱚᱨᱰ ᱢᱟᱹᱦᱤᱛ ᱨᱮ, ᱥᱮ ᱡᱟᱦᱟᱱ ᱚᱠᱛᱚ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱦᱟᱸ ᱠᱤᱨᱤᱧ ᱥᱮ ᱟᱠᱷᱨᱤᱧ ᱫᱚ ᱱᱚᱸᱰᱮ ᱚᱠᱛᱚ ᱵᱷᱤᱛᱨᱤ ᱨᱮ ᱞᱮᱠᱷᱟ ᱟᱠᱟᱱᱟ; ᱢᱟᱦᱟᱸ ᱪᱮᱫ ᱞᱮᱠᱟ ᱞᱮᱠᱷᱟ ᱦᱩᱭᱩᱜ ᱟᱹᱭᱤᱱ ᱵᱟᱝ ᱢᱮᱱᱟᱜᱼᱟ᱾',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 ᱨᱮ ᱠᱤᱨᱤᱧ, ᱠᱤᱨᱤᱧ ᱚᱠᱛᱚ ᱞᱟᱦᱟ ᱨᱮ, ᱡᱟᱦᱟᱸ $2 ᱨᱮ ᱮᱛᱦᱚᱵᱚᱜᱼᱟ᱾'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 ᱨᱮ ᱟᱠᱷᱨᱤᱧ, ᱟᱠᱷᱨᱤᱧ ᱚᱠᱛᱚ ᱛᱟᱭᱚᱢ ᱨᱮ, ᱡᱟᱦᱟᱸ $2 ᱨᱮ ᱪᱟᱵᱟᱜᱼᱟ᱾'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'ᱟᱢᱟᱜ ᱞᱚᱥ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'ᱵᱟᱹᱜᱤ ᱞᱚᱥ: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $1 ᱨᱮ ᱱᱚᱣᱟ ᱞᱚᱥ ᱵᱩᱠ ᱠᱟᱛᱮ ᱵᱟᱝ ᱦᱚᱨᱚᱜᱼᱟ: ᱱᱚᱣᱟ ᱵᱟᱹᱜᱤᱭᱩᱜᱼᱟ᱾ $2 ᱠᱷᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱫᱚ ᱱᱤᱭᱚᱢ ᱵᱟᱦᱨᱮ, ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $3 ᱨᱮ᱾'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 ᱠᱷᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱫᱚ ᱱᱤᱭᱚᱢ ᱵᱟᱦᱨᱮ ᱟᱨ ᱛᱚᱵᱮ ᱦᱚᱸ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $2 ᱨᱮ ᱜᱮ ᱫᱟᱹᱲᱮᱭᱟᱜᱼᱟ᱾'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 ᱞᱟᱦᱟ ᱨᱮᱭᱟᱜ ᱟᱠᱷᱨᱤᱧ ᱞᱟᱹᱜᱤᱫ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, $2 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 94(7) ᱟᱨ (8) ᱨᱮ ᱱᱚᱶᱟ ᱞᱮᱠᱟᱱ ᱱᱤᱭᱚᱢ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ᱾'),
    (r"^" + D + r" to " + D + r"$",
     '$1 ᱠᱷᱚᱱ $2 ᱦᱟᱹᱵᱤᱡ'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'ᱠᱤᱨᱤᱧ ᱚᱠᱛᱚ: $1 ᱠᱷᱚᱱ $2 ᱦᱟᱹᱵᱤᱡ'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'ᱟᱠᱷᱨᱤᱧ ᱚᱠᱛᱚ: $1 ᱠᱷᱚᱱ $2 ᱦᱟᱹᱵᱤᱡ'),
    (r"^Safe to sell from: " + D + r"$",
     'ᱱᱚᱣᱟ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱵᱟᱹᱧᱪᱟᱣ: $1'),
]
