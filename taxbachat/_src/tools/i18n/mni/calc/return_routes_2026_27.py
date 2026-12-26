"""mni page mni/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27ꯒꯤ ꯔꯤꯇꯔꯟ: ꯂꯝꯕꯤꯁꯤꯡ, ꯐꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ',
    title='2026-27ꯒꯤ ꯔꯤꯇꯔꯟ ꯀꯥꯈꯤꯕꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯑꯁꯣꯌꯕꯔꯥ? ꯂꯝꯕꯤꯁꯤꯡ, ꯐꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ' + " | " + C.SITE_NAME,
    desc='2026-27ꯒꯤ ꯔꯤꯇꯔꯟ ꯀꯥꯈꯤꯕꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯑꯁꯣꯌꯕꯔꯥ? ꯇꯔꯤꯛ ꯑꯃꯗ ꯌꯦꯡꯕꯤꯌꯨ: ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ, ꯊꯦꯡꯅ, ꯍꯣꯡꯗꯣꯛꯄ ꯑꯃꯁꯨꯡ ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟꯒꯤ ꯃꯇꯝ, ꯂꯦꯠ ꯐꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ꯫',
    blurb='2026-27ꯒꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯗ꯭ꯔꯤꯕꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯑꯁꯣꯌꯕ ꯐꯪꯂꯕꯔꯥ? ꯑꯦꯞꯔꯤꯜ 2027ꯗꯒꯤ ꯇꯔꯤꯛ ꯑꯃꯗ ꯍꯡꯗꯨꯅ ꯂꯩꯕ ꯂꯝꯕꯤꯁꯤꯡ: ꯊꯦꯡꯅ, ꯍꯣꯡꯗꯣꯛꯄ ꯅꯠꯇ꯭ꯔꯒ ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ, ꯐꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ꯫',
    h1='2026-27ꯒꯤ ꯔꯤꯇꯔꯟ ꯀꯥꯈꯤꯕꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯑꯁꯣꯌꯕꯔꯥ? ꯅꯍꯥꯛꯀꯤ ꯂꯝꯕꯤꯁꯤꯡ, ꯐꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ',
    lede='ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27 ꯑꯁꯤ ꯏꯅꯀꯝ-ꯇꯦꯛꯁ ꯑꯦꯛꯠ, 2025ꯒꯤ ꯃꯈꯥꯗꯒꯤ ꯑꯍꯥꯅꯕ ꯆꯍꯤꯅꯤ, ꯑꯃꯁꯨꯡ ꯃꯁꯤꯒꯤ ꯔꯤꯇꯔꯟ ꯑꯦꯞꯔꯤꯜ 2027ꯗꯒꯤ ꯐꯥꯏꯜ ꯇꯧꯕ ꯌꯥꯒꯅꯤ꯫ ꯅꯍꯥꯛꯀꯤ ꯏꯅꯀꯝ ꯀꯔꯝꯕ ꯃꯈꯂꯅꯣ, ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯔꯕꯔꯥ, ꯑꯃꯁꯨꯡ ꯃꯗꯨꯗ ꯍꯣꯡꯗꯣꯛꯄ ꯃꯊꯧ ꯇꯥꯕꯔꯥ ꯍꯥꯌꯕꯤꯌꯨ꯫ ꯇꯔꯤꯛ ꯑꯗꯨꯗ ꯍꯡꯗꯨꯅ ꯂꯩꯕ ꯂꯝꯕꯤ, ꯃꯁꯤꯒꯤ ꯑꯔꯣꯏꯕ ꯅꯨꯃꯤꯠ, ꯐꯤ ꯑꯃꯁꯨꯡ ꯄꯤꯗ꯭ꯔꯤꯕ ꯇꯦꯛꯁꯇ ꯏꯟꯇꯔꯦꯁꯠ ꯎꯒꯅꯤ꯫',
    small='ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27 ꯑꯃꯁꯨꯡ ꯃꯍꯧꯁꯥꯒꯤ ꯊꯧꯗꯣꯀꯁꯤꯡꯒꯤꯗꯃꯛ ꯈꯛ: ꯑꯦꯁꯦꯁꯃꯦꯟꯠ (assessment), ꯊꯤꯖꯤꯟꯕ ꯅꯠꯇ꯭ꯔꯒ ꯁꯔꯚꯦ ꯆꯠꯂꯤꯕ ꯆꯍꯤ ꯅꯠꯇꯦ, ꯑꯃꯁꯨꯡ ꯇ꯭ꯔꯥꯟꯁꯐꯔ ꯄ꯭ꯔꯥꯏꯁꯤꯡ ꯔꯤꯄꯣꯔꯠ ꯂꯩꯕ ꯊꯧꯗꯣꯛ ꯅꯠꯇꯦ꯫ ' + SHORT,
    secs=[
        ('2026-27ꯒꯤ ꯂꯝꯕꯤꯁꯤꯡ ꯑꯃꯁꯨꯡ ꯇꯔꯤꯀꯁꯤꯡ', [
            'ꯑꯍꯥꯅꯕ ꯔꯤꯇꯔꯟ (ꯁꯦꯛꯁꯟ 263(1)): 31 ꯖꯨꯂꯥꯏ 2027 ꯐꯥꯎꯕ; ꯑꯣꯗꯤꯠ ꯂꯩꯇꯕ ꯕꯤꯖꯤꯅꯦꯁꯀꯤ ꯏꯅꯀꯝ ꯂꯩꯔꯕꯗꯤ 31 ꯑꯒꯁꯠ 2027, ꯑꯣꯗꯤꯠ ꯂꯩꯔꯕꯗꯤ 31 ꯑꯣꯛꯇꯣꯕꯔ 2027꯫ ꯐꯤ ꯂꯩꯇꯦ꯫',
            'ꯊꯦꯡꯅ ꯔꯤꯇꯔꯟ (ꯁꯦꯛꯁꯟ 263(4)): 31 ꯗꯤꯁꯦꯝꯕꯔ 2027 ꯐꯥꯎꯕ, ꯍꯥꯌꯕꯗꯤ ꯇꯦꯛꯁ ꯆꯍꯤ ꯂꯣꯏꯔꯕꯗꯒꯤ ꯊꯥ ꯃꯥꯄꯜꯒꯤ ꯃꯅꯨꯡꯗ꯫ ꯂꯦꯠ ꯐꯤ: ꯑꯄꯨꯟꯕ ꯏꯅꯀꯝ ₹5 ꯂꯥꯈ ꯐꯥꯎꯕ ꯑꯣꯏꯔꯕꯗꯤ ₹1,000, ꯃꯗꯨꯗꯒꯤ ꯍꯦꯟꯔꯕꯗꯤ ₹5,000 (ꯁꯦꯛꯁꯟ 428(a)), ꯃꯁꯤꯒ ꯂꯣꯌꯅꯅ ꯄꯤꯗ꯭ꯔꯤꯕ ꯇꯦꯛꯁꯇ ꯊꯥ ꯈꯨꯗꯤꯡꯒꯤ 1% ꯏꯟꯇꯔꯦꯁꯠ (ꯁꯦꯛꯁꯟ 423)꯫',
            'ꯍꯣꯡꯗꯣꯛꯄ ꯔꯤꯇꯔꯟ (ꯁꯦꯛꯁꯟ 263(5), ꯐꯥꯏꯅꯥꯟꯁ ꯑꯦꯛꯠ, 2026ꯅ ꯍꯣꯡꯗꯣꯀꯈꯤꯕ): 31 ꯃꯥꯔꯆ 2028 ꯐꯥꯎꯕ, ꯍꯥꯌꯕꯗꯤ ꯇꯦꯛꯁ ꯆꯍꯤ ꯂꯣꯏꯔꯕꯗꯒꯤ ꯊꯥ ꯇꯔꯥꯅꯤꯊꯣꯏꯒꯤ ꯃꯅꯨꯡꯗ꯫ 31 ꯗꯤꯁꯦꯝꯕꯔ 2027ꯒꯤ ꯃꯇꯨꯡꯗ ꯐꯤ ꯑꯗꯨꯃꯛ ꯂꯩ (ꯁꯦꯛꯁꯟ 428(b))꯫',
            'ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ (ꯁꯦꯛꯁꯟ 263(6)): 31 ꯃꯥꯔꯆ 2032 ꯐꯥꯎꯕ, ꯃꯊꯪꯒꯤ ꯐꯥꯏꯅꯥꯟꯁꯤꯌꯜ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯊꯥ 48, ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯇꯀꯤ 25%ꯗꯒꯤ 70% ꯐꯥꯎꯕ ꯍꯦꯟꯕ ꯇꯦꯛꯁꯒ ꯂꯣꯌꯅꯅ꯫',
        ]),
        ('ꯀꯔꯝꯅ ꯁꯤꯖꯤꯟꯅꯒꯅꯤ', [
            'ꯅꯍꯥꯛꯀꯤ ꯏꯅꯀꯝꯒꯤ ꯃꯈꯜ ꯈꯅꯕꯤꯌꯨ, ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯔꯕꯔꯥ ꯑꯃꯁꯨꯡ ꯃꯗꯨꯗ ꯍꯣꯡꯗꯣꯛꯄ ꯃꯊꯧ ꯇꯥꯕꯔꯥ ꯍꯥꯌꯕꯤꯌꯨ꯫',
            'ꯄꯥꯝꯂꯕꯗꯤ ꯑꯄꯨꯟꯕ ꯏꯅꯀꯝ ꯑꯃꯁꯨꯡ ꯄꯤꯗ꯭ꯔꯤꯕ ꯇꯦꯛꯁ ꯍꯥꯞꯄꯤꯌꯨ: ꯏꯅꯀꯃꯅ ꯐꯤ ꯂꯦꯞꯄꯤ, ꯂꯦꯃꯍꯧꯔꯤꯕ ꯇꯦꯛꯁꯅ ꯏꯟꯇꯔꯦꯁꯠ꯫',
            'ꯇꯔꯤꯛ ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ ꯚꯥꯔꯠꯀꯤ ꯉꯁꯤꯒꯤ ꯇꯔꯤꯛ ꯂꯧꯏ; 31 ꯃꯥꯔꯆ 2027ꯒꯤ ꯃꯇꯨꯡꯒꯤ ꯇꯔꯤꯛ ꯑꯃꯥ ꯈꯅꯕꯥ ꯃꯇꯃꯗ ꯀꯔꯤ ꯍꯡꯗꯨꯅ ꯂꯩꯒꯅꯤ ꯌꯦꯡꯕꯤꯌꯨ꯫',
        ]),
        ('ꯅꯤꯡꯁꯤꯡꯕꯤꯌꯨ', [
            '2026-27ꯒꯤ ꯔꯤꯇꯔꯟ ꯇꯦꯛꯁ ꯆꯍꯤ ꯂꯣꯏꯔꯕꯒꯤ (31 ꯃꯥꯔꯆ 2027) ꯃꯇꯨꯡꯗ ꯈꯛ ꯐꯥꯏꯜ ꯇꯧꯕ ꯌꯥꯏ꯫ 25 ꯗꯤꯁꯦꯝꯕꯔ 2026 ꯐꯥꯎꯕ ꯄꯣꯔꯇꯦꯂꯗ 2026-27ꯒꯤ ꯐꯣꯔꯃꯁꯤꯡ ꯂꯥꯛꯂꯃꯗ꯭ꯔꯤ: ꯐꯥꯏꯜ ꯇꯧꯗ꯭ꯔꯤꯉꯩꯗ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯐꯤ ꯃꯐꯝ ꯑꯗꯨꯗ ꯌꯦꯡꯁꯤꯜꯂꯨ꯫',
            'ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯁꯦꯜ ꯑꯁꯤꯁꯤꯡ ꯑꯦꯛꯠ ꯑꯩꯈꯣꯌꯅ ꯈꯉꯕꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ ꯄꯥꯗꯨꯅ ꯄꯤꯈꯤꯕꯅꯤ꯫ ꯀꯔꯤꯒꯨꯝꯕ ꯔꯤꯇꯔꯟ ꯑꯃꯠꯇ ꯅꯨꯃꯤꯠ 30ꯒꯤ ꯃꯅꯨꯡꯗ ꯏ-ꯚꯦꯔꯤꯐꯥꯏ ꯇꯧꯔꯕꯗꯤ ꯈꯛ ꯃꯁꯤꯡ ꯊꯤꯕ꯫',
            'ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯀꯔꯤꯁꯨ ꯐꯥꯏꯜ ꯇꯧꯗꯦ, ꯊꯦꯡꯅꯕꯒꯤ ꯊꯧꯖꯥꯂꯒꯤ ꯋꯥꯔꯦꯞ ꯂꯧꯗꯦ, ꯑꯃꯁꯨꯡ ꯅꯣꯚꯦꯝꯕꯔ 30ꯒꯤ ꯇ꯭ꯔꯥꯟꯁꯐꯔ ꯄ꯭ꯔꯥꯏꯁꯤꯡ ꯊꯧꯗꯣꯀꯁꯤꯡ ꯌꯦꯡꯗꯦ꯫',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'ꯅꯍꯥꯛꯀꯤ 2026-27ꯒꯤ ꯔꯤꯇꯔꯟ',
    'Your income':
        'ꯅꯍꯥꯛꯀꯤ ꯏꯅꯀꯝ',
    'Salary, pension or other income':
        'ꯁꯦꯟꯊꯣꯛ, ꯄꯦꯟꯁꯟ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯏꯅꯀꯝ',
    'Business, no audit':
        'ꯕꯤꯖꯤꯅꯦꯁ, ꯑꯣꯗꯤꯠ ꯂꯩꯇꯦ',
    'Accounts audited':
        'ꯑꯦꯀꯥꯎꯟꯇꯀꯤ ꯑꯣꯗꯤꯠ ꯂꯩ',
    'Filed your 2026-27 return?':
        '2026-27ꯒꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯔꯕꯔꯥ?',
    'Not yet':
        'ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯅꯠꯇꯦ',
    'If filed: need to change something?':
        'ꯐꯥꯏꯜ ꯇꯧꯔꯕꯗꯤ: ꯀꯔꯤꯒꯨꯝꯕ ꯍꯣꯡꯗꯣꯛꯀꯗꯕꯔꯥ?',
    'Correct a mistake or add income':
        'ꯑꯁꯣꯌꯕ ꯁꯦꯃꯗꯣꯛꯀꯗꯕ ꯅꯠꯇ꯭ꯔꯒ ꯏꯅꯀꯝ ꯍꯥꯄꯆꯤꯟꯒꯗꯕ',
    'Fee and interest':
        'ꯐꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ',
    'Total income for 2026-27':
        '2026-27ꯒꯤ ꯑꯄꯨꯟꯕ ꯏꯅꯀꯝ',
    'Tax unpaid at the due date':
        'ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛꯇ ꯄꯤꯗ꯭ꯔꯤꯕ ꯇꯦꯛꯁ',
    'Your tax less TDS and advance tax':
        'ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯇꯒꯤ TDS ꯑꯃꯁꯨꯡ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯂꯧꯊꯣꯛꯇꯨꯅ',
    'Check another date':
        'ꯑꯇꯣꯞꯄ ꯇꯔꯤꯛ ꯑꯃꯥ ꯌꯦꯡꯕꯤꯌꯨ',
    'Blank is today; pick a date to plan ahead':
        'ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ ꯉꯁꯤ; ꯃꯃꯥꯡꯗ ꯊꯧꯔꯥꯡ ꯇꯧꯅꯕ ꯇꯔꯤꯛ ꯈꯅꯕꯤꯌꯨ',
    'Your routes':
        'ꯅꯍꯥꯛꯀꯤ ꯂꯝꯕꯤꯁꯤꯡ',
    'Choose whether you filed your 2026-27 return.':
        'ꯅꯍꯥꯛꯅ 2026-27ꯒꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯔꯕꯔꯥ ꯈꯅꯕꯤꯌꯨ꯫',
    'Work out the late fee and interest':
        'ꯂꯦꯠ ꯐꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯊꯤꯕꯤꯌꯨ',
    'Work out the tax on an updated return':
        'ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟꯗ ꯇꯦꯛꯁ ꯊꯤꯕꯤꯌꯨ',
    '1 day left':
        'ꯅꯨꯃꯤꯠ 1 ꯂꯦꯃꯍꯧꯔꯤ',
    'today is the last day':
        'ꯉꯁꯤ ꯑꯔꯣꯏꯕ ꯅꯨꯃꯤꯠꯅꯤ',
    'Every window for 2026-27 has closed.':
        '2026-27ꯒꯤ ꯂꯝꯕꯤ ꯄꯨꯝꯅꯃꯛ ꯊꯤꯡꯖꯤꯜꯂꯦ꯫',
    'Enter the tax unpaid at the due date to see the interest.':
        'ꯏꯟꯇꯔꯦꯁꯠ ꯌꯦꯡꯅꯕ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛꯇ ꯄꯤꯗ꯭ꯔꯤꯕ ꯇꯦꯛꯁ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟꯅ ꯏꯅꯀꯝ ꯅꯠꯇ꯭ꯔꯒ ꯇꯦꯛꯁ ꯍꯥꯄꯆꯤꯟꯕ ꯈꯛ ꯌꯥꯏ꯫ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯅꯒꯗꯕ ꯑꯁꯣꯌꯕ ꯑꯗꯨ ꯃꯁꯤꯒꯨꯝꯅ ꯁꯦꯃꯗꯣꯛꯄ ꯌꯥꯗꯦ꯫',
    'Route':
        'ꯂꯝꯕꯤ',
    'On this date':
        'ꯇꯔꯤꯛ ꯑꯁꯤꯗ',
    'Cost':
        'ꯁꯦꯜ ꯊꯥꯗꯕ',
    'Original return':
        'ꯑꯍꯥꯅꯕ ꯔꯤꯇꯔꯟ',
    'Belated return (not filed)':
        'ꯊꯦꯡꯅ ꯔꯤꯇꯔꯟ (ꯐꯥꯏꯜ ꯇꯧꯗ꯭ꯔꯤꯕ)',
    'Revised return (filed)':
        'ꯍꯣꯡꯗꯣꯛꯄ ꯔꯤꯇꯔꯟ (ꯐꯥꯏꯜ ꯇꯧꯔꯕ)',
    'Updated return':
        'ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ',
    'No fee':
        'ꯐꯤ ꯂꯩꯇꯦ',
    'Fee by income':
        'ꯏꯅꯀꯝꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ ꯐꯤ',
    'Fee by income, plus interest':
        'ꯏꯅꯀꯝꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ ꯐꯤ, ꯏꯟꯇꯔꯦꯁꯠꯁꯨ',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'ꯃꯁꯤꯅ ꯐꯤ $1 ꯑꯣꯏꯒꯅꯤ ꯅꯠꯇ꯭ꯔꯒ $2 ꯑꯣꯏꯒꯅꯤ ꯂꯦꯞꯄꯤ'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 ꯐꯥꯎꯕ ꯏꯅꯀꯃꯗ $1 ꯑꯃꯁꯨꯡ ꯃꯗꯨꯗꯒꯤ ꯍꯦꯟꯔꯕꯗꯤ $3 (ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕ ꯃꯊꯧ ꯇꯥꯗ꯭ꯔꯕꯗꯤ ꯐꯤ ꯂꯩꯇꯦ)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 ꯐꯥꯎꯕ ꯏꯅꯀꯃꯗ $1 ꯑꯃꯁꯨꯡ ꯃꯗꯨꯗꯒꯤ ꯍꯦꯟꯔꯕꯗꯤ $3'),
    ('^(\\d+) days left$',
     'ꯅꯨꯃꯤꯠ $1 ꯂꯦꯃꯍꯧꯔꯤ'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'ꯐꯥꯏꯜ ꯇꯧꯒꯗꯕ ꯀꯔꯤꯁꯨ ꯂꯩꯇꯦ: $1ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟ ꯃꯇꯧ ꯑꯗꯨꯃꯛꯇ ꯂꯩꯒꯅꯤ$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27ꯒꯤ ꯂꯝꯕꯤ ꯄꯨꯝꯅꯃꯛ ꯊꯤꯡꯖꯤꯜꯂꯦ: $1ꯆꯥꯔꯇꯔꯗ ꯑꯦꯀꯥꯎꯟꯇꯦꯟꯇꯀꯥ ꯋꯥꯔꯤ ꯁꯥꯅꯕꯤꯌꯨ$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27 $1ꯗ ꯂꯣꯏ: $2ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟ $3 ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯒꯗꯕꯅꯤ$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟ $1 ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯒꯗꯕꯅꯤ: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'ꯊꯦꯡꯅ ꯔꯤꯇꯔꯟ $1 ꯐꯥꯎꯕ ꯍꯡꯗꯨꯅ ꯂꯩ: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'ꯊꯦꯡꯅ ꯔꯤꯇꯔꯟꯒꯤ ꯃꯇꯝ $1ꯗ ꯂꯣꯏꯈꯔꯦ: $2ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ ꯅꯠꯇ꯭ꯔꯒ ꯊꯦꯡꯅꯕꯒꯤ ꯊꯧꯖꯥꯜ$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟ ꯍꯣꯡꯗꯣꯀꯎ: $1$2 ꯐꯥꯎꯕ ꯍꯡꯗꯨꯅ ꯂꯩ$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'ꯍꯣꯡꯗꯣꯛꯄꯒꯤ ꯃꯇꯝ $1ꯗ ꯂꯣꯏꯈꯔꯦ: $2ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27ꯒꯤ ꯔꯤꯇꯔꯟ ꯇꯦꯛꯁ ꯆꯍꯤ ꯂꯣꯏꯔꯕꯒꯤ ꯃꯇꯨꯡꯗ, ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯦꯂꯗ ꯃꯁꯤꯒꯤ ꯐꯣꯔꯃꯁꯤꯡ ꯂꯥꯛꯂꯕꯥ ꯃꯇꯃꯗ ꯈꯛ ꯐꯥꯏꯜ ꯇꯧꯕ ꯌꯥꯏ꯫ $1 ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯔꯕꯗꯤ ꯂꯦꯠ ꯐꯤꯁꯨ ꯂꯩꯔꯣꯏ, ꯊꯦꯡꯅꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯁꯨ ꯂꯩꯔꯣꯏ꯫'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯔꯕꯗꯤ ꯂꯦꯠ ꯐꯤꯁꯨ ꯂꯩꯔꯣꯏ, ꯊꯦꯡꯅꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯁꯨ ꯂꯩꯔꯣꯏ꯫'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ $1 ꯑꯣꯏꯔꯝꯃꯤ꯫ ꯍꯧꯖꯤꯛ ꯐꯥꯏꯜ ꯇꯧꯕ ꯔꯤꯇꯔꯟꯗ $2 ꯂꯦꯠ ꯐꯤ (ꯁꯦꯛꯁꯟ 428(a)) ꯂꯩ, ꯑꯃꯁꯨꯡ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛꯇ ꯄꯤꯗ꯭ꯔꯤꯕ ꯇꯦꯛꯁꯇ ꯊꯥ ꯈꯨꯗꯤꯡ ꯅꯠꯇ꯭ꯔꯒ ꯊꯥꯒꯤ ꯁꯔꯨꯛ ꯈꯨꯗꯤꯡꯗ $3 ꯏꯟꯇꯔꯦꯁꯠ (ꯁꯦꯛꯁꯟ 423)꯫ $4ꯂꯦꯠ ꯐꯥꯏꯂꯤꯡ ꯐꯤ ꯀꯦꯜꯀꯨꯂꯦꯇꯔ$5 ꯌꯦꯡꯕꯤꯌꯨ꯫'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27ꯒꯤ ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ (ꯁꯦꯛꯁꯟ 263(6)) $1 ꯐꯥꯎꯕ ꯍꯡꯗꯨꯅ ꯂꯩ꯫ ꯃꯁꯤꯗ ꯇꯦꯛꯁ ꯍꯦꯅꯒꯠꯀꯗꯕꯅꯤ: ꯃꯁꯤꯅ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯅꯕ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯐꯟꯗ ꯍꯦꯅꯒꯠꯍꯅꯕ ꯌꯥꯗꯦ, ꯑꯃꯁꯨꯡ ꯆꯍꯤ ꯑꯃꯗ ꯑꯃꯈꯛ ꯂꯩ꯫ $2 ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯔꯕꯗꯤ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯇꯀꯤ $3 ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯂꯩ (ꯁꯦꯛꯁꯟ 267(5))꯫ $4ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ ꯀꯦꯜꯀꯨꯂꯦꯇꯔ$5 ꯌꯦꯡꯕꯤꯌꯨ꯫'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'ꯊꯦꯡꯅꯕꯒꯤ ꯊꯧꯖꯥꯂꯒꯤ ꯃꯇꯨꯡꯗ ꯔꯤꯇꯔꯟ: ꯔꯤꯐꯟꯗ ꯂꯧꯒꯗꯕ ꯅꯠꯇ꯭ꯔꯒ ꯃꯥꯡꯈꯤꯕ ꯃꯃꯥꯡꯗ ꯄꯨꯊꯣꯛꯀꯗꯕ ꯂꯩꯔꯒ, ꯑꯁꯦꯡꯕ ꯑꯋꯥꯕ ꯂꯩꯔꯕꯗꯤ, ꯅꯍꯥꯛꯅ ꯊꯦꯡꯅꯕꯒꯤ ꯊꯧꯖꯥꯜ (condonation) ꯍꯥꯌꯖꯕ ꯌꯥꯏ ꯑꯃꯁꯨꯡ ꯌꯥꯕꯤꯔꯕꯒꯤ ꯃꯇꯨꯡꯗ ꯈꯛ ꯐꯥꯏꯜ ꯇꯧꯕ ꯌꯥꯏ꯫ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯂꯤꯡ ꯒꯥꯏꯗꯇ $1ꯊꯦꯡꯅꯕꯒꯤ ꯊꯧꯖꯥꯂꯒꯤ ꯃꯇꯨꯡꯗ ꯐꯥꯏꯂꯤꯡ$2 ꯌꯦꯡꯕꯤꯌꯨ꯫'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 ꯐꯥꯎꯕ ꯍꯣꯡꯗꯣꯛꯂꯕꯗꯤ ꯐꯤ ꯂꯩꯇꯦ; ꯃꯁꯤ ꯇꯦꯛꯁ ꯆꯍꯤ ꯂꯣꯏꯔꯕꯗꯒꯤ ꯊꯥ ꯃꯥꯄꯜꯒꯤ ꯇꯔꯤꯛꯅꯤ꯫ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ ꯐꯤ $2 (ꯁꯦꯛꯁꯟ 428(b))꯫'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1ꯒꯤ ꯃꯇꯨꯡꯗ, ꯍꯥꯌꯕꯗꯤ ꯇꯦꯛꯁ ꯆꯍꯤ ꯂꯣꯏꯔꯕꯗꯒꯤ ꯊꯥ ꯃꯥꯄꯜꯒꯤ ꯃꯇꯨꯡꯗ, ꯍꯣꯡꯗꯣꯛꯄ ꯔꯤꯇꯔꯟꯗ $2 ꯐꯤ ꯂꯩ (ꯁꯦꯛꯁꯟ 428(b))꯫'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'ꯍꯣꯡꯗꯣꯛꯄ ꯔꯤꯇꯔꯟꯅ ꯅꯍꯥꯛꯅ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯔꯤꯇꯔꯟꯒꯤ ꯃꯍꯨꯠ ꯁꯤꯟꯏ: ꯏꯅꯀꯝ, ꯀꯟꯗꯣꯛꯄꯁꯤꯡ, TDS ꯀ꯭ꯔꯦꯗꯤꯠ ꯅꯠꯇ꯭ꯔꯒ ꯑꯀꯨꯞꯄ ꯃꯔꯣꯜ꯫ $1ꯍꯣꯡꯗꯣꯛꯄ ꯔꯤꯇꯔꯟ ꯌꯦꯡꯁꯤꯟꯕ$2 ꯌꯦꯡꯕꯤꯌꯨ꯫'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'ꯑꯁꯣꯌꯕ ꯑꯃꯥ ꯐꯪꯂꯕꯗꯤ ꯍꯣꯡꯗꯣꯛꯄ ꯔꯤꯇꯔꯟ $1 ꯐꯥꯎꯕ ꯍꯡꯗꯨꯅ ꯂꯩ꯫ $2ꯍꯣꯡꯗꯣꯛꯄ ꯔꯤꯇꯔꯟ ꯌꯦꯡꯁꯤꯟꯕ$3 ꯌꯦꯡꯕꯤꯌꯨ꯫'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ꯍꯣꯡꯗꯣꯛꯄꯒꯤ ꯃꯇꯝ $1ꯗ ꯂꯣꯏꯈꯔꯦ꯫ ꯀꯥꯈꯤꯕ ꯏꯅꯀꯝ ꯐꯪꯂꯕꯗꯤ ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ $2 ꯐꯥꯎꯕ ꯍꯡꯗꯨꯅ ꯂꯩ꯫'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟꯒꯤ ꯃꯇꯝ $1 ꯐꯥꯎꯕ ꯂꯩꯔꯝꯃꯤ꯫ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗꯁꯨ ꯗꯤꯄꯥꯔꯇꯃꯦꯟꯇꯅ ꯑꯃꯨꯛ ꯍꯟꯅ ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯇꯧꯕ ꯌꯥꯏ꯫'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'ꯇꯔꯤꯛ ꯀꯥꯔꯕꯗꯤ ꯊꯦꯡꯅ ꯔꯤꯇꯔꯟ $1 ꯐꯥꯎꯕ ꯍꯡꯗꯨꯅ ꯂꯩ, $2 ꯂꯦꯠ ꯐꯤ (ꯁꯦꯛꯁꯟ 428(a)) ꯑꯃꯁꯨꯡ ꯄꯤꯗ꯭ꯔꯤꯕ ꯇꯦꯛꯁꯇ ꯊꯥ ꯈꯨꯗꯤꯡꯒꯤ $3 ꯏꯟꯇꯔꯦꯁꯠ (ꯁꯦꯛꯁꯟ 423)ꯒ ꯂꯣꯌꯅꯅ꯫'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ꯂꯦꯃꯍꯧꯔꯤꯕ ꯇꯦꯛꯁꯇ ꯏꯟꯇꯔꯦꯁꯠ: $4 ꯐꯥꯎꯕ ꯊꯥ $3ꯒꯤ $2, ꯑꯃꯁꯨꯡ $6ꯗ ꯐꯥꯏꯜ ꯇꯧꯔꯕꯗꯤ $5꯫'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 ꯐꯥꯎꯕ ꯍꯡꯗꯨꯅ ꯂꯩ (ꯐꯥꯏꯜ ꯇꯧꯔꯕ ꯔꯤꯇꯔꯟꯒꯤ ꯃꯇꯨꯡꯗ ꯌꯥꯝꯅ $2ꯒꯤ ꯃꯊꯪꯒꯤ ꯅꯨꯃꯤꯠꯇꯒꯤ ꯈꯛ ꯑꯣꯏꯒꯅꯤ: ꯄꯣꯔꯇꯦꯂꯗ ꯌꯦꯡꯕꯤꯌꯨ)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ꯐꯥꯎꯕ ꯍꯡꯗꯨꯅ ꯂꯩ'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1ꯗꯒꯤ ꯊꯤꯡꯖꯤꯜꯂꯦ'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1ꯒꯤ ꯃꯊꯪꯒꯤ ꯅꯨꯃꯤꯠꯇꯒꯤ'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 ꯐꯤ, ꯏꯟꯇꯔꯦꯁꯠꯁꯨ'),
    ('^(₹[\\d,]+) fee$',
     '$1 ꯐꯤ'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ꯐꯥꯎꯕ ꯐꯤ ꯂꯩꯇꯦ'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1ꯗꯒꯤ $2 ꯐꯥꯎꯕ ꯍꯦꯟꯕ ꯇꯦꯛꯁ'),
    ('^(\\d+%) more tax$',
     '$1 ꯍꯦꯟꯕ ꯇꯦꯛꯁ'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1ꯒꯤ ꯇꯔꯤꯛꯇ ꯌꯦꯡꯁꯤꯟꯈꯤꯕ꯫ ꯀꯔꯤꯒꯨꯝꯕ ꯔꯤꯇꯔꯟ ꯑꯃꯠꯇ ꯅꯨꯃꯤꯠ $2ꯒꯤ ꯃꯅꯨꯡꯗ ꯏ-ꯚꯦꯔꯤꯐꯥꯏ ꯇꯧꯕꯤꯌꯨ, ꯅꯠꯇ꯭ꯔꯕꯗꯤ ꯃꯗꯨ ꯐꯥꯏꯜ ꯇꯧꯗ꯭ꯔꯤꯕ ꯍꯥꯌꯅ ꯂꯧꯒꯅꯤ꯫ ꯃꯁꯤ ꯈꯉꯍꯟꯕꯅꯤ, ꯄꯥꯎꯇꯥꯛ ꯅꯠꯇꯦ: ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯆꯠꯂꯤꯕ ꯆꯍꯤꯒꯤꯗꯃꯛ ꯆꯥꯔꯇꯔꯗ ꯑꯦꯀꯥꯎꯟꯇꯦꯟꯇꯗ ꯍꯪꯕꯤꯌꯨ꯫'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27ꯒꯤ ꯔꯤꯇꯔꯟꯒꯤꯗꯃꯛ ꯑꯩꯒꯤ ꯂꯝꯕꯤꯁꯤꯡ: $1'),
]
