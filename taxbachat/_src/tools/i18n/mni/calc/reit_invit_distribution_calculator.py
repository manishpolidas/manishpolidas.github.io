"""Manipuri page mni/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='REIT ꯑꯃꯁꯨꯡ InvIT ꯄꯦꯑꯥꯎꯇꯇ ꯇꯦꯛꯁ',
    title='REIT ꯑꯃꯁꯨꯡ InvIT ꯄꯦꯑꯥꯎꯠ ꯇꯦꯛꯁ ꯀꯦꯜꯀꯨꯂꯦꯇꯔ: ꯇꯦꯛꯁ ꯂꯩꯕ, ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩꯕ ꯁꯔꯨꯛ ꯑꯃꯁꯨꯡ ꯑꯅꯧꯕ ꯂꯩꯕ ꯃꯃꯜ, ꯃꯤꯇꯩꯂꯣꯟꯗ' + " | " + C.SITE_NAME,
    desc='REIT ꯅꯠꯔꯒ InvIT ꯄꯦꯑꯥꯎꯠ ꯏꯟꯇꯔꯦꯁꯠ, ꯗꯤꯚꯤꯗꯦꯟꯗ, ꯚꯥꯔꯥ, ꯍꯟꯅ ꯄꯤꯕꯗ ꯈꯥꯌꯕꯤꯌꯨ: ꯇꯦꯛꯁ ꯊꯥꯕ, ꯑꯦꯛꯖꯦꯝꯁꯟ, TDS ꯑꯃꯁꯨꯡ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯑꯅꯧꯕ ꯃꯃꯜ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    blurb='REIT ꯅꯠꯔꯒ InvIT ꯄꯦꯑꯥꯎꯠ ꯈꯥꯌꯕꯤꯌꯨ: ꯇꯦꯛꯁ ꯂꯩꯕ ꯁꯔꯨꯛ, ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩꯕ ꯁꯔꯨꯛ, TDS ꯑꯃꯁꯨꯡ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯑꯅꯧꯕ ꯂꯩꯕ ꯃꯃꯜ꯫',
    h1='REIT ꯑꯃꯁꯨꯡ InvIT ꯄꯦꯑꯥꯎꯠ: ꯀꯔꯤꯗ ꯇꯦꯛꯁ ꯊꯥꯕꯒꯦ ꯑꯃꯁꯨꯡ ꯀꯔꯤꯗ ꯊꯥꯗꯕꯒꯦ',
    lede='REIT ꯅꯠꯔꯒ InvIT ꯅ ꯅꯍꯥꯛꯇ ꯁꯔꯨꯛ ꯁꯔꯨꯛ ꯑꯣꯏꯅ ꯁꯦꯜ ꯄꯤꯏ: ꯏꯟꯇꯔꯦꯁꯠ, ꯗꯤꯚꯤꯗꯦꯟꯗ, ꯚꯥꯔꯥ ꯑꯃꯁꯨꯡ ꯂꯣꯟ ꯍꯟꯅ ꯄꯤꯕ꯫ ꯁꯔꯨꯛ ꯈꯨꯗꯤꯡꯅ ꯇ꯭ꯔꯁ꯭ꯇꯇ ꯂꯩꯔꯝꯕ ꯃꯑꯣꯡ ꯑꯗꯨꯃꯛ ꯊꯝꯃꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯈꯔꯗ ꯇꯦꯛꯁ ꯊꯥꯏ ꯑꯃꯁꯨꯡ ꯈꯔꯗ ꯊꯥꯗꯦ꯫ ꯇ꯭ꯔꯁ꯭ꯇꯀꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯇꯗꯒꯤ ꯁꯔꯨꯀꯁꯤꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯂꯩꯕ ꯑꯃꯁꯨꯡ ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩꯕ ꯁꯦꯜ, TDS, ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯑꯅꯧꯕ ꯂꯩꯕ ꯃꯃꯜ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    small='ꯁꯔꯨꯛ ꯈꯨꯗꯤꯡꯅ ꯇ꯭ꯔꯁ꯭ꯇꯇ ꯂꯩꯔꯝꯕ ꯃꯑꯣꯡ ꯑꯗꯨꯃꯛ ꯊꯝꯃꯤ (ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, 2025, ꯁꯦꯛꯁꯟ 223(1))꯫ ꯇꯦꯛꯁ ꯂꯩꯕ ꯁꯔꯨꯀꯁꯤꯡ ꯑꯁꯤ ꯑꯇꯣꯞꯄ ꯁꯣꯔꯁꯁꯤꯡꯗꯒꯤ ꯏꯟꯀꯝꯅꯤ, ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ; ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯍꯥꯌꯕꯁꯤ ꯃꯈꯣꯌ ꯌꯥꯎꯅ ꯑꯃꯁꯨꯡ ꯌꯥꯎꯗꯅ ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁꯀꯤ ꯈꯦꯟꯅꯕꯅꯤ, ꯁꯦꯁ ꯌꯥꯎꯅ꯫ ꯔꯦꯁꯤꯗꯦꯟꯇꯀꯤꯗꯃꯛ, 2026-27 ꯒꯤ ꯔꯦꯠꯇ꯫' + " " + SHORT,
    secs=[
        ('ꯃꯁꯤꯡ ꯀꯔꯝꯅ ꯊꯤꯕꯒꯦ', [
            'ꯄꯦꯑꯥꯎꯠꯀꯤ ꯁꯔꯨꯛ ꯈꯨꯗꯤꯡꯅ ꯇ꯭ꯔꯁ꯭ꯇꯇ ꯂꯩꯔꯝꯕ ꯃꯑꯣꯡ ꯑꯗꯨꯃꯛ ꯊꯝꯃꯤ (ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, 2025, ꯁꯦꯛꯁꯟ 223(1))꯫ ꯇ꯭ꯔꯁ꯭ꯇꯅ ꯃꯁꯥꯒꯤ ꯄ꯭ꯔꯣꯖꯦꯛꯠ ꯀꯝꯄꯦꯅꯤꯁꯤꯡꯗꯒꯤ ꯐꯪꯈꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ, REIT ꯅ ꯃꯁꯥꯒꯤ ꯂꯟ-ꯊꯨꯃꯗꯒꯤ ꯐꯪꯕ ꯚꯥꯔꯥ, ꯑꯃꯁꯨꯡ ꯁꯦꯛꯁꯟ 200 ꯒꯤ ꯍꯟꯊꯕ ꯔꯦꯠ ꯈꯅꯈꯤꯕ ꯀꯝꯄꯦꯅꯤꯒꯤ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯑꯁꯤ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯂꯩ꯫ ꯑꯇꯣꯞꯄꯗꯨ ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩ (Schedule V, Sl. 5)꯫',
            'ꯂꯣꯟ ꯅꯠꯇ꯭ꯔꯒ ꯀꯦꯄꯤꯇꯦꯜ ꯍꯟꯅ ꯄꯤꯕ ꯑꯁꯤ ꯑꯍꯧꯕꯗ ꯏꯟꯀꯝ ꯅꯠꯇꯦ: ꯃꯗꯨ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜꯗꯒꯤ ꯍꯟꯊꯍꯜꯂꯤ (ꯁꯦꯛꯁꯟ 72(4))꯫ ꯊꯣꯛꯍꯜꯂꯛꯂꯕꯗꯒꯤ ꯌꯨꯅꯤꯠ ꯑꯃꯗ ꯍꯟꯅ ꯄꯤꯕꯁꯤꯡ ꯃꯁꯤꯒꯤ ꯏꯁ꯭ꯌꯨ ꯃꯃꯜ ꯍꯦꯟꯊꯔꯀꯄꯥ ꯃꯇꯃꯗ ꯃꯊꯛꯀꯤ ꯁꯔꯨꯛ ꯇꯦꯛꯁ ꯂꯩ: ꯁꯦꯛꯁꯟ 92(2)(k) ꯒꯤ ꯁ꯭ꯄꯦꯁꯤꯐꯥꯏꯗ ꯁꯝ A − B − C꯫',
            'ꯇ꯭ꯔꯁ꯭ꯇꯅ ꯔꯦꯁꯤꯗꯦꯟꯇꯀꯤ ꯏꯟꯇꯔꯦꯁꯠ, ꯚꯥꯔꯥ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯂꯩꯕ ꯗꯤꯚꯤꯗꯦꯟꯗꯇ {T}% TDS ꯀꯥꯀꯏ (ꯁꯦꯛꯁꯟ 393(1), Table Sl. 4(ii))꯫ ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯍꯥꯌꯕꯁꯤ ꯇꯦꯛꯁ ꯂꯩꯕ ꯁꯔꯨꯀꯁꯤꯡ ꯌꯥꯎꯅ ꯑꯃꯁꯨꯡ ꯌꯥꯎꯗꯅ ꯆꯍꯤꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯀꯤ ꯈꯦꯟꯅꯕꯅꯤ꯫'.format(**_F),
        ]),
        ('ꯃꯁꯤ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ', [
            'ꯇ꯭ꯔꯁ꯭ꯇꯀꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ (Form 77) ꯅꯠꯇ꯭ꯔꯒ ꯅꯍꯥꯛꯀꯤ AIS ꯒꯤ ꯈꯥꯌꯗꯣꯛꯄ ꯁꯤꯖꯤꯟꯅꯕꯤꯌꯨ; ꯄꯦꯖ ꯑꯁꯤꯅ ꯃꯗꯨꯗ ꯅꯤꯌꯝ ꯈꯛꯇ ꯁꯤꯖꯤꯟꯅꯩ꯫ ꯊꯣꯛꯍꯜꯂꯛꯂꯕꯗꯒꯤ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯗ ꯍꯟꯅ ꯄꯤꯕ ꯈꯉꯗꯔꯕꯗꯤ ꯇ꯭ꯔꯁ꯭ꯇꯇ ꯍꯪꯕꯤꯌꯨ꯫',
            'ꯇꯦꯛꯁ ꯊꯥꯗꯕ ꯍꯟꯅ ꯄꯤꯕꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ ꯄꯦꯖ ꯑꯁꯤꯅ ꯁꯨꯟꯌ ꯎꯠꯂꯤ; ꯑꯇꯣꯞꯄꯗꯨ ꯀꯔꯝꯅ ꯂꯧꯒꯅꯤ ꯍꯥꯌꯕꯗꯨ ꯃꯐꯝ ꯑꯁꯤꯗ ꯂꯦꯞꯄ ꯂꯩꯇꯦ꯫ ꯄꯦꯖ ꯑꯁꯤ ꯔꯦꯁꯤꯗꯦꯟꯇꯁꯤꯡꯒꯤꯗꯃꯛꯅꯤ; ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯇꯀꯤꯗꯃꯛ ꯑꯇꯣꯞꯄ ꯔꯦꯠꯁꯤꯡ꯫',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯄꯦꯑꯥꯎꯠꯁꯤꯡ, ꯅꯍꯥꯛꯀꯤ ꯌꯨꯅꯤꯠ ꯄꯨꯝꯅꯃꯛꯇ',
    'Interest':
        'ꯏꯟꯇꯔꯦꯁꯠ',
    'From the trust’s statement (Form 77) or your AIS':
        'ꯇ꯭ꯔꯁ꯭ꯇꯀꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ (Form 77) ꯅꯠꯇ꯭ꯔꯒ ꯅꯍꯥꯛꯀꯤ AIS ꯗꯒꯤ',
    'Dividend':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ ꯄꯤꯕ ꯀꯝꯄꯦꯅꯤꯅ ꯁꯦꯛꯁꯟ 200 ꯒꯤ ꯍꯟꯊꯕ ꯇꯦꯛꯁ ꯔꯦꯠ ꯈꯅꯈꯤꯕꯔꯥ?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ ꯇꯦꯛꯁ ꯂꯩꯕꯔꯥ ꯅꯠꯔꯒ ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩꯕꯔꯥ ꯍꯥꯌꯕꯗꯨ ꯇ꯭ꯔꯁ꯭ꯇꯀꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯇꯇ ꯏꯔꯤ',
    'Rent':
        'ꯚꯥꯔꯥ',
    'REIT only: rent from property the trust owns directly':
        'REIT ꯈꯛꯇ: ꯇ꯭ꯔꯁ꯭ꯇꯀꯤ ꯃꯁꯥꯒꯤ ꯂꯟ-ꯊꯨꯃꯒꯤ ꯚꯥꯔꯥ',
    'Other income, exempt':
        'ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ, ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩꯕ',
    'Income the trust has already paid tax on':
        'ꯇ꯭ꯔꯁ꯭ꯇꯅ ꯃꯃꯥꯡꯗꯥ ꯇꯦꯛꯁ ꯄꯤꯔꯦꯕ ꯏꯟꯀꯝ',
    'Repayment of debt or capital':
        'ꯂꯣꯟ ꯅꯠꯇ꯭ꯔꯒ ꯀꯦꯄꯤꯇꯦꯜ ꯍꯟꯅ ꯄꯤꯕ',
    'Also called return of capital or capital reduction':
        'ꯃꯁꯤꯕꯨ ꯀꯦꯄꯤꯇꯦꯜ ꯍꯟꯅ ꯄꯤꯕ (return of capital) ꯅꯠꯇ꯭ꯔꯒ ꯀꯦꯄꯤꯇꯦꯜ ꯍꯟꯊꯍꯟꯕ ꯍꯥꯌꯅꯁꯨ ꯀꯧꯏ',
    'Your units':
        'ꯅꯍꯥꯛꯀꯤ ꯌꯨꯅꯤꯠꯁꯤꯡ',
    'Number of units':
        'ꯌꯨꯅꯤꯠꯀꯤ ꯃꯁꯤꯡ',
    'Issue price per unit':
        'ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯏꯁ꯭ꯌꯨ ꯃꯃꯜ',
    'The price at which the trust first issued the unit (in the offer document)':
        'ꯇ꯭ꯔꯁ꯭ꯇꯅ ꯌꯨꯅꯤꯠ ꯑꯗꯨ ꯑꯍꯥꯅꯕ ꯑꯣꯏꯅ ꯊꯣꯛꯍꯜꯂꯕ ꯃꯃꯜ (ꯑꯣꯐꯔ ꯗꯣꯀꯨꯃꯦꯟꯇꯇ)',
    'Repaid per unit in earlier years':
        'ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤꯁꯤꯡꯗ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯗ ꯍꯟꯅ ꯄꯤꯈꯤꯕ',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'ꯌꯨꯅꯤꯠ ꯊꯣꯛꯍꯜꯂꯛꯂꯕꯗꯒꯤ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯗ ꯂꯣꯟ ꯅꯠꯇ꯭ꯔꯒ ꯀꯦꯄꯤꯇꯦꯜ ꯍꯟꯅ ꯄꯤꯈꯤꯕ, ꯅꯍꯥꯛꯇ ꯅꯠꯇ꯭ꯔꯒ ꯃꯃꯥꯡꯒꯤ ꯃꯄꯨꯁꯤꯡꯗ',
    'Taxed per unit in earlier years':
        'ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤꯁꯤꯡꯗ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯗ ꯇꯦꯛꯁ ꯊꯥꯈꯤꯕ',
    'Specified sum on each unit already taxed in an earlier year':
        'ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯁ꯭ꯄꯦꯁꯤꯐꯥꯏꯗ ꯁꯝ (specified sum) ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤꯗ ꯇꯦꯛꯁ ꯊꯥꯔꯦꯕ',
    'Your cost per unit now':
        'ꯍꯧꯖꯤꯛ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜ',
    'What you paid, less repayments already taken off it':
        'ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ, ꯃꯃꯥꯡꯗ ꯍꯟꯊꯍꯟꯂꯦꯕ ꯍꯟꯅ ꯄꯤꯕꯁꯤꯡ ꯂꯧꯊꯣꯛꯇꯨꯅ',
    'Your other income':
        'ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ',
    'Other income for the year, after deductions':
        'ꯆꯍꯤꯒꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ, ꯗꯤꯗꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯗ',
    'Salary after the standard deduction, interest and the rest':
        'ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯒꯤ ꯁꯦꯟꯊꯣꯜ, ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄꯁꯤꯡ',
    'Your payout, part by part':
        'ꯅꯍꯥꯛꯀꯤ ꯄꯦꯑꯥꯎꯠ, ꯁꯔꯨꯛ ꯈꯨꯗꯤꯡꯒꯤ',
    'Enter the parts of your payout from the trust’s statement.':
        'ꯇ꯭ꯔꯁ꯭ꯇꯀꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯇꯗꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯄꯦꯑꯥꯎꯠꯀꯤ ꯁꯔꯨꯀꯁꯤꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'Tax on dividends from companies':
        'ꯀꯝꯄꯦꯅꯤꯁꯤꯡꯒꯤ ꯗꯤꯚꯤꯗꯦꯟꯗꯇ ꯇꯦꯛꯁ',
    'Short-term or long-term gain when you sell':
        'ꯌꯣꯟꯂꯕꯗ ꯀꯥꯟꯅꯕ ꯑꯁꯤ ꯁꯣꯔꯠ-ꯇꯔꯝꯔꯥ ꯂꯣꯡ-ꯇꯔꯝꯔꯥ',
    'The rules did not load. Reload the page.':
        'ꯅꯤꯌꯃꯁꯤꯡ ꯂꯣꯗ ꯇꯧꯔꯃꯗꯦ꯫ ꯄꯦꯖ ꯑꯁꯤ ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯥꯡꯗꯣꯛꯄꯤꯌꯨ꯫',
    'The amount can’t be below zero.':
        'ꯁꯦꯜ ꯃꯥꯏꯅꯁ ꯑꯣꯏꯕ ꯌꯥꯗꯦ꯫',
    'Enter the number of units you hold.':
        'ꯅꯍꯥꯛꯀꯤ ꯌꯨꯅꯤꯠ ꯀꯌꯥ ꯂꯩꯕꯒꯦ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'Enter the issue price per unit.':
        'ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯏꯁ꯭ꯌꯨ ꯃꯃꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'Dividend, taxable':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ, ꯇꯦꯛꯁ ꯂꯩꯕ',
    'Dividend, exempt':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ, ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩꯕ',
    'Repayment taxed as specified sum':
        'ꯁ꯭ꯄꯦꯁꯤꯐꯥꯏꯗ ꯁꯝ (specified sum) ꯑꯣꯏꯅ ꯇꯦꯛꯁ ꯂꯩꯕ ꯍꯟꯅ ꯄꯤꯕ',
    'Repayment that cuts your cost':
        'ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜ ꯍꯟꯊꯍꯟꯕ ꯍꯟꯅ ꯄꯤꯕ',
    'Taxable in your hands':
        'ꯅꯍꯥꯛꯀꯤ ꯈꯨꯠꯇ ꯇꯦꯛꯁ ꯂꯩꯕ',
    'Exempt':
        'ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩꯕ',
    'TDS by the trust':
        'ꯇ꯭ꯔꯁ꯭ꯇꯅ ꯀꯥꯀꯈꯤꯕ TDS',
    'Extra tax, new regime':
        'ꯍꯦꯟꯕ ꯇꯦꯛꯁ, ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ',
    'Extra tax, old regime':
        'ꯍꯦꯟꯕ ꯇꯦꯛꯁ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ',
    'Repaid per unit, earlier years and this year (A)':
        'ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯗ ꯍꯟꯅ ꯄꯤꯈꯤꯕ, ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤꯁꯤꯡ ꯑꯃꯁꯨꯡ ꯆꯍꯤ ꯑꯁꯤ (A)',
    'Issue price per unit (B)':
        'ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯏꯁ꯭ꯌꯨ ꯃꯃꯜ (B)',
    'Taxed per unit in earlier years (C)':
        'ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤꯁꯤꯡꯗ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯗ ꯇꯦꯛꯁ ꯊꯥꯈꯤꯕ (C)',
    'Specified sum per unit (A − B − C)':
        'ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯁ꯭ꯄꯦꯁꯤꯐꯥꯏꯗ ꯁꯝ (A − B − C)',
    'Cost per unit, before':
        'ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯂꯩꯕ ꯃꯃꯜ, ꯃꯃꯥꯡꯗ',
    'Cost per unit, after':
        'ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯂꯩꯕ ꯃꯃꯜ, ꯃꯇꯨꯡꯗ',
    'Tax for the year':
        'ꯆꯍꯤ ꯑꯃꯒꯤ ꯇꯦꯛꯁ',
    'Without the payout':
        'ꯄꯦꯑꯥꯎꯠ ꯌꯥꯎꯗꯅ',
    'With the payout':
        'ꯄꯦꯑꯥꯎꯠ ꯌꯥꯎꯅ',
    'Extra tax':
        'ꯍꯦꯟꯕ ꯇꯦꯛꯁ',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'ꯇꯦꯛꯁ ꯊꯥꯗꯕ ꯍꯟꯅ ꯄꯤꯕꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜꯗꯒꯤ ꯍꯦꯟꯏ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯑꯅꯧꯕ ꯂꯩꯕ ꯃꯃꯜ ꯑꯗꯨ ꯁꯨꯟꯌ ꯑꯣꯏꯅ ꯎꯠꯂꯤ꯫ ꯑꯇꯣꯞꯄ ꯁꯦꯜ ꯑꯗꯨ ꯀꯔꯝꯅ ꯂꯧꯒꯅꯤ ꯍꯥꯌꯕꯗꯨ ꯁꯥꯏꯠ ꯑꯁꯤꯗ ꯂꯦꯞꯄ ꯂꯩꯇꯦ꯫',
    'Enter your cost per unit to see the new cost.':
        'ꯑꯅꯧꯕ ꯂꯩꯕ ꯃꯃꯜ ꯌꯦꯡꯅꯕ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'ꯀꯝꯄꯦꯅꯤꯅ ꯁꯦꯛꯁꯟ 200 ꯈꯅꯈꯤꯗꯕꯅ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯑꯁꯤ ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩ꯫ ꯃꯁꯤꯗ TDS ꯀꯥꯀꯄ ꯂꯩꯇꯦ꯫',
    'The dividend is taxed because the company chose section 200.':
        'ꯀꯝꯄꯦꯅꯤꯅ ꯁꯦꯛꯁꯟ 200 ꯈꯅꯈꯤꯕꯅ ꯗꯤꯚꯤꯗꯦꯟꯗꯇ ꯇꯦꯛꯁ ꯊꯥꯏ꯫',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯗ ꯍꯟꯅ ꯄꯤꯕꯗꯨ ꯍꯧꯖꯤꯛꯁꯨ ꯃꯁꯤꯒꯤ ꯏꯁ꯭ꯌꯨ ꯃꯃꯜꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯩꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯍꯟꯅ ꯄꯤꯕꯗ ꯇꯦꯛꯁ ꯊꯥꯗꯦ꯫ ꯃꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜꯗꯒꯤ ꯍꯟꯊꯍꯜꯂꯤ꯫',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯗ ꯍꯟꯅ ꯄꯤꯕꯗꯨ ꯃꯁꯤꯒꯤ ꯏꯁ꯭ꯌꯨ ꯃꯃꯜ ꯍꯦꯟꯊꯔꯦ꯫ ꯃꯗꯨꯒꯤ ꯃꯊꯛꯇ ꯂꯩꯕ ꯁꯔꯨꯛ ꯑꯗꯨ ꯑꯇꯣꯞꯄ ꯁꯣꯔꯁꯁꯤꯡꯗꯒꯤ ꯏꯟꯀꯝ ꯑꯣꯏꯅ ꯇꯦꯛꯁ ꯂꯩ (ꯁꯦꯛꯁꯟ 92(2)(k)); ꯑꯦꯛꯇꯀꯤ TDS ꯇꯦꯕꯂꯗ ꯃꯁꯤꯒꯤꯗꯃꯛ ꯔꯣ ꯂꯩꯇꯦ꯫',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'ꯅꯍꯥꯛꯀꯤ ꯈꯨꯠꯇ ꯇꯦꯛꯁ ꯂꯩꯕ: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩꯕ: $1꯫ ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜ ꯍꯟꯊꯕ: $2꯫'),
    (r"^Exempt: " + A + r"\.$",
     'ꯑꯦꯛꯖꯦꯝꯁꯟ ꯂꯩꯕ: $1꯫'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'ꯏꯟꯇꯔꯦꯁꯠ, ꯚꯥꯔꯥ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯂꯩꯕ ꯗꯤꯚꯤꯗꯦꯟꯗꯇ $1 TDS (ꯁꯦꯛꯁꯟ 393(1), Table Sl. 4(ii)), ꯔꯦꯁꯤꯗꯦꯟꯇꯀꯤꯗꯃꯛ꯫ ꯃꯁꯤ ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯗ ꯀ꯭ꯂꯦꯝ ꯇꯧꯕꯤꯌꯨ꯫'),
]
