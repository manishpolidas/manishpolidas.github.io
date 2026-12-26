"""Santali page sat/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT ᱟᱨ InvIT ᱯᱮᱭᱟᱣᱴ ᱨᱮ ᱴᱮᱠᱥ',
    title='REIT ᱟᱨ InvIT ᱯᱮᱭᱟᱣᱴ ᱴᱮᱠᱥ ᱦᱤᱥᱟᱹᱵ: ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ, ᱪᱷᱩᱴ ᱦᱟᱹᱴᱤᱧ ᱟᱨ ᱱᱟᱣᱟ ᱫᱟᱢ, ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ' + " | " + C.SITE_NAME,
    desc='REIT ᱥᱮ InvIT ᱯᱮᱭᱟᱣᱴ ᱥᱩᱫ, ᱰᱤᱵᱷᱤᱰᱮᱱᱰ, ᱵᱷᱟᱲᱟ ᱟᱨ ᱨᱩᱣᱟᱹᱲ ᱨᱮ ᱦᱟᱹᱴᱤᱧ ᱢᱮ: ᱡᱟᱦᱟᱸ ᱨᱮ ᱴᱮᱠᱥ, ᱡᱟᱦᱟᱸ ᱪᱷᱩᱴ, TDS ᱟᱨ ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱱᱟᱣᱟ ᱫᱟᱢ ᱧᱮᱞ ᱢᱮ᱾',
    blurb='REIT ᱥᱮ InvIT ᱯᱮᱭᱟᱣᱴ ᱦᱟᱹᱴᱤᱧ ᱢᱮ: ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱦᱟᱹᱴᱤᱧ, ᱪᱷᱩᱴ ᱦᱟᱹᱴᱤᱧ, TDS ᱟᱨ ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱱᱟᱣᱟ ᱫᱟᱢ᱾',
    h1='REIT ᱟᱨ InvIT ᱯᱮᱭᱟᱣᱴ: ᱡᱟᱦᱟᱸ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱚᱜᱼᱟ ᱟᱨ ᱡᱟᱦᱟᱸ ᱨᱮ ᱵᱟᱝ',
    lede='REIT ᱥᱮ InvIT ᱟᱢ ᱦᱟᱹᱴᱤᱧ ᱦᱟᱹᱴᱤᱧ ᱛᱮ ᱴᱟᱠᱟ ᱮᱢᱟᱢᱟ: ᱥᱩᱫ, ᱰᱤᱵᱷᱤᱰᱮᱱᱰ, ᱵᱷᱟᱲᱟ ᱟᱨ ᱨᱤᱱ ᱨᱩᱣᱟᱹᱲ᱾ ᱡᱚᱛᱚ ᱦᱟᱹᱴᱤᱧ ᱴᱨᱟᱥᱴ ᱨᱮ ᱡᱟᱦᱟᱸ ᱞᱮᱠᱟᱱ ᱛᱟᱦᱮᱸᱫ ᱠᱟᱱᱟ ᱚᱱᱟ ᱜᱮ ᱫᱚᱦᱚᱭᱟ, ᱚᱱᱟᱛᱮ ᱛᱤᱢᱤᱱ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱚᱜᱼᱟ ᱟᱨ ᱛᱤᱢᱤᱱ ᱨᱮ ᱵᱟᱝ᱾ ᱴᱨᱟᱥᱴ ᱨᱮᱭᱟᱜ ᱤᱥᱴᱮᱴᱢᱮᱱᱴ ᱠᱷᱚᱱ ᱦᱟᱹᱴᱤᱧ ᱠᱚ ᱚᱞ ᱢᱮ ᱟᱨ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱟᱨ ᱪᱷᱩᱴ ᱴᱟᱠᱟ, TDS, ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱟᱨ ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱱᱟᱣᱟ ᱫᱟᱢ ᱧᱮᱞ ᱢᱮ᱾',
    small='ᱡᱚᱛᱚ ᱦᱟᱹᱴᱤᱧ ᱴᱨᱟᱥᱴ ᱨᱮ ᱡᱟᱦᱟᱸ ᱞᱮᱠᱟᱱ ᱛᱟᱦᱮᱸᱫ ᱠᱟᱱᱟ ᱚᱱᱟ ᱜᱮ ᱫᱚᱦᱚᱭᱟ (ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, 2025, ᱫᱷᱟᱨᱟ 223(1))᱾ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱦᱟᱹᱴᱤᱧ ᱠᱚ ᱮᱴᱟᱜ ᱥᱨᱚᱛ ᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ ᱠᱟᱱᱟ, ᱟᱢᱟᱜ ᱥᱞᱟᱵ ᱨᱮᱴ ᱨᱮ; ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱫᱚ ᱱᱚᱣᱟ ᱠᱚ ᱥᱟᱶ ᱟᱨ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ ᱠᱟᱱᱟ, ᱥᱮᱥ ᱥᱟᱶ᱾ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱟᱹᱜᱤᱫ, 2026-27 ᱨᱮᱴ ᱨᱮ᱾' + " " + SHORT,
    secs=[
        ('ᱞᱮᱠᱷᱟ ᱪᱮᱛ ᱞᱮᱠᱟ ᱦᱩᱭᱩᱜᱼᱟ', [
            'ᱯᱮᱭᱟᱣᱴ ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱦᱟᱹᱴᱤᱧ ᱴᱨᱟᱥᱴ ᱨᱮ ᱡᱟᱦᱟᱸ ᱞᱮᱠᱟᱱ ᱛᱟᱦᱮᱸᱫ ᱠᱟᱱᱟ ᱚᱱᱟ ᱜᱮ ᱫᱚᱦᱚᱭᱟ (ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, 2025, ᱫᱷᱟᱨᱟ 223(1))᱾ ᱴᱨᱟᱥᱴ ᱟᱡᱟᱜ ᱯᱨᱚᱡᱮᱠᱴ ᱠᱚᱢᱯᱟᱱᱤ ᱠᱷᱚᱱ ᱧᱟᱢ ᱥᱩᱫ, REIT ᱥᱚᱡᱷᱮ ᱟᱡᱟᱜ ᱡᱟᱭᱫᱟᱫ ᱠᱷᱚᱱ ᱧᱟᱢ ᱵᱷᱟᱲᱟ, ᱟᱨ ᱫᱷᱟᱨᱟ 200 ᱨᱮᱭᱟᱜ ᱠᱟᱹᱢ ᱨᱮᱴ ᱵᱟᱪᱷᱟᱣ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱟᱢᱟᱜ ᱥᱞᱟᱵ ᱨᱮᱴ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱠᱟᱱᱟ᱾ ᱵᱟᱠᱤ ᱪᱷᱩᱴ ᱠᱟᱱᱟ (Schedule V, Sl. 5)᱾',
            'ᱨᱤᱱ ᱥᱮ ᱯᱩᱧᱡᱤ ᱨᱩᱣᱟᱹᱲ ᱮᱛᱦᱚᱵ ᱨᱮ ᱟᱨᱡᱟᱣ ᱫᱚ ᱵᱟᱝ ᱠᱟᱱᱟ: ᱚᱱᱟ ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱠᱤᱨᱤᱧ ᱫᱟᱢ ᱠᱷᱚᱱ ᱠᱟᱹᱢᱤᱭᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 72(4))᱾ ᱩᱫᱩᱜ ᱠᱷᱚᱱ ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮ ᱨᱩᱣᱟᱹᱲ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱤᱥᱩ ᱫᱟᱢ ᱯᱟᱨᱚᱢ ᱠᱷᱟᱱ, ᱪᱮᱛᱟᱱ ᱦᱟᱹᱴᱤᱧ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱠᱟᱱᱟ: ᱫᱷᱟᱨᱟ 92(2)(k) ᱨᱮᱭᱟᱜ ᱛᱮᱭ ᱟᱠᱟᱱ ᱴᱟᱠᱟ A − B − C᱾',
            'ᱴᱨᱟᱥᱴ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱨᱮᱭᱟᱜ ᱥᱩᱫ, ᱵᱷᱟᱲᱟ ᱟᱨ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱨᱮ {T}% TDS ᱠᱟᱴᱟᱣᱟ (ᱫᱷᱟᱨᱟ 393(1), Table Sl. 4(ii))᱾ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱫᱚ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱦᱟᱹᱴᱤᱧ ᱠᱚ ᱥᱟᱶ ᱟᱨ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ ᱠᱟᱱᱟ᱾'.format(**_F),
        ]),
        ('ᱱᱚᱣᱟ ᱧᱮᱞ ᱢᱮ', [
            'ᱴᱨᱟᱥᱴ ᱨᱮᱭᱟᱜ ᱤᱥᱴᱮᱴᱢᱮᱱᱴ (Form 77) ᱥᱮ ᱟᱢᱟᱜ AIS ᱨᱮᱭᱟᱜ ᱦᱟᱹᱴᱤᱧ ᱵᱮᱵᱷᱟᱨ ᱢᱮ; ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱚᱱᱟ ᱨᱮ ᱱᱤᱭᱚᱢ ᱜᱮ ᱞᱟᱜᱟᱣᱟ᱾ ᱩᱫᱩᱜ ᱠᱷᱚᱱ ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮ ᱨᱩᱣᱟᱹᱲ ᱵᱟᱝ ᱵᱟᱰᱟᱭ ᱠᱷᱟᱱ ᱴᱨᱟᱥᱴ ᱥᱮᱱ ᱠᱩᱞᱤ ᱢᱮ᱾',
            'ᱡᱟᱦᱟᱸ ᱨᱩᱣᱟᱹᱲ ᱨᱮ ᱴᱮᱠᱥ ᱵᱟᱝ ᱞᱟᱹᱜᱤᱫ ᱞᱮᱱᱟ ᱚᱱᱟ ᱟᱢᱟᱜ ᱠᱤᱨᱤᱧ ᱫᱟᱢ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱥᱩᱱᱩᱢ ᱩᱫᱩᱜᱟ; ᱵᱟᱠᱤ ᱪᱮᱫ ᱦᱩᱭᱩᱜᱼᱟ ᱱᱚᱸᱰᱮ ᱵᱟᱝ ᱴᱷᱤᱠ ᱟᱠᱟᱱᱟ᱾ ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱠᱚ ᱞᱟᱹᱜᱤᱫ; ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱟᱹᱜᱤᱫ ᱮᱴᱟᱜ ᱨᱮᱴ᱾',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱯᱮᱭᱟᱣᱴ, ᱟᱢᱟᱜ ᱡᱚᱛᱚ ᱭᱩᱱᱤᱴ ᱨᱮ',
    'Interest':
        'ᱥᱩᱫ',
    'From the trust’s statement (Form 77) or your AIS':
        'ᱴᱨᱟᱥᱴ ᱨᱮᱭᱟᱜ ᱤᱥᱴᱮᱴᱢᱮᱱᱴ (Form 77) ᱥᱮ ᱟᱢᱟᱜ AIS ᱠᱷᱚᱱ',
    'Dividend':
        'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱮᱢᱚᱜ ᱠᱚᱢᱯᱟᱱᱤ ᱫᱷᱟᱨᱟ 200 ᱨᱮᱭᱟᱜ ᱠᱟᱹᱢ ᱴᱮᱠᱥ ᱨᱮᱴ ᱵᱟᱪᱷᱟᱣ ᱟᱠᱟᱫᱟ ᱥᱮ?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱠᱟᱱᱟ ᱥᱮ ᱪᱷᱩᱴ ᱠᱟᱱᱟ, ᱱᱚᱣᱟ ᱴᱨᱟᱥᱴ ᱨᱮᱭᱟᱜ ᱤᱥᱴᱮᱴᱢᱮᱱᱴ ᱨᱮ ᱚᱞ ᱛᱟᱦᱮᱸᱱᱟ',
    'Rent':
        'ᱵᱷᱟᱲᱟ',
    'REIT only: rent from property the trust owns directly':
        'REIT ᱜᱮ: ᱴᱨᱟᱥᱴ ᱨᱮᱭᱟᱜ ᱥᱚᱡᱷᱮ ᱟᱡᱟᱜ ᱡᱟᱭᱫᱟᱫ ᱨᱮᱭᱟᱜ ᱵᱷᱟᱲᱟ',
    'Other income, exempt':
        'ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ, ᱪᱷᱩᱴ',
    'Income the trust has already paid tax on':
        'ᱚᱱᱟ ᱟᱨᱡᱟᱣ ᱡᱟᱦᱟᱸ ᱨᱮ ᱴᱨᱟᱥᱴ ᱞᱟᱦᱟ ᱨᱮ ᱜᱮ ᱴᱮᱠᱥ ᱮᱢ ᱠᱟᱫᱟ',
    'Repayment of debt or capital':
        'ᱨᱤᱱ ᱥᱮ ᱯᱩᱧᱡᱤ ᱨᱩᱣᱟᱹᱲ',
    'Also called return of capital or capital reduction':
        'ᱱᱚᱣᱟ ᱯᱩᱧᱡᱤ ᱨᱩᱣᱟᱹᱲ (return of capital) ᱥᱮ ᱯᱩᱧᱡᱤ ᱠᱟᱹᱢᱤ ᱦᱚᱸ ᱢᱮᱱᱟᱜ ᱛᱟᱭᱟ',
    'Your units':
        'ᱟᱢᱟᱜ ᱭᱩᱱᱤᱴ',
    'Number of units':
        'ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱷᱟ',
    'Issue price per unit':
        'ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱤᱥᱩ ᱫᱟᱢ',
    'The price at which the trust first issued the unit (in the offer document)':
        'ᱚᱱᱟ ᱫᱟᱢ ᱡᱟᱦᱟᱸ ᱨᱮ ᱴᱨᱟᱥᱴ ᱭᱩᱱᱤᱴ ᱯᱩᱭᱞᱩ ᱫᱷᱟᱣ ᱩᱫᱩᱜ ᱞᱮᱫᱟ (ᱚᱯᱷᱟᱨ ᱫᱚᱞᱤᱞ ᱨᱮ)',
    'Repaid per unit in earlier years':
        'ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱠᱚ ᱨᱮ ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮ ᱨᱩᱣᱟᱹᱲ',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'ᱭᱩᱱᱤᱴ ᱩᱫᱩᱜ ᱠᱷᱚᱱ ᱱᱤᱛ ᱦᱟᱹᱵᱤᱡ ᱡᱚᱛᱚ ᱭᱩᱱᱤᱴ ᱨᱮ ᱨᱤᱱ ᱥᱮ ᱯᱩᱧᱡᱤ ᱨᱩᱣᱟᱹᱲ, ᱟᱢ ᱥᱮ ᱞᱟᱦᱟ ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱚᱠ ᱠᱚ ᱛᱮ',
    'Taxed per unit in earlier years':
        'ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱠᱚ ᱨᱮ ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ ᱴᱟᱠᱟ',
    'Specified sum on each unit already taxed in an earlier year':
        'ᱡᱚᱛᱚ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱛᱮᱭ ᱟᱠᱟᱱ ᱴᱟᱠᱟ (specified sum) ᱡᱟᱦᱟᱸ ᱨᱮ ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ ᱟᱠᱟᱱᱟ',
    'Your cost per unit now':
        'ᱱᱤᱛ ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱠᱤᱨᱤᱧ ᱫᱟᱢ',
    'What you paid, less repayments already taken off it':
        'ᱟᱢ ᱡᱟᱦᱟᱸ ᱮᱢ ᱞᱮᱫᱟ, ᱞᱟᱦᱟ ᱨᱮ ᱠᱟᱹᱢᱤᱭᱟᱠᱟᱱ ᱨᱩᱣᱟᱹᱲ ᱠᱚ ᱵᱟᱹᱜᱤ ᱠᱟᱛᱮ',
    'Your other income':
        'ᱟᱢᱟᱜ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ',
    'Other income for the year, after deductions':
        'ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ, ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ',
    'Salary after the standard deduction, interest and the rest':
        'ᱥᱴᱮᱱᱰᱟᱨᱰ ᱰᱤᱰᱟᱠᱥᱚᱱ ᱛᱟᱭᱚᱢ ᱫᱚᱨᱢᱟᱦᱟ, ᱥᱩᱫ ᱟᱨ ᱮᱴᱟᱜ ᱠᱚ',
    'Your payout, part by part':
        'ᱟᱢᱟᱜ ᱯᱮᱭᱟᱣᱴ, ᱦᱟᱹᱴᱤᱧ ᱦᱟᱹᱴᱤᱧ',
    'Enter the parts of your payout from the trust’s statement.':
        'ᱴᱨᱟᱥᱴ ᱨᱮᱭᱟᱜ ᱤᱥᱴᱮᱴᱢᱮᱱᱴ ᱠᱷᱚᱱ ᱟᱢᱟᱜ ᱯᱮᱭᱟᱣᱴ ᱨᱮᱭᱟᱜ ᱦᱟᱹᱴᱤᱧ ᱠᱚ ᱚᱞ ᱢᱮ᱾',
    'Tax on dividends from companies':
        'ᱠᱚᱢᱯᱟᱱᱤ ᱠᱚᱣᱟᱜ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱨᱮ ᱴᱮᱠᱥ',
    'Short-term or long-term gain when you sell':
        'ᱟᱠᱷᱨᱤᱧ ᱚᱠᱛᱚ ᱞᱟᱵᱷ ᱠᱷᱟᱴᱚ ᱚᱠᱛᱚ ᱨᱮᱭᱟᱜ ᱥᱮ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱚ ᱨᱮᱭᱟᱜ',
    'The rules did not load. Reload the page.':
        'ᱱᱤᱭᱚᱢ ᱠᱚ ᱵᱟᱝ ᱞᱚᱰ ᱞᱮᱱᱟ᱾ ᱥᱟᱦᱴᱟ ᱫᱚᱦᱲᱟ ᱡᱷᱤᱡᱽ ᱢᱮ᱾',
    'The amount can’t be below zero.':
        'ᱴᱟᱠᱟ ᱥᱩᱱᱩᱢ ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱵᱟᱝ ᱦᱩᱭᱩᱜ ᱫᱟᱨᱮᱟᱜᱼᱟ᱾',
    'Enter the number of units you hold.':
        'ᱟᱢᱟᱜ ᱴᱷᱮᱱ ᱡᱟᱦᱟᱱᱟᱜ ᱭᱩᱱᱤᱴ ᱢᱮᱱᱟᱜᱼᱟ, ᱚᱞ ᱢᱮ᱾',
    'Enter the issue price per unit.':
        'ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱤᱥᱩ ᱫᱟᱢ ᱚᱞ ᱢᱮ᱾',
    'Dividend, taxable':
        'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ, ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ',
    'Dividend, exempt':
        'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ, ᱪᱷᱩᱴ',
    'Repayment taxed as specified sum':
        'ᱛᱮᱭ ᱟᱠᱟᱱ ᱴᱟᱠᱟ (specified sum) ᱞᱮᱠᱟᱛᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱨᱩᱣᱟᱹᱲ',
    'Repayment that cuts your cost':
        'ᱟᱢᱟᱜ ᱠᱤᱨᱤᱧ ᱫᱟᱢ ᱠᱟᱹᱢᱤᱭᱟᱭ ᱨᱩᱣᱟᱹᱲ',
    'Taxable in your hands':
        'ᱟᱢᱟᱜ ᱛᱤ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ',
    'Exempt':
        'ᱪᱷᱩᱴ',
    'TDS by the trust':
        'ᱴᱨᱟᱥᱴ ᱛᱮ ᱠᱟᱴᱟᱣ TDS',
    'Extra tax, new regime':
        'ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ, ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ',
    'Extra tax, old regime':
        'ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ, ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ',
    'Repaid per unit, earlier years and this year (A)':
        'ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮ ᱨᱩᱣᱟᱹᱲ, ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱟᱨ ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ (A)',
    'Issue price per unit (B)':
        'ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱤᱥᱩ ᱫᱟᱢ (B)',
    'Taxed per unit in earlier years (C)':
        'ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱠᱚ ᱨᱮ ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ ᱴᱟᱠᱟ (C)',
    'Specified sum per unit (A − B − C)':
        'ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱛᱮᱭ ᱟᱠᱟᱱ ᱴᱟᱠᱟ (A − B − C)',
    'Cost per unit, before':
        'ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱠᱤᱨᱤᱧ ᱫᱟᱢ, ᱞᱟᱦᱟ ᱨᱮ',
    'Cost per unit, after':
        'ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱠᱤᱨᱤᱧ ᱫᱟᱢ, ᱛᱟᱭᱚᱢ ᱛᱮ',
    'Tax for the year':
        'ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ',
    'Without the payout':
        'ᱯᱮᱭᱟᱣᱴ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ',
    'With the payout':
        'ᱯᱮᱭᱟᱣᱴ ᱥᱟᱶ',
    'Extra tax':
        'ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'ᱡᱟᱦᱟᱸ ᱨᱩᱣᱟᱹᱲ ᱨᱮ ᱴᱮᱠᱥ ᱵᱟᱝ ᱞᱟᱹᱜᱤᱫ ᱞᱮᱱᱟ ᱚᱱᱟ ᱟᱢᱟᱜ ᱠᱤᱨᱤᱧ ᱫᱟᱢ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ, ᱚᱱᱟᱛᱮ ᱱᱟᱣᱟ ᱫᱟᱢ ᱥᱩᱱᱩᱢ ᱩᱫᱩᱜ ᱟᱠᱟᱱᱟ᱾ ᱵᱟᱠᱤ ᱴᱟᱠᱟ ᱪᱮᱫ ᱦᱩᱭᱩᱜᱼᱟ, ᱱᱚᱣᱟ ᱥᱟᱭᱤᱴ ᱨᱮ ᱵᱟᱝ ᱴᱷᱤᱠ ᱟᱠᱟᱱᱟ᱾',
    'Enter your cost per unit to see the new cost.':
        'ᱱᱟᱣᱟ ᱫᱟᱢ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱢᱤᱛ ᱭᱩᱱᱤᱴ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱠᱤᱨᱤᱧ ᱫᱟᱢ ᱚᱞ ᱢᱮ᱾',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'ᱠᱚᱢᱯᱟᱱᱤ ᱫᱷᱟᱨᱟ 200 ᱵᱟᱝ ᱵᱟᱪᱷᱟᱣ ᱞᱮᱫᱟ, ᱚᱱᱟᱛᱮ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱪᱷᱩᱴ ᱠᱟᱱᱟ᱾ ᱱᱚᱣᱟ ᱨᱮ TDS ᱵᱟᱝ ᱠᱟᱴᱟᱣᱚᱜᱼᱟ᱾',
    'The dividend is taxed because the company chose section 200.':
        'ᱠᱚᱢᱯᱟᱱᱤ ᱫᱷᱟᱨᱟ 200 ᱵᱟᱪᱷᱟᱣ ᱞᱮᱫᱟ, ᱚᱱᱟᱛᱮ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱚᱜᱼᱟ᱾',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'ᱡᱚᱛᱚ ᱭᱩᱱᱤᱴ ᱨᱮ ᱨᱩᱣᱟᱹᱲ ᱱᱤᱛ ᱦᱚᱸ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱤᱥᱩ ᱫᱟᱢ ᱵᱷᱤᱛᱨᱤ ᱨᱮ ᱢᱮᱱᱟᱜᱼᱟ, ᱚᱱᱟᱛᱮ ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱨᱩᱣᱟᱹᱲ ᱨᱮ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜᱼᱟ᱾ ᱚᱱᱟ ᱟᱢᱟᱜ ᱠᱤᱨᱤᱧ ᱫᱟᱢ ᱠᱷᱚᱱ ᱠᱟᱹᱢᱤᱭᱚᱜᱼᱟ᱾',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'ᱡᱚᱛᱚ ᱭᱩᱱᱤᱴ ᱨᱮ ᱨᱩᱣᱟᱹᱲ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱤᱥᱩ ᱫᱟᱢ ᱯᱟᱨᱚᱢ ᱮᱱᱟ᱾ ᱚᱱᱟ ᱪᱮᱛᱟᱱ ᱦᱟᱹᱴᱤᱧ ᱮᱴᱟᱜ ᱥᱨᱚᱛ ᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟᱛᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱠᱟᱱᱟ (ᱫᱷᱟᱨᱟ 92(2)(k)); ᱟᱹᱭᱤᱱ ᱨᱮᱭᱟᱜ TDS ᱛᱟᱞᱤᱠᱟ ᱨᱮ ᱱᱚᱣᱟ ᱞᱟᱹᱜᱤᱫ ᱛᱷᱟᱨ ᱵᱟᱹᱱᱩᱜᱼᱟ᱾',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'ᱟᱢᱟᱜ ᱛᱤ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'ᱪᱷᱩᱴ: $1᱾ ᱟᱢᱟᱜ ᱠᱤᱨᱤᱧ ᱫᱟᱢ ᱠᱟᱹᱢᱤᱭᱚᱜᱼᱟ: $2᱾'),
    (r"^Exempt: " + A + r"\.$",
     'ᱪᱷᱩᱴ: $1᱾'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'ᱥᱩᱫ, ᱵᱷᱟᱲᱟ ᱟᱨ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱨᱮ $1 TDS (ᱫᱷᱟᱨᱟ 393(1), Table Sl. 4(ii)), ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱟᱹᱜᱤᱫ᱾ ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱱᱚᱣᱟ ᱫᱟᱵᱤ ᱢᱮ᱾'),
]
