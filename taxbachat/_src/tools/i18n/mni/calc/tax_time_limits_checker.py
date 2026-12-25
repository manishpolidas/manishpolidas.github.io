"""mni page mni/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='ꯇꯦꯛꯁ ꯅꯣꯇꯤꯁꯀꯤ ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠ ꯌꯦꯡꯁꯤꯟꯕ',
    title='ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯅꯣꯇꯤꯁ ꯃꯇꯝꯗ ꯂꯥꯀꯈꯤꯕꯔ? 2025 ꯒꯤ ꯑꯦꯛꯇꯀꯤ ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠ' + " | " + C.SITE_NAME,
    desc='ꯈꯪꯍꯟꯕ, ꯊꯤꯖꯤꯟꯕꯒꯤ (scrutiny) ꯅꯣꯇꯤꯁ, ꯑꯃꯨꯛ ꯍꯟꯅ ꯂꯦꯞꯄꯒꯤ ꯅꯣꯇꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯃꯗꯣꯛꯄ ꯃꯇꯝꯗ ꯂꯥꯀꯈꯤꯕꯔ ꯌꯦꯡꯕꯤꯌꯨ: ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯇ, 2025 ꯒꯤ ꯁꯦꯛꯁꯟ 270, 282 ꯑꯃꯁꯨꯡ 287꯫',
    blurb='ꯅꯣꯇꯤꯁ ꯃꯇꯝꯗ ꯂꯩꯕꯔ? ꯈꯪꯍꯟꯕ, ꯊꯤꯖꯤꯟꯕꯒꯤ ꯅꯣꯇꯤꯁ, ꯑꯃꯨꯛ ꯍꯟꯅ ꯂꯦꯞꯄꯒꯤ ꯅꯣꯇꯤꯁ ꯑꯃꯁꯨꯡ ꯁꯦꯃꯗꯣꯛꯄꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ꯫',
    h1='ꯇꯦꯛꯁ ꯅꯣꯇꯤꯁꯀꯤ ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠ ꯌꯦꯡꯁꯤꯟꯕ',
    lede='ꯈꯪꯍꯟꯕ (intimation), ꯊꯤꯖꯤꯟꯕꯒꯤ (scrutiny) ꯅꯣꯇꯤꯁ, ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪꯒꯤ (escaped income) ꯅꯣꯇꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯃꯗꯣꯛꯄꯒꯤ ꯑꯣꯔꯗꯔ ꯐꯪꯂꯕꯔ? ꯇꯦꯛꯁ ꯆꯍꯤ, ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯅꯣꯇꯤꯁꯇ ꯂꯩꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ꯫ ꯈꯣꯡꯊꯥꯡ ꯈꯨꯗꯤꯡꯃꯛꯀꯤꯗꯃꯛ ꯑꯦꯛꯇꯅ ꯄꯤꯕ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ, ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ ꯅꯣꯇꯤꯁ ꯃꯗꯨꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯥꯀꯈꯤꯕꯔ ꯎꯒꯅꯤ꯫',
    small='ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27 ꯗꯒꯤ ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯇ, 2025 ꯒꯤ ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠꯁꯤꯡ ꯊꯤꯖꯤꯜꯂꯤ꯫ ꯆꯍꯤ ꯑꯃꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯆꯍꯤ ꯃꯔꯤ 31 ꯃꯥꯔꯆꯇ, ꯑꯃꯁꯨꯡ ꯆꯍꯤ ꯃꯔꯤ ꯊꯥ ꯑꯍꯨꯝ 30 ꯖꯨꯅꯗ ꯂꯣꯏꯏ ꯍꯥꯌꯅ ꯂꯧꯔꯤ꯫ ꯃꯁꯤ ꯑꯦꯛꯇꯀꯤ ꯑꯩꯈꯣꯌꯒꯤ ꯈꯪꯖꯤꯟꯕꯅꯤ, ꯅꯍꯥꯛꯀꯤ ꯀꯦꯁꯀꯤ ꯋꯥꯔꯦꯞ ꯅꯠꯇꯦ꯫ ' + SHORT,
    secs=[
        ('ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠꯁꯤꯡ', [
            'ꯄ꯭ꯔꯣꯁꯦꯁ ꯇꯧꯔꯕ ꯃꯇꯨꯡꯒꯤ ꯈꯪꯍꯟꯕ: ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯐꯥꯏꯅꯥꯟꯁꯤꯌꯜ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯊꯥ ꯃꯥꯄꯜ (ꯁꯦꯛꯁꯟ 270(4); ꯑꯔꯤꯕ 143(1))꯫ ꯊꯤꯖꯤꯟꯕꯒꯤ (scrutiny) ꯅꯣꯇꯤꯁ: ꯃꯤꯟꯅꯕ ꯐꯥꯏꯅꯥꯟꯁꯤꯌꯜ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯊꯥ ꯑꯍꯨꯝ (ꯁꯦꯛꯁꯟ 270(9); ꯑꯔꯤꯕ 143(2))꯫',
            'ꯃꯔꯝ ꯇꯥꯛꯄꯒꯤ ꯅꯣꯇꯤꯁ: ꯇꯦꯛꯁ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯆꯍꯤ ꯃꯔꯤ; ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪ ₹50 ꯂꯥꯈ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯔꯕꯗꯤ ꯆꯍꯤ ꯇꯔꯨꯛ (ꯁꯦꯛꯁꯟ 282(2); ꯑꯔꯤꯕ 148A)꯫ ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪꯒꯤ ꯅꯣꯇꯤꯁ: ꯆꯍꯤ ꯃꯔꯤ ꯊꯥ ꯑꯍꯨꯝ, ꯅꯠꯇ꯭ꯔꯒ ₹50 ꯂꯥꯈ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯔꯕꯗꯤ ꯆꯍꯤ ꯇꯔꯨꯛ ꯊꯥ ꯑꯍꯨꯝ (ꯁꯦꯛꯁꯟ 282(1); ꯑꯔꯤꯕ 148)꯫ ꯇꯦꯛꯁ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯅꯨꯡꯗ ꯃꯁꯤꯒꯤ ꯅꯣꯇꯤꯁ ꯑꯃꯠꯇ ꯂꯩꯇꯦ (ꯁꯦꯛꯁꯟ 282(3))꯫',
            'ꯁꯦꯃꯗꯣꯛꯄ (rectification): ꯑꯣꯔꯗꯔ ꯅꯠꯇ꯭ꯔꯒ ꯈꯪꯍꯟꯕ ꯄꯥꯁ ꯇꯧꯈꯤꯕ ꯐꯥꯏꯅꯥꯟꯁꯤꯌꯜ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯆꯍꯤ ꯃꯔꯤ (ꯁꯦꯛꯁꯟ 287(8); ꯑꯔꯤꯕ 154)꯫',
        ]),
        ('ꯊꯥꯖꯕ ꯊꯝꯗ꯭ꯔꯤꯉꯩꯗ', [
            'ꯄꯦꯖ ꯑꯁꯤ ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27 ꯗꯒꯤ ꯃꯃꯥꯡꯒꯤꯗꯃꯛꯅꯤ꯫ ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤꯁꯤꯡꯒꯤꯗꯃꯛ ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯇ, 1961 ꯑꯃꯁꯨꯡ 2025 ꯒꯤ ꯑꯦꯛꯇꯀꯤ ꯍꯣꯡꯗꯣꯛꯄꯒꯤ ꯅꯤꯌꯃꯁꯤꯡ (ꯁꯦꯛꯁꯟ 536)ꯅ ꯂꯦꯞꯂꯤ: ꯆꯥꯔꯇꯔꯗ ꯑꯀꯥꯎꯟꯇꯦꯟꯠ ꯑꯃꯒ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
            'ꯑꯄꯤꯜ ꯅꯠꯇ꯭ꯔꯒ ꯀꯣꯔꯇꯀꯤ ꯑꯣꯔꯗꯔ, ꯅꯠꯇ꯭ꯔꯒ ꯑꯌꯥꯕ ꯄꯤꯕ ꯄꯦꯅꯦꯂꯒꯤ (Approving Panel) ꯌꯥꯊꯪ ꯄꯥꯡꯊꯣꯛꯅꯕ ꯅꯣꯇꯤꯁ ꯃꯇꯝ ꯑꯃꯠꯇꯗ ꯂꯥꯛꯄ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 283, ꯐꯥꯏꯅꯥꯟꯁ ꯑꯦꯛꯇ, 2026 ꯅ ꯍꯣꯡꯗꯣꯀꯈꯤ)꯫',
            'ꯑꯔꯣꯏꯕ ꯅꯨꯃꯤꯠ ꯀꯔꯝꯅ ꯃꯁꯤꯡ ꯊꯤꯒꯗꯒꯦ, ꯅꯣꯇꯤꯁꯀꯤ ꯀꯔꯤ ꯇꯔꯤꯛ ꯂꯧꯒꯗꯒꯦ, ꯑꯃꯁꯨꯡ ꯊꯦꯡꯅꯅ ꯂꯥꯀꯈꯤꯕ ꯅꯣꯇꯤꯁ ꯆꯠꯅꯕ ꯌꯥꯗꯕꯔ ꯍꯥꯌꯕ ꯑꯗꯨ ꯀꯣꯔꯇꯅ ꯂꯦꯞꯂꯤ꯫ ꯇꯔꯤꯛ ꯅꯛꯅꯔꯕꯗꯤ ꯆꯥꯔꯇꯔꯗ ꯑꯀꯥꯎꯟꯇꯦꯟꯠ ꯑꯃꯒ ꯎꯅꯕꯤꯌꯨ, ꯑꯃꯁꯨꯡ ꯄꯥꯎꯈꯨꯝ ꯃꯇꯝꯗ ꯄꯤꯕꯤꯌꯨ꯫',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟ',
    'Before 2026-27':
        '2026-27 ꯒꯤ ꯃꯃꯥꯡ',
    'The year the income was earned':
        'ꯁꯦꯟꯐꯪ ꯐꯪꯈꯤꯕ ꯆꯍꯤ',
    'Date you filed the return':
        'ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ',
    'Blank if you have not filed':
        'ꯐꯥꯏꯜ ꯇꯧꯗꯔꯕꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ',
    'The notice or order':
        'ꯅꯣꯇꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯑꯣꯔꯗꯔ',
    'What did you get?':
        'ꯅꯍꯥꯛꯅ ꯀꯔꯤ ꯐꯪꯈꯤꯕꯒꯦ?',
    'Nothing yet: show the dates':
        'ꯍꯧꯖꯤꯛ ꯐꯥꯑꯣꯕ ꯀꯔꯤꯁꯨ ꯂꯩꯇꯦ: ꯇꯔꯤꯀꯁꯤꯡ ꯎꯠꯄꯤꯌꯨ',
    'Intimation after processing (section 270(1))':
        'ꯄ꯭ꯔꯣꯁꯦꯁ ꯇꯧꯔꯕ ꯃꯇꯨꯡꯒꯤ ꯈꯪꯍꯟꯕ (ꯁꯦꯛꯁꯟ 270(1))',
    'Scrutiny notice (section 270(8))':
        'ꯊꯤꯖꯤꯟꯕꯒꯤ (scrutiny) ꯅꯣꯇꯤꯁ (ꯁꯦꯛꯁꯟ 270(8))',
    'Notice to show cause (section 281)':
        'ꯃꯔꯝ ꯇꯥꯛꯄꯒꯤ ꯅꯣꯇꯤꯁ (ꯁꯦꯛꯁꯟ 281)',
    'Notice about escaped income (section 280)':
        'ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪꯒꯤ ꯅꯣꯇꯤꯁ (ꯁꯦꯛꯁꯟ 280)',
    'Rectification order (section 287)':
        'ꯁꯦꯃꯗꯣꯛꯄꯒꯤ (rectification) ꯑꯣꯔꯗꯔ (ꯁꯦꯛꯁꯟ 287)',
    'Date on the notice or order':
        'ꯅꯣꯇꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯑꯣꯔꯗꯔꯒꯤ ꯇꯔꯤꯛ',
    'For a scrutiny notice, the date it was served on you':
        'ꯊꯤꯖꯤꯟꯕꯒꯤ ꯅꯣꯇꯤꯁꯀꯤꯗꯃꯛ, ꯃꯗꯨ ꯅꯍꯥꯛꯅ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ',
    'Escaped income named in the notice':
        'ꯅꯣꯇꯤꯁꯇ ꯍꯥꯌꯔꯤꯕ ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪ',
    'Blank if the notice does not say':
        'ꯅꯣꯇꯤꯁꯇ ꯌꯥꯎꯗ꯭ꯔꯕꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ',
    'Rectification':
        'ꯁꯦꯃꯗꯣꯛꯄ (rectification)',
    'Date of the order or intimation being corrected':
        'ꯁꯦꯃꯗꯣꯛꯂꯤꯕ ꯑꯣꯔꯗꯔ ꯅꯠꯇ꯭ꯔꯒ ꯈꯪꯍꯟꯕꯒꯤ ꯇꯔꯤꯛ',
    'Only for a rectification order':
        'ꯁꯦꯃꯗꯣꯛꯄꯒꯤ ꯑꯣꯔꯗꯔꯒꯤꯗꯃꯛ ꯈꯛ',
    'Time limits':
        'ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠꯁꯤꯡ',
    'Pick the tax year to see the time limits.':
        'ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠꯁꯤꯡ ꯌꯦꯡꯅꯕ ꯇꯦꯛꯁ ꯆꯍꯤ ꯈꯟꯕꯤꯌꯨ꯫',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'ꯄꯦꯖ ꯑꯁꯤꯅ ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27 ꯗꯒꯤ ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯇ, 2025 ꯒꯤ ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠꯁꯤꯡ ꯊꯤꯖꯤꯜꯂꯤ꯫ ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤꯒꯤꯗꯃꯛ ꯑꯔꯤꯕ ꯑꯦꯛꯇꯀꯤ ꯂꯤꯃꯤꯠꯁꯤꯡ ꯑꯃꯁꯨꯡ 2025 ꯒꯤ ꯑꯦꯛꯇꯀꯤ ꯍꯣꯡꯗꯣꯛꯄꯒꯤ ꯅꯤꯌꯃꯁꯤꯡ (ꯁꯦꯛꯁꯟ 536)ꯅ ꯂꯦꯞꯂꯤ: ꯆꯥꯔꯇꯔꯗ ꯑꯀꯥꯎꯟꯇꯦꯟꯠ ꯑꯃꯒ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'Pick the tax year.':
        'ꯇꯦꯛꯁ ꯆꯍꯤ ꯈꯟꯕꯤꯌꯨ꯫',
    'Check the dates.':
        'ꯇꯔꯤꯀꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'Amounts can’t be below zero.':
        'ꯁꯦꯜ ꯃꯁꯤꯡ ꯁꯨꯟꯌꯗꯒꯤ ꯍꯦꯟꯅ ꯌꯥꯃꯗ꯭ꯔꯕ ꯌꯥꯔꯣꯏ꯫',
    'Check the filing date: a return is filed after its tax year ends.':
        'ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ: ꯔꯤꯇꯔꯟ ꯑꯁꯤ ꯇꯦꯛꯁ ꯆꯍꯤ ꯂꯣꯏꯔꯕ ꯃꯇꯨꯡꯗ ꯐꯥꯏꯜ ꯇꯧꯏ꯫',
    'Enter the date on the notice or order.':
        'ꯅꯣꯇꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯑꯣꯔꯗꯔꯒꯤ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ: ꯈꯪꯍꯟꯕ ꯑꯃꯁꯨꯡ ꯊꯤꯖꯤꯟꯕꯒꯤ ꯅꯣꯇꯤꯁꯀꯤ ꯂꯤꯃꯤꯠ ꯃꯐꯝ ꯑꯗꯨꯗꯒꯤ ꯃꯁꯤꯡ ꯊꯤꯏ꯫',
    'Enter the date of the order or intimation being corrected.':
        'ꯁꯦꯃꯗꯣꯛꯂꯤꯕ ꯑꯣꯔꯗꯔ ꯅꯠꯇ꯭ꯔꯒ ꯈꯪꯍꯟꯕꯒꯤ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'ꯇꯔꯤꯀꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ: ꯅꯣꯇꯤꯁ ꯑꯁꯤ ꯔꯤꯇꯔꯟꯒꯤ ꯃꯇꯨꯡꯗ ꯂꯥꯀꯏ, ꯑꯃꯁꯨꯡ ꯁꯦꯃꯗꯣꯛꯄ ꯑꯁꯤ ꯃꯗꯨꯅ ꯁꯦꯃꯗꯣꯛꯂꯤꯕ ꯑꯣꯔꯗꯔꯒꯤ ꯃꯇꯨꯡꯗ꯫',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'ꯁꯦꯛꯁꯟ 270(4): ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯐꯥꯏꯅꯥꯟꯁꯤꯌꯜ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯊꯥ ꯃꯥꯄꯜ ꯃꯇꯨꯡꯗ ꯈꯪꯍꯟꯕ ꯑꯃꯠꯇ ꯂꯩꯇꯦ꯫',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'ꯁꯦꯛꯁꯟ 270(9): ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯐꯥꯏꯅꯥꯟꯁꯤꯌꯜ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯊꯥ ꯑꯍꯨꯝ ꯃꯇꯨꯡꯗ ꯊꯤꯖꯤꯟꯕꯒꯤ ꯅꯣꯇꯤꯁ ꯑꯃꯠꯇ ꯂꯩꯇꯦ꯫',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'ꯁꯦꯛꯁꯟ 287(8): ꯁꯦꯃꯗꯣꯛꯂꯤꯕ ꯑꯣꯔꯗꯔ ꯅꯠꯇ꯭ꯔꯒ ꯈꯪꯍꯟꯕꯒꯤ ꯐꯥꯏꯅꯥꯟꯁꯤꯌꯜ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯆꯍꯤ ꯃꯔꯤ ꯃꯇꯨꯡꯗ ꯁꯦꯃꯗꯣꯛꯄ ꯑꯃꯠꯇ ꯂꯩꯇꯦ꯫',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'ꯈꯣꯡꯊꯥꯡ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ, ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯇ, 2025 ꯅ ꯂꯦꯞꯂꯤꯕ ꯃꯇꯧꯗ꯫',
    'Days to spare':
        'ꯂꯦꯃꯍꯧꯔꯤꯕ ꯅꯨꯃꯤꯠ',
    'Days after the last date':
        'ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯇꯨꯡꯒꯤ ꯅꯨꯃꯤꯠ',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'ꯅꯣꯇꯤꯁꯅ ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯒꯤꯗꯃꯛ ꯄꯤꯕ ꯌꯥꯕ ꯈ꯭ꯕꯥꯏꯗꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯇꯔꯤꯛ (ꯁꯦꯛꯁꯟ 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'ꯅꯣꯇꯤꯁꯅ ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯒꯤꯗꯃꯛ ꯄꯤꯕ ꯌꯥꯕ ꯈ꯭ꯕꯥꯏꯗꯒꯤ ꯃꯇꯨꯡꯒꯤ ꯇꯔꯤꯛ (ꯁꯦꯛꯁꯟ 280(1)(c))',
    'Needs the filing date':
        'ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ ꯃꯊꯧ ꯇꯥꯏ',
    'Intimation after processing, last date (section 270(4))':
        'ꯄ꯭ꯔꯣꯁꯦꯁ ꯇꯧꯔꯕ ꯃꯇꯨꯡꯒꯤ ꯈꯪꯍꯟꯕ, ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ (ꯁꯦꯛꯁꯟ 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'ꯊꯤꯖꯤꯟꯕꯒꯤ ꯅꯣꯇꯤꯁ, ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ (ꯁꯦꯛꯁꯟ 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'ꯃꯔꯝ ꯇꯥꯛꯄꯒꯤ ꯅꯠꯇ꯭ꯔꯒ ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪꯒꯤ ꯅꯣꯇꯤꯁ, ꯃꯁꯤꯒꯤ ꯃꯃꯥꯡꯗ ꯅꯠꯇꯦ (ꯁꯦꯛꯁꯟ 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'ꯃꯔꯝ ꯇꯥꯛꯄꯒꯤ ꯅꯣꯇꯤꯁ, ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ (ꯁꯦꯛꯁꯟ 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'ꯃꯔꯝ ꯇꯥꯛꯄꯒꯤ ꯅꯣꯇꯤꯁ, ꯑꯆꯧꯕ ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪ (ꯁꯦꯛꯁꯟ 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪꯒꯤ ꯅꯣꯇꯤꯁ, ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ (ꯁꯦꯛꯁꯟ 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪꯒꯤ ꯅꯣꯇꯤꯁ, ꯑꯆꯧꯕ ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪ (ꯁꯦꯛꯁꯟ 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'ꯁꯦꯃꯗꯣꯛꯄ, ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ (ꯁꯦꯛꯁꯟ 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ ꯌꯥꯑꯣꯗꯅ ꯈꯪꯍꯟꯕ ꯑꯃꯁꯨꯡ ꯊꯤꯖꯤꯟꯕꯒꯤ ꯅꯣꯇꯤꯁꯀꯤ ꯂꯤꯃꯤꯠ ꯊꯤꯖꯤꯟꯕ ꯌꯥꯔꯣꯏ꯫',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'ꯑꯄꯤꯜ ꯅꯠꯇ꯭ꯔꯒ ꯀꯣꯔꯇꯀꯤ ꯑꯣꯔꯗꯔ, ꯅꯠꯇ꯭ꯔꯒ ꯑꯌꯥꯕ ꯄꯤꯕ ꯄꯦꯅꯦꯂꯒꯤ (Approving Panel) ꯌꯥꯊꯪ ꯄꯥꯡꯊꯣꯛꯅꯕ ꯅꯣꯇꯤꯁ ꯃꯇꯨꯡꯗꯁꯨ ꯂꯥꯛꯄ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 283, ꯐꯥꯏꯅꯥꯟꯁ ꯑꯦꯛꯇ, 2026 ꯅ ꯍꯣꯡꯗꯣꯀꯈꯤ)꯫',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'ꯅꯣꯇꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯑꯣꯔꯗꯔ ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠꯀꯤ ꯃꯄꯥꯟꯗ ꯂꯥꯀꯈꯤꯔꯕꯗꯤ, ꯄꯥꯎꯈꯨꯃꯗ ꯃꯗꯨ ꯏꯕꯤꯌꯨ, ꯑꯃꯁꯨꯡ ꯆꯥꯔꯇꯔꯗ ꯑꯀꯥꯎꯟꯇꯦꯟꯠ ꯑꯃꯗ ꯎꯠꯄꯤꯌꯨ: ꯄꯦꯖ ꯑꯁꯤ ꯑꯦꯛꯇꯀꯤ ꯈꯪꯖꯤꯟꯕꯅꯤ, ꯅꯍꯥꯛꯀꯤ ꯀꯦꯁꯀꯤ ꯋꯥꯔꯦꯞ ꯅꯠꯇꯦ꯫',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'ꯑꯦꯛꯇꯀꯤ ꯑꯩꯈꯣꯌꯒꯤ ꯈꯪꯖꯤꯟꯕꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ ꯃꯁꯤꯡ ꯊꯤꯔꯤ: ꯇꯦꯛꯁ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯆꯍꯤ ꯃꯔꯤ 31 ꯃꯥꯔꯆꯇ, ꯑꯃꯁꯨꯡ ꯆꯍꯤ ꯃꯔꯤ ꯊꯥ ꯑꯍꯨꯝ 30 ꯖꯨꯅꯗ ꯂꯣꯏꯏ꯫ ꯊꯤꯖꯤꯟꯕꯒꯤ ꯅꯣꯇꯤꯁꯇ ꯑꯦꯛꯇꯅ ꯅꯣꯇꯤꯁ ꯅꯍꯥꯛꯅ ꯐꯪꯈꯤꯕ ꯅꯨꯃꯤꯠ ꯃꯁꯤꯡ ꯊꯤꯏ; ꯑꯇꯣꯞꯄꯁꯤꯡꯗ ꯃꯗꯨ ꯊꯥꯈꯤꯕ ꯅꯨꯃꯤꯠ꯫',
    'Value':
        'ꯃꯃꯜ',
    'Notice explainer':
        'ꯅꯣꯇꯤꯁ ꯈꯉꯕ',
    'Appeal deadline and fee calculator':
        'ꯑꯄꯤꯂꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯐꯤ',
    'Intimation checker':
        'ꯈꯪꯍꯟꯕ (intimation) ꯌꯦꯡꯁꯤꯟꯕ',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'ꯇꯦꯛꯁ ꯆꯍꯤ $1$2$3 ꯒꯤ ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠꯁꯤꯡ'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠꯀꯤ ꯃꯅꯨꯡꯗ, ꯃꯗꯨ $1$2$3 ꯐꯥꯑꯣꯕ'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠꯀꯤ ꯃꯇꯨꯡꯗ, ꯃꯗꯨ $1$2$3 ꯗ ꯂꯣꯏꯈꯤ'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪ $1$2$3 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯔꯕꯗꯈꯛ ꯃꯇꯝꯗ'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'ꯑꯦꯛꯇꯅ ꯑꯌꯥꯕ ꯄꯤꯕꯒꯤ ꯃꯃꯥꯡꯗ: $1$2$3 ꯒꯤ ꯃꯃꯥꯡꯗ ꯅꯠꯇꯦ'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'ꯁꯦꯛꯁꯟ 282(2): ꯇꯦꯛꯁ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯆꯍꯤ ꯃꯔꯤ, ꯅꯠꯇ꯭ꯔꯒ ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪ $1 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯔꯕꯗꯤ ꯆꯍꯤ ꯇꯔꯨꯛ꯫'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'ꯁꯦꯛꯁꯟ 282(1): ꯇꯦꯛꯁ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯆꯍꯤ ꯃꯔꯤ ꯊꯥ ꯑꯍꯨꯝ, ꯅꯠꯇ꯭ꯔꯒ ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪ $1 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯔꯕꯗꯤ ꯆꯍꯤ ꯇꯔꯨꯛ ꯊꯥ ꯑꯍꯨꯝ꯫'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'ꯑꯆꯧꯕ ꯀꯥꯈꯤꯕ ꯁꯦꯟꯐꯪ ꯍꯥꯌꯕꯁꯤ $1 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯕꯅꯤ (ꯁꯦꯛꯁꯟ 282(1)(b) ꯑꯃꯁꯨꯡ (2)(b))꯫ ꯁꯦꯛꯁꯟ 280 ꯒꯤ ꯅꯣꯇꯤꯁꯀꯤꯗꯃꯛ ꯑꯣꯐꯤꯁꯔꯗ ꯃꯗꯨ ꯎꯠꯄ ꯂꯦꯃꯖꯥ ꯂꯥꯏꯔꯤꯛ, ꯗꯣꯀꯨꯃꯦꯟꯠ ꯅꯠꯇ꯭ꯔꯒ ꯈꯨꯠꯊꯥꯡꯁꯨ ꯂꯩꯒꯗꯕꯅꯤ꯫'),
    ('^(\\d+) days?$',
     'ꯅꯨꯃꯤꯠ $1'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
