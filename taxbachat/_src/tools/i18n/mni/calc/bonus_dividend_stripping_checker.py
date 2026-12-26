"""Manipuri page mni/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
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
    name='ꯕꯣꯅꯁ ꯑꯃꯁꯨꯡ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯁ꯭ꯠꯔꯤꯄꯤꯡ ꯌꯦꯡꯁꯤꯟꯕ',
    title='ꯕꯣꯅꯁ ꯑꯃꯁꯨꯡ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯁ꯭ꯠꯔꯤꯄꯤꯡ: ꯅꯍꯥꯛꯀꯤ ꯃꯡꯕ ꯂꯧꯔꯣꯏꯗ꯭ꯔꯥ? (ꯁꯦꯛꯁꯟ 175), ꯃꯤꯇꯩꯂꯣꯟꯗ' + " | " + C.SITE_NAME,
    desc='ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡꯒꯤ ꯃꯃꯥꯡꯗ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠ ꯂꯩꯔꯒ ꯃꯡꯕꯗ ꯌꯣꯟꯈꯤꯕꯔꯥ? ꯁꯦꯛꯁꯟ 175 ꯅ ꯃꯡꯕ ꯑꯗꯨ ꯂꯧꯗꯕꯔꯥ ꯑꯃꯁꯨꯡ ꯕꯣꯅꯁ ꯌꯨꯅꯤꯠꯇ ꯂꯩꯕ ꯃꯃꯜ ꯀꯌꯥ ꯐꯪꯒꯅꯤ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    blurb='ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡꯒꯤ ꯃꯃꯥꯡꯗ ꯂꯩꯔꯒ ꯃꯡꯕꯗ ꯌꯣꯟꯈꯤꯕꯔꯥ? ꯃꯡꯕ ꯂꯧꯒꯗ꯭ꯔꯥ ꯑꯃꯁꯨꯡ ꯕꯣꯅꯁ ꯌꯨꯅꯤꯠꯀꯤ ꯂꯩꯕ ꯃꯃꯜ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    h1='ꯕꯣꯅꯁ ꯑꯃꯁꯨꯡ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯁ꯭ꯠꯔꯤꯄꯤꯡ ꯌꯦꯡꯁꯤꯟꯕ',
    lede='ꯆꯍꯤ ꯂꯣꯏꯗ꯭ꯔꯤꯉꯩꯗ ꯃꯡꯕ ꯕꯨꯛ ꯇꯧꯔꯤꯕꯔꯥ? ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡꯒꯤ ꯃꯃꯥꯡꯗ ꯂꯩꯔꯒ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ ꯊꯨꯅ ꯌꯣꯟꯈꯤꯕ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠꯀꯤ ꯃꯡꯕ ꯂꯧꯗꯕ ꯌꯥꯏ꯫ ꯇꯥꯡ ꯑꯃꯁꯨꯡ ꯁꯦꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ ꯑꯃꯁꯨꯡ ꯁꯦꯛꯁꯟ 175 ꯆꯠꯂꯤꯕꯔꯥ, ꯃꯡꯕꯒꯤ ꯁꯔꯨꯛ ꯀꯌꯥ ꯂꯧꯗꯕꯅꯣ, ꯀꯌꯥ ꯂꯧꯕꯅꯣ, ꯑꯃꯁꯨꯡ ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠꯇ ꯂꯩꯕ ꯃꯃꯜ ꯀꯌꯥ ꯐꯪꯒꯅꯤ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    small='ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, 2025 ꯒꯤ ꯁꯦꯛꯁꯟ 175(8) ꯗꯒꯤ (10) ꯐꯥꯑꯣꯕꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ, ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27 ꯅꯠꯇ꯭ꯔꯒ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯒꯤ ꯌꯣꯟꯕꯒꯤꯗꯃꯛ꯫ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤꯗꯃꯛ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯑꯣꯏꯔꯝꯕꯔꯥ ꯍꯥꯌꯕꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯄꯥꯎꯈꯨꯃꯅꯤ; ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯃꯗꯨ ꯌꯦꯡꯁꯤꯟꯗꯦ꯫' + " " + SHORT,
    secs=[
        ('ꯃꯁꯤꯡ ꯀꯔꯝꯅ ꯊꯤꯡꯕꯒꯦ', [
            'ꯂꯩꯕꯒꯤ ꯃꯇꯝ: ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡꯒꯤ ꯊꯥ {P} ꯃꯃꯥꯡꯗꯒꯤ ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡ ꯐꯥꯑꯣꯕ꯫ ꯌꯣꯟꯕꯒꯤ ꯃꯇꯝ: ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡꯗꯒꯤ, ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝꯗ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯁꯤꯀꯌꯨꯔꯤꯇꯤꯒꯤꯗꯃꯛ ꯊꯥ {S}, ꯌꯨꯅꯤꯠꯀꯤꯗꯃꯛ ꯊꯥ {U}, ꯑꯃꯁꯨꯡ ꯕꯣꯅꯁꯇ ꯊꯥ {B} ꯐꯥꯑꯣꯕ꯫ ꯃꯇꯝ ꯑꯃꯠꯇꯒꯤ ꯃꯄꯥꯟꯗ ꯑꯣꯏꯔꯕꯗꯤ ꯅꯤꯌꯝ ꯑꯁꯤ ꯆꯠꯇꯦ ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ ꯃꯡꯕ ꯂꯧꯏ꯫'.format(**_F),
            'ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ: ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, 2025 ꯒꯤ ꯁꯦꯛꯁꯟ 175(8) ꯅ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤꯗꯃꯛ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯑꯣꯏꯔꯝꯂꯕꯗꯈꯛ, ꯃꯗꯨꯒꯤ ꯁꯦꯜ ꯐꯥꯑꯣꯕꯈꯛ ꯃꯡꯕ ꯂꯧꯗꯦ꯫ ꯑꯔꯦꯝꯕ ꯃꯡꯕ ꯂꯧꯏ꯫',
            'ꯕꯣꯅꯁ: ꯌꯣꯟꯕꯒꯤ ꯅꯨꯃꯤꯠꯇ ꯅꯍꯥꯛꯀꯤ ꯃꯅꯥꯛꯇ ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠ ꯈꯔ ꯂꯩꯔꯕꯗꯤ ꯁꯦꯛꯁꯟ 175(9) ꯅ ꯃꯡꯕ ꯄꯨꯝꯅꯃꯛ ꯂꯧꯗꯦ꯫ ꯁꯦꯛꯁꯟ 175(10) ꯅ ꯃꯡꯕ ꯑꯁꯤ ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠ ꯑꯗꯨꯒꯤ ꯂꯩꯕ ꯃꯃꯜ ꯑꯣꯏꯍꯜꯂꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯈꯣꯌ ꯌꯣꯟꯕ ꯃꯇꯃꯗ ꯃꯁꯤ ꯍꯜꯂꯛꯂꯤ꯫',
        ]),
        ('ꯃꯁꯤ ꯌꯦꯡꯕꯤꯌꯨ', [
            'ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡꯗ ꯅꯠꯇ꯭ꯔꯒ ꯃꯇꯝ ꯑꯃꯒꯤ ꯑꯔꯣꯏꯕ ꯅꯨꯃꯤꯠꯇ ꯂꯩꯕ ꯅꯠꯇ꯭ꯔꯒ ꯌꯣꯟꯕ ꯃꯐꯝ ꯑꯁꯤꯗ ꯃꯇꯃꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯧꯏ; ꯅꯨꯃꯤꯠ ꯀꯔꯝꯅ ꯃꯁꯤꯡ ꯊꯤꯡꯒꯗꯒꯦ ꯍꯥꯌꯕ ꯑꯦꯛꯇꯅ ꯍꯥꯌꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯅꯨꯃꯤꯠ ꯑꯃꯒꯤ ꯈꯥꯌꯗꯣꯛꯅ ꯆꯤꯡꯅꯕ ꯂꯧꯊꯣꯛꯏ꯫ ꯂꯩꯕ ꯃꯃꯜ ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠ ꯄꯨꯝꯅꯃꯛꯇ ꯃꯥꯟꯅꯅ ꯌꯦꯟꯊꯣꯛꯂꯦ꯫',
            'ꯗꯤꯚꯤꯗꯦꯟꯗ ꯑꯃꯁꯨꯡ ꯃ꯭ꯌꯨꯆꯨꯑꯦꯜ ꯐꯟꯗꯀꯤ ꯏꯟꯀꯝꯗ ꯃꯇꯝ ꯌꯥꯝꯅ ꯅꯍꯥꯛꯀꯤ ꯈꯨꯠꯇ ꯇꯦꯛꯁ ꯂꯩ; ꯃꯇꯝ ꯑꯗꯨꯗ ꯁꯦꯛꯁꯟ 175(8) ꯆꯠꯇꯦ꯫ 1 ꯑꯦꯞꯔꯤꯜ 2026 ꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯌꯣꯟꯕꯒꯤꯗꯃꯛ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, 1961 ꯒꯤ ꯁꯦꯛꯁꯟ 94(7) ꯑꯃꯁꯨꯡ (8) ꯗ ꯃꯁꯤꯒꯨꯝꯕ ꯅꯤꯌꯃꯁꯤꯡ ꯂꯩꯔꯝꯃꯤ꯫',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'ꯅꯍꯥꯛꯅ ꯀꯔꯤ ꯂꯩꯈꯤ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯈꯤ',
    'What came on the record date?':
        'ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡꯗ ꯀꯔꯤ ꯐꯪꯈꯤ?',
    'A dividend or income':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ',
    'Bonus shares or units':
        'ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠ',
    'What did you buy?':
        'ꯅꯍꯥꯛꯅ ꯀꯔꯤ ꯂꯩꯈꯤꯕꯒꯦ?',
    'Shares or other securities':
        'ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯁꯤꯀꯌꯨꯔꯤꯇꯤ',
    'Units':
        'ꯌꯨꯅꯤꯠ',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'ꯌꯨꯅꯤꯠ: ꯃ꯭ꯌꯨꯆꯨꯑꯦꯜ ꯐꯟꯗ, REIT ꯅꯠꯇ꯭ꯔꯒ InvIT, ꯅꯠꯇ꯭ꯔꯒ AIF ꯒꯤ',
    'Date you bought':
        'ꯂꯩꯈꯤꯕ ꯇꯥꯡ',
    'Record date':
        'ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ, ꯏꯟꯀꯝ ꯅꯠꯇ꯭ꯔꯒ ꯕꯣꯅꯁꯀꯤꯗꯃꯛ ꯀꯝꯄꯦꯅꯤ ꯅꯠꯇ꯭ꯔꯒ ꯐꯟꯗꯅ ꯂꯦꯞꯈꯤꯕ ꯇꯥꯡ',
    'Date you sold':
        'ꯌꯣꯟꯈꯤꯕ ꯇꯥꯡ',
    'Leave it blank to see what happens if you sell today.':
        'ꯑꯍꯥꯡꯕ ꯊꯃꯂꯕꯗ ꯉꯁꯤ ꯌꯣꯟꯂꯕꯗ ꯀꯔꯤ ꯑꯣꯏꯒꯅꯤ ꯎꯠꯀꯅꯤ꯫',
    'The amounts':
        'ꯁꯦꯜ',
    'Loss on the sale':
        'ꯌꯣꯟꯕꯗ ꯃꯡꯕ',
    'What you paid for the shares or units you sold, minus what you got for them':
        'ꯌꯣꯟꯈꯤꯕ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠꯀꯤꯗꯃꯛ ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕꯗꯒꯤ ꯌꯣꯟꯕꯗ ꯐꯪꯈꯤꯕ ꯁꯦꯜ ꯀꯛꯊꯣꯛꯇꯨꯅ',
    'Dividend or income received on them':
        'ꯃꯈꯣꯌꯗ ꯐꯪꯈꯤꯕ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ',
    'Dividend: what was paid on the shares or units you sold':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ: ꯌꯣꯟꯈꯤꯕ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠꯇ ꯄꯤꯈꯤꯕ',
    'Was that dividend or income exempt from tax for you?':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤꯗꯃꯛ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯑꯣꯏꯔꯝꯕꯔꯥ?',
    'No, it is taxed':
        'ꯅꯠꯇꯦ, ꯃꯗꯨꯗ ꯇꯦꯛꯁ ꯂꯩ',
    'Yes, it is exempt':
        'ꯍꯣꯏ, ꯇꯦꯛꯁ ꯂꯩꯇꯦ',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ ꯑꯃꯁꯨꯡ ꯃ꯭ꯌꯨꯆꯨꯑꯦꯜ ꯐꯟꯗꯀꯤ ꯏꯟꯀꯝ ꯃꯇꯝ ꯌꯥꯝꯅ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝꯗ ꯍꯥꯞꯆꯤꯟꯗꯨꯅ ꯇꯦꯛꯁ ꯂꯩ',
    'Bonus shares or units you still hold on the sale day':
        'ꯌꯣꯟꯕꯒꯤ ꯅꯨꯃꯤꯠꯇ ꯅꯍꯥꯛꯀꯤ ꯃꯅꯥꯛꯇ ꯂꯩꯔꯤꯕ ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠ',
    'Bonus: how many of the free ones you kept':
        'ꯕꯣꯅꯁ: ꯃꯃꯜ ꯌꯥꯎꯗꯅ ꯐꯪꯈꯤꯕꯁꯤꯡꯗꯒꯤ ꯀꯌꯥ ꯊꯃꯈꯤꯕꯒꯦ',
    'Enter the date you bought, the record date and the date you sold.':
        'ꯂꯩꯈꯤꯕ ꯇꯥꯡ, ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯈꯤꯕ ꯇꯥꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'Is the loss ignored?':
        'ꯃꯡꯕ ꯂꯧꯗ꯭ꯔꯤꯕꯔꯥ?',
    'Plan your tax-loss harvesting':
        'ꯇꯦꯛꯁ-ꯂꯣꯁ ꯍꯥꯔꯚꯦꯁ꯭ꯇꯤꯡꯒꯤ ꯊꯧꯔꯥꯡ ꯁꯦꯝꯕꯤꯌꯨ',
    'Tax on your dividends':
        'ꯅꯍꯥꯛꯀꯤ ꯗꯤꯚꯤꯗꯦꯟꯗꯇ ꯇꯦꯛꯁ',
    'The rules did not load. Reload the page.':
        'ꯅꯤꯌꯝꯁꯤꯡ ꯂꯣꯗ ꯇꯧꯈꯤꯗꯦ꯫ ꯂꯃꯥꯏ ꯑꯁꯤ ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯥꯡꯗꯣꯛꯄꯤꯌꯨ꯫',
    'The sale date is before the date you bought.':
        'ꯌꯣꯟꯈꯤꯕ ꯇꯥꯡ ꯑꯁꯤ ꯂꯩꯈꯤꯕ ꯇꯥꯡꯒꯤ ꯃꯃꯥꯡꯗ ꯂꯩꯔꯤ꯫',
    'The amount can’t be below zero.':
        'ꯁꯦꯜ ꯑꯁꯤ ꯁꯨꯟꯌꯗꯒꯤ ꯍꯟꯊꯕ ꯑꯣꯏꯕ ꯌꯥꯔꯣꯏ꯫',
    'Enter your loss on the sale.':
        'ꯌꯣꯟꯕꯗ ꯅꯍꯥꯛꯀꯤ ꯃꯡꯕ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'No sale date entered, so today’s date is used.':
        'ꯌꯣꯟꯈꯤꯕ ꯇꯥꯡ ꯍꯥꯞꯆꯤꯟꯗꯕꯅ ꯉꯁꯤꯒꯤ ꯇꯥꯡ ꯂꯧꯔꯦ꯫',
    'You bought after the record date, so this record date does not touch the sale.':
        'ꯅꯍꯥꯛꯅ ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡꯒꯤ ꯃꯇꯨꯡꯗ ꯂꯩꯈꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡ ꯑꯁꯤꯅ ꯌꯣꯟꯕ ꯑꯁꯤꯗ ꯊꯧꯗꯣꯛ ꯄꯤꯗꯦ꯫',
    'You sold before the record date.':
        'ꯅꯍꯥꯛꯅ ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡꯒꯤ ꯃꯃꯥꯡꯗ ꯌꯣꯟꯈꯤ꯫',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝꯗ ꯅꯍꯥꯛꯀꯤ ꯈꯨꯠꯇ ꯇꯦꯛꯁ ꯂꯩ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯁꯦꯛꯁꯟ 175(8) ꯆꯠꯇꯦ꯫',
    'No dividend or income was received on these, so nothing is ignored.':
        'ꯃꯈꯣꯌꯗ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ ꯑꯃꯠꯇ ꯐꯪꯈꯤꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯀꯔꯤꯒꯨꯝꯕ ꯑꯃꯠꯇ ꯂꯧꯊꯣꯛꯇꯦ꯫',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'ꯅꯍꯥꯛꯀꯤ ꯃꯅꯥꯛꯇ ꯍꯧꯖꯤꯛ ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠ ꯑꯃꯠꯇ ꯂꯩꯇ꯭ꯔꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯁꯦꯛꯁꯟ 175(9) ꯆꯠꯇꯦ꯫',
    'Exempt dividend or income':
        'ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ',
    'Dividend or income (taxed)':
        'ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ (ꯇꯦꯛꯁ ꯂꯩꯕ)',
    'Loss ignored':
        'ꯂꯧꯗꯕ ꯃꯡꯕ',
    'Loss you can still set off':
        'ꯅꯍꯥꯛꯅ ꯍꯧꯖꯤꯛꯁꯨ ꯁꯦꯠ ꯑꯣꯐ (set off) ꯇꯧꯕ ꯉꯝꯕ ꯃꯡꯕ',
    'Cost of the bonus shares or units you hold':
        'ꯅꯍꯥꯛꯀꯤ ꯃꯅꯥꯛꯇ ꯂꯩꯔꯤꯕ ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠꯀꯤ ꯂꯩꯕ ꯃꯃꯜ',
    'Cost per bonus share or unit':
        'ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜ',
    'Buying window':
        'ꯂꯩꯕꯒꯤ ꯃꯇꯝ',
    'Selling window':
        'ꯌꯣꯟꯕꯒꯤ ꯃꯇꯝ',
    'Safe to sell from':
        'ꯇꯥꯡ ꯑꯁꯤꯗꯒꯤ ꯌꯣꯟꯕ ꯑꯀꯥꯏꯕ ꯂꯩꯇꯦ',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'ꯁꯦꯛꯁꯟ 175(9) ꯆꯠꯂꯤ: ꯃꯡꯕ ꯄꯨꯝꯅꯃꯛ ꯂꯧꯗꯦ ꯑꯃꯁꯨꯡ ꯃꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠꯀꯤ ꯂꯩꯕ ꯃꯃꯜ ꯑꯣꯏꯔꯀꯏ꯫',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'ꯁꯦꯛꯁꯟ 175(8) ꯆꯠꯂꯤ: ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝꯒꯤ ꯁꯦꯜ ꯐꯥꯑꯣꯕ ꯃꯡꯕ ꯂꯧꯗꯦ꯫',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ ꯐꯥꯑꯣꯕꯒꯤ ꯃꯡꯕꯒꯤ ꯁꯔꯨꯛ ꯑꯗꯨꯈꯛ ꯂꯧꯗꯦ; ꯑꯔꯦꯝꯕꯗꯨ ꯀꯦꯄꯤꯇꯦꯜ ꯃꯡꯕ ꯑꯣꯏꯅ ꯂꯧꯏ꯫',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠ ꯌꯣꯟꯕ ꯃꯇꯃꯗ ꯂꯩꯕ ꯃꯃꯜ ꯑꯁꯤ ꯌꯣꯟꯕ ꯃꯃꯂꯗꯒꯤ ꯀꯛꯊꯣꯛꯀꯅꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯧꯗꯕ ꯃꯡꯕ ꯑꯗꯨ ꯃꯇꯝ ꯑꯗꯨꯗ ꯍꯜꯂꯛꯂꯤ꯫',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'ꯂꯩꯕ ꯃꯃꯜ ꯕꯣꯅꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯠꯇ ꯀꯔꯝꯅ ꯌꯦꯟꯊꯣꯛꯀꯗꯒꯦ ꯍꯥꯌꯕ ꯑꯦꯛꯇꯅ ꯍꯥꯌꯗꯦ; ꯃꯐꯝ ꯑꯁꯤꯗ ꯃꯥꯟꯅꯅ ꯌꯦꯟꯊꯣꯛꯂꯦ꯫',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'ꯔꯦꯀꯣꯔꯗ ꯇꯥꯡꯗ, ꯅꯠꯇ꯭ꯔꯒ ꯃꯇꯝ ꯑꯃꯒꯤ ꯑꯔꯣꯏꯕ ꯅꯨꯃꯤꯠꯇ ꯂꯩꯕ ꯅꯠꯇ꯭ꯔꯒ ꯌꯣꯟꯕ ꯃꯐꯝ ꯑꯁꯤꯗ ꯃꯇꯃꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯧꯏ; ꯅꯨꯃꯤꯠ ꯀꯔꯝꯅ ꯃꯁꯤꯡ ꯊꯤꯡꯒꯗꯒꯦ ꯍꯥꯌꯕ ꯑꯦꯛꯇꯅ ꯍꯥꯌꯗꯦ꯫',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 ꯗ ꯂꯩꯈꯤ, $2 ꯗ ꯍꯧꯕ ꯂꯩꯕꯒꯤ ꯃꯇꯃꯒꯤ ꯃꯃꯥꯡꯗ꯫'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 ꯗ ꯌꯣꯟꯈꯤ, $2 ꯗ ꯂꯣꯏꯕ ꯌꯣꯟꯕꯒꯤ ꯃꯇꯃꯒꯤ ꯃꯇꯨꯡꯗ꯫'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'ꯅꯍꯥꯛꯀꯤ ꯃꯡꯕ ꯂꯧꯏ: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'ꯂꯧꯗꯕ ꯃꯡꯕ: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'ꯇꯦꯛꯁ ꯆꯍꯤ $1 ꯗ ꯃꯡꯕ ꯑꯁꯤ ꯕꯨꯛ ꯇꯧꯔꯕꯁꯨ ꯀꯥꯟꯅꯗꯦ: ꯃꯁꯤ ꯂꯧꯗꯦ꯫ $2 ꯗꯒꯤ ꯌꯣꯟꯕ ꯑꯁꯤ ꯅꯤꯌꯃꯒꯤ ꯃꯄꯥꯟꯗ ꯂꯩ, ꯇꯦꯛꯁ ꯆꯍꯤ $3 ꯗ꯫'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 ꯗꯒꯤ ꯌꯣꯟꯕ ꯑꯁꯤ ꯅꯤꯌꯃꯒꯤ ꯃꯄꯥꯟꯗ ꯂꯩ ꯑꯗꯨꯕꯨ ꯇꯦꯛꯁ ꯆꯍꯤ $2 ꯗꯃꯛ ꯆꯦꯟꯊꯔꯛꯂꯤ꯫'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 ꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯌꯣꯟꯕꯒꯤꯗꯃꯛ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, $2 ꯒꯤ ꯁꯦꯛꯁꯟ 94(7) ꯑꯃꯁꯨꯡ (8) ꯗ ꯃꯁꯤꯒꯨꯝꯕ ꯅꯤꯌꯃꯁꯤꯡ ꯂꯩꯔꯝꯃꯤ꯫'),
    (r"^" + D + r" to " + D + r"$",
     '$1 ꯗꯒꯤ $2 ꯐꯥꯑꯣꯕ'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'ꯂꯩꯕꯒꯤ ꯃꯇꯝ: $1 ꯗꯒꯤ $2 ꯐꯥꯑꯣꯕ'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'ꯌꯣꯟꯕꯒꯤ ꯃꯇꯝ: $1 ꯗꯒꯤ $2 ꯐꯥꯑꯣꯕ'),
    (r"^Safe to sell from: " + D + r"$",
     'ꯇꯥꯡ ꯑꯁꯤꯗꯒꯤ ꯌꯣꯟꯕ ꯑꯀꯥꯏꯕ ꯂꯩꯇꯦ: $1'),
]
