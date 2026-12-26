"""mni page mni/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='ꯑꯂꯇꯔꯅꯦꯠ ꯃꯤꯅꯤꯃꯝ ꯇꯦꯛꯁ (AMT) ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ',
    title='ꯑꯂꯇꯔꯅꯦꯠ ꯃꯤꯅꯤꯃꯝ ꯇꯦꯛꯁ (AMT) ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ: ꯐꯔꯝ, LLP ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄꯁꯤꯡꯒꯤꯗꯃꯛ' + " | " + C.SITE_NAME,
    desc='ꯁꯦꯛꯁꯟ 206(2) ꯃꯇꯨꯡ ꯏꯟꯅ 2026-27ꯒꯤ ꯑꯂꯇꯔꯅꯦꯠ ꯃꯤꯅꯤꯃꯝ ꯇꯦꯛꯁ: ꯑꯦꯗꯖꯁ꯭ꯠ ꯇꯧꯔꯕ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ, ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁꯒ ꯆꯥꯡꯗꯝꯅꯕ, ꯑꯃꯁꯨꯡ ꯃꯥꯡꯗ ꯄꯨꯊꯣꯛꯄ ꯀ꯭ꯔꯦꯗꯤꯠ꯫',
    blurb='ꯄ꯭ꯔꯐꯤꯠꯇ ꯗꯤꯗꯦꯛꯁꯟ ꯂꯧꯕ ꯐꯔꯝ, LLP, ꯀꯣ-ꯑꯣꯄꯔꯦꯇꯤꯚ ꯁꯣꯁꯥꯏꯇꯤ ꯅꯠꯇ꯭ꯔꯒ ꯃꯤꯑꯣꯏ ꯑꯃꯒꯤꯗꯃꯛ: ꯑꯂꯇꯔꯅꯦꯠ ꯃꯤꯅꯤꯃꯝ ꯇꯦꯛꯁ, ꯃꯁꯤ ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁꯇꯒꯤ ꯍꯦꯟꯕꯔꯥ, ꯑꯃꯁꯨꯡ ꯃꯥꯡꯗ ꯆꯠꯂꯤꯕ ꯀ꯭ꯔꯦꯗꯤꯠ꯫',
    h1='ꯑꯂꯇꯔꯅꯦꯠ ꯃꯤꯅꯤꯃꯝ ꯇꯦꯛꯁ (AMT) ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ',
    lede='ꯄ꯭ꯔꯐꯤꯠꯇ ꯗꯤꯗꯦꯛꯁꯟ ꯂꯧꯕ ꯐꯔꯝ, LLP, ꯀꯣ-ꯑꯣꯄꯔꯦꯇꯤꯚ ꯁꯣꯁꯥꯏꯇꯤ ꯅꯠꯇ꯭ꯔꯒ ꯃꯤꯑꯣꯏ ꯑꯃꯅ ꯑꯦꯗꯖꯁ꯭ꯠ ꯇꯧꯔꯕ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝꯒꯤ ꯌꯥꯝꯗ꯭ꯔꯕꯗ {rate} ꯇꯦꯛꯁ ꯄꯤꯒꯗꯕꯅꯤ꯫ ꯆꯍꯤꯒꯤ ꯃꯁꯤꯡꯁꯤꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ ꯑꯃꯁꯨꯡ AMT ꯑꯁꯤ ꯅꯍꯥꯛꯀꯤ ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁꯇꯒꯤ ꯍꯦꯟꯕꯔꯥ, ꯑꯃꯁꯨꯡ ꯀ꯭ꯔꯦꯗꯤꯠ ꯀꯌꯥ ꯂꯦꯝꯂꯤꯕꯒꯦ ꯌꯦꯡꯕꯤꯌꯨ꯫'.format(**R),
    small='ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27, ꯂꯩꯃꯤꯟꯅꯔꯤꯕ ꯃꯤ, ꯏꯟꯀꯝ ꯄꯨꯝꯅꯃꯛ ꯃꯔꯨꯑꯣꯏꯕ ꯔꯦꯠꯇ (ꯑꯈꯟꯅꯕ ꯔꯦꯠꯀꯤ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ ꯅꯠꯇꯦ), ꯑꯃꯁꯨꯡ ꯃꯄꯥꯟ ꯂꯩꯕꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯀ꯭ꯔꯦꯗꯤꯠ ꯂꯩꯇꯦ꯫ ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ AMT ꯑꯅꯤꯃꯛꯇ ꯁꯔꯆꯥꯔꯖ (ꯃꯥꯔꯖꯤꯅꯦꯜ ꯔꯤꯂꯤꯐꯒ ꯂꯣꯌꯅꯅ) ꯑꯃꯁꯨꯡ ꯁꯦꯁ ꯌꯥꯎꯍꯜꯂꯦ, ꯔꯤꯇꯔꯟ ꯐꯣꯔꯃꯁꯤꯡꯗ ꯇꯧꯔꯛꯂꯤꯕꯒꯨꯝꯅ; ꯆꯥꯔꯇꯔꯗ ꯑꯦꯀꯥꯎꯟꯇꯦꯟꯇꯀꯥ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫' + ' ' + SHORT,
    secs=[
        ('ꯃꯁꯤ ꯀꯔꯝꯅ ꯊꯕꯛ ꯇꯧꯕꯒꯦ', [
            'ꯑꯦꯗꯖꯁ꯭ꯠ ꯇꯧꯔꯕ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ: ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ, ꯃꯗꯨꯗ ꯁꯦꯛꯁꯟ 138 ꯗꯒꯤ 152 ꯐꯥꯎꯕꯒꯤ (149 ꯅꯠꯇꯦ) ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ ꯍꯥꯄꯆꯤꯟꯗꯨꯅ, ꯑꯃꯁꯨꯡ ꯁꯦꯛꯁꯟ 46ꯒꯤ ꯗꯤꯗꯦꯛꯁꯟꯗꯒꯤ ꯑꯦꯁꯦꯠꯁꯤꯡ ꯑꯗꯨꯅ ꯐꯪꯒꯗꯧꯔꯝꯕ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯀꯛꯊꯣꯛꯇꯨꯅ (ꯁꯦꯛꯁꯟ 206(2)(b)(i))꯫',
            'AMT: ꯑꯦꯗꯖꯁ꯭ꯠ ꯇꯧꯔꯕ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝꯒꯤ {rate}; ꯀꯣ-ꯑꯣꯄꯔꯦꯇꯤꯚ ꯁꯣꯁꯥꯏꯇꯤꯒꯤꯗꯃꯛ {coop}, ꯑꯃꯁꯨꯡ ꯍꯣꯡꯗꯣꯛꯄ ꯌꯥꯕ ꯐꯣꯔꯦꯟ ꯑꯦꯛꯁꯆꯦꯟꯖꯗ ꯈꯛꯇ ꯁꯦꯜ ꯐꯪꯕ IFSC ꯌꯨꯅꯤꯠꯀꯤꯗꯃꯛ {ifsc}꯫ ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁꯒꯨꯝꯅ ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯁꯦꯁ ꯍꯥꯄꯆꯤꯜꯂꯤ꯫'.format(**R),
            'ꯀꯔꯤ ꯄꯤꯒꯅꯤ: ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ AMT ꯗꯒꯤ ꯍꯟꯊꯔꯕꯗꯤ ꯅꯍꯥꯛꯅ AMT ꯄꯤꯒꯅꯤ (ꯁꯦꯛꯁꯟ 206(2)(a))꯫',
            'ꯀ꯭ꯔꯦꯗꯤꯠ: ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁꯇꯒꯤ ꯍꯦꯟꯅ ꯄꯤꯈꯤꯕ AMT ꯑꯗꯨ ꯀ꯭ꯔꯦꯗꯤꯠ ꯑꯣꯏꯔꯛꯏ꯫ ꯃꯇꯨꯡꯒꯤ ꯆꯍꯤ ꯑꯃꯗ ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ AMT ꯗꯒꯤ ꯍꯦꯟꯂꯀꯄꯥ ꯃꯇꯃꯗ, ꯈꯦꯟꯅꯕ ꯑꯗꯨ ꯐꯥꯎꯕ ꯃꯁꯤ ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯏ, ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯦꯟꯅ {yrs} ꯇꯦꯛꯁ ꯆꯍꯤ ꯐꯥꯎꯕ꯫ ꯃꯁꯤꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯐꯪꯗꯦ꯫'.format(**R),
        ]),
        ('ꯃꯁꯤ ꯀꯅꯥꯗ ꯆꯠꯅꯗꯦ', [
            'ꯁꯦꯛꯁꯟ 138 ꯗꯒꯤ 152 ꯐꯥꯎꯕ (149 ꯅꯠꯇꯅꯕ) ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯛꯁꯟ 46 ꯃꯈꯥꯗ ꯗꯤꯗꯦꯛꯁꯟ ꯑꯃꯠꯇ ꯂꯧꯗꯕꯁꯤꯡ꯫',
            'ꯑꯅꯧꯕ ꯇꯦꯛꯁ ꯔꯦꯖꯤꯝ (ꯁꯦꯛꯁꯟ 202), ꯑꯃꯁꯨꯡ ꯁꯦꯛꯁꯟ 203 ꯅꯠꯇ꯭ꯔꯒ 204ꯒꯤ ꯔꯦꯠ ꯈꯅꯈꯤꯕ ꯀꯣ-ꯑꯣꯄꯔꯦꯇꯤꯚ ꯁꯣꯁꯥꯏꯇꯤ (ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯑꯁꯤꯅ ꯁꯣꯁꯥꯏꯇꯤꯕꯨ ꯃꯔꯨꯑꯣꯏꯕ ꯔꯦꯠꯇ ꯂꯧꯏ)꯫',
            'ꯑꯦꯗꯖꯁ꯭ꯠ ꯇꯧꯔꯕ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ {free} ꯐꯥꯎꯕ ꯂꯩꯕ ꯃꯤꯑꯣꯏ ꯅꯠꯇ꯭ꯔꯒ HUF꯫'.format(**R),
            'ꯀꯝꯄꯅꯤꯁꯤꯡ: ꯃꯈꯣꯌꯗ ꯃꯁꯤꯒꯤ ꯃꯍꯨꯠꯇ ꯕꯨꯛ ꯄ꯭ꯔꯐꯤꯠꯇ ꯃꯤꯅꯤꯃꯝ ꯑꯂꯇꯔꯅꯦꯠ ꯇꯦꯛꯁ (MAT) ꯂꯩ (ꯁꯦꯛꯁꯟ 206(1))꯫',
        ]),
        ('ꯋꯥꯍꯪꯁꯤꯡ', [
            'LLP ꯅ ꯀꯔꯤꯒꯤ AMT ꯄꯤꯒꯅꯤ? ꯁ꯭ꯇꯥꯔꯠꯑꯞ ꯗꯤꯗꯦꯛꯁꯟ (ꯁꯦꯛꯁꯟ 140) ꯂꯧꯕ LLP ꯒꯤ ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ AMT ꯗꯒꯤ ꯌꯥꯝꯅ ꯍꯟꯊꯔꯛꯄ ꯌꯥꯏ꯫ ꯃꯇꯝ ꯑꯗꯨꯗ ꯃꯁꯤꯅ AMT ꯄꯤꯏ, ꯑꯃꯁꯨꯡ ꯍꯦꯟꯅ ꯄꯤꯈꯤꯕ ꯁꯦꯜ ꯑꯗꯨ ꯃꯇꯨꯡꯗ ꯀ꯭ꯔꯦꯗꯤꯠ ꯑꯣꯏꯅ ꯍꯟꯅ ꯁꯤꯖꯤꯟꯅꯕ ꯌꯥꯏ꯫',
            'ꯔꯤꯄꯣꯔꯠ ꯃꯊꯧ ꯇꯥꯕꯔꯥ? ꯍꯣꯌ: ꯂꯣꯏꯁꯤꯟꯅꯒꯗꯕ ꯇꯥꯡꯒꯤ ꯃꯃꯥꯡꯗ Form No. 67 (ꯔꯨꯜ 138) ꯗ ꯑꯦꯀꯥꯎꯟꯇꯦꯟꯇꯀꯤ ꯔꯤꯄꯣꯔꯠ (ꯁꯦꯛꯁꯟ 206(2)(j))꯫',
            'AMT ꯆꯠꯅꯗꯕ ꯆꯍꯤꯗ ꯑꯔꯤꯕ ꯀ꯭ꯔꯦꯗꯤꯠ ꯁꯤꯖꯤꯟꯅꯕ ꯌꯥꯕꯔꯥ? ꯌꯥꯏ, ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁꯇꯒꯤ AMT ꯀꯛꯊꯣꯛꯂꯕꯥ ꯃꯇꯨꯡꯗ ꯂꯦꯝꯂꯤꯕ ꯐꯥꯎꯕ (ꯁꯦꯛꯁꯟ 206(2)(i))꯫',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'ꯀꯅꯥꯅ ꯄꯤꯕꯒꯦ',
    'You are':
        'ꯅꯍꯥꯛ',
    'An individual':
        'ꯃꯤꯑꯣꯏ ꯑꯃ',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ LLP',
    'A co-operative society':
        'ꯀꯣ-ꯑꯣꯄꯔꯦꯇꯤꯚ ꯁꯣꯁꯥꯏꯇꯤ',
    'Tax regime':
        'ꯇꯦꯛꯁ ꯔꯦꯖꯤꯝ',
    'Old regime':
        'ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ',
    'New regime':
        'ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ',
    'Individuals and HUFs only':
        'ꯃꯤꯑꯣꯏ ꯑꯃꯁꯨꯡ HUF ꯈꯛ',
    'Age on 31 March 2027':
        '31 ꯃꯥꯔꯆ 2027ꯗ ꯆꯍꯤ',
    'Individuals only':
        'ꯃꯤꯑꯣꯏ ꯈꯛ',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'ꯅꯍꯥꯛ ꯍꯣꯡꯗꯣꯛꯄ ꯌꯥꯕ ꯐꯣꯔꯦꯟ ꯑꯦꯛꯁꯆꯦꯟꯖꯗ ꯈꯛꯇ ꯁꯦꯜ ꯐꯪꯕ IFSC ꯌꯨꯅꯤꯠ ꯑꯃꯅꯤꯕꯔꯥ?',
    'Tax year 2026-27':
        'ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27',
    'Total income':
        'ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ',
    'After all deductions':
        'ꯗꯤꯗꯦꯛꯁꯟ ꯄꯨꯝꯅꯃꯛꯀꯤ ꯃꯇꯨꯡꯗ',
    'Deductions under sections 138 to 152':
        'ꯁꯦꯛꯁꯟ 138 ꯗꯒꯤ 152 ꯃꯈꯥꯒꯤ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'ꯁ꯭ꯇꯥꯔꯠꯑꯞ, ꯏꯟꯐ꯭ꯔꯥꯁ꯭ꯠꯔꯛꯆꯔ ꯑꯃꯁꯨꯡ ꯄ꯭ꯔꯐꯤꯠꯇ ꯑꯇꯣꯞꯄ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ (ꯑꯔꯤꯕ 80-IA ꯗꯒꯤ 80RRB), ꯁꯦꯛꯁꯟ 149 ꯅꯠꯇꯦ',
    'Section 46 deduction':
        'ꯁꯦꯛꯁꯟ 46ꯒꯤ ꯗꯤꯗꯦꯛꯁꯟ',
    'Capital spending of a specified business (old 35AD)':
        'ꯇꯥꯀꯄ ꯕꯤꯖꯤꯅꯦꯁ ꯑꯃꯒꯤ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯈꯔꯆ (ꯑꯔꯤꯕ 35AD)',
    'Depreciation those assets would have got':
        'ꯑꯦꯁꯦꯠꯁꯤꯡ ꯑꯗꯨꯅ ꯐꯪꯒꯗꯧꯔꯝꯕ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ',
    'Under section 33':
        'ꯁꯦꯛꯁꯟ 33 ꯃꯈꯥꯗ',
    'AMT credit from earlier years':
        'ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤꯁꯤꯡꯒꯤ AMT ꯀ꯭ꯔꯦꯗꯤꯠ',
    'AMT credit brought forward':
        'ꯃꯥꯡꯗ ꯄꯨꯔꯀꯄ AMT ꯀ꯭ꯔꯦꯗꯤꯠ',
    'Your alternate minimum tax':
        'ꯅꯍꯥꯛꯀꯤ ꯑꯂꯇꯔꯅꯦꯠ ꯃꯤꯅꯤꯃꯝ ꯇꯦꯛꯁ',
    'Enter your total income and the deductions you claimed.':
        'ꯅꯍꯥꯛꯀꯤ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ ꯑꯃꯁꯨꯡ ꯂꯧꯈꯤꯕ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'Firm, company or sole proprietor: tax compared':
        'ꯐꯔꯝ, ꯀꯝꯄꯅꯤ ꯅꯠꯇ꯭ꯔꯒ ꯃꯄꯨ ꯑꯃ: ꯇꯦꯛꯁ ꯆꯥꯡꯗꯝꯅꯕ',
    'Tax saved by the section 46 write-off':
        'ꯁꯦꯛꯁꯟ 46ꯒꯤ ꯃꯄꯨꯡ ꯐꯥꯕ ꯗꯤꯗꯦꯛꯁꯟꯅ ꯇꯦꯛꯁ ꯀꯟꯕ',
    'Work out your advance tax':
        'ꯅꯍꯥꯛꯀꯤ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯊꯤꯕꯤꯌꯨ',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'ꯅꯍꯥꯛꯅ ꯁꯦꯛꯁꯟ 138 ꯗꯒꯤ 152 ꯐꯥꯎꯕ (149 ꯅꯠꯇꯅꯕ) ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯛꯁꯟ 46 ꯃꯈꯥꯗ ꯗꯤꯗꯦꯛꯁꯟ ꯂꯧꯔꯕꯗ ꯈꯛꯇ AMT ꯆꯠꯂꯤ (ꯁꯦꯛꯁꯟ 206(2)(c))꯫',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'ꯑꯅꯧꯕ ꯇꯦꯛꯁ ꯔꯦꯖꯤꯃꯗ AMT ꯆꯠꯅꯗꯦ (ꯁꯦꯛꯁꯟ 206(2)(d)(ii))꯫',
    'Adjusted total income':
        'ꯑꯦꯗꯖꯁ꯭ꯠ ꯇꯧꯔꯕ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ',
    'Regular tax':
        'ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ',
    'Tax payable':
        'ꯄꯤꯒꯗꯕ ꯇꯦꯛꯁ',
    'AMT credit made this year':
        'ꯆꯍꯤ ꯑꯁꯤꯗ ꯁꯦꯃꯈꯤꯕ AMT ꯀ꯭ꯔꯦꯗꯤꯠ',
    'AMT credit set off this year':
        'ꯆꯍꯤ ꯑꯁꯤꯗ ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯈꯤꯕ AMT ꯀ꯭ꯔꯦꯗꯤꯠ',
    'AMT credit carried forward':
        'ꯃꯥꯡꯗ ꯄꯨꯊꯣꯛꯄ AMT ꯀ꯭ꯔꯦꯗꯤꯠ',
    'As you entered':
        'ꯅꯍꯥꯛꯅ ꯍꯥꯞꯈꯤꯕꯒꯨꯝꯅ',
    'Add: deductions under sections 138 to 152':
        'ꯍꯥꯄꯆꯤꯟꯕ: ꯁꯦꯛꯁꯟ 138 ꯗꯒꯤ 152ꯒꯤ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ',
    'Section 206(2)(b)(i)(I)':
        'ꯁꯦꯛꯁꯟ 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'ꯍꯥꯄꯆꯤꯟꯕ: ꯁꯦꯛꯁꯟ 46ꯒꯤ ꯗꯤꯗꯦꯛꯁꯟ, ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯀꯛꯊꯣꯛꯇꯨꯅ',
    'Section 206(2)(b)(i)':
        'ꯁꯦꯛꯁꯟ 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ, ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯁꯦꯁꯒ ꯂꯣꯌꯅꯅ',
    'On total income':
        'ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝꯗ',
    'AMT, with surcharge and cess':
        'AMT, ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯁꯦꯁꯒ ꯂꯣꯌꯅꯅ',
    'Less: AMT credit set off':
        'ꯀꯛꯊꯣꯛꯄ: ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯈꯤꯕ AMT ꯀ꯭ꯔꯦꯗꯤꯠ',
    'Up to regular tax less AMT, section 206(2)(g)':
        'ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁꯇꯒꯤ AMT ꯀꯛꯊꯣꯛꯂꯕꯥ ꯃꯇꯨꯡꯗ ꯂꯦꯝꯂꯤꯕ ꯐꯥꯎꯕ, ꯁꯦꯛꯁꯟ 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, ꯁꯦꯛꯁꯟ 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'ꯂꯣꯏꯁꯤꯟꯅꯒꯗꯕ ꯇꯥꯡꯒꯤ ꯃꯃꯥꯡꯗ Form No. 67 (ꯔꯨꯜ 138) ꯗ ꯑꯦꯀꯥꯎꯟꯇꯦꯟꯇꯀꯤ ꯔꯤꯄꯣꯔꯠ ꯃꯊꯧ ꯇꯥꯏ (ꯁꯦꯛꯁꯟ 206(2)(j))꯫',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'ꯆꯍꯤ ꯑꯁꯤꯗ ꯀ꯭ꯔꯦꯗꯤꯠ ꯑꯃꯠꯇ ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯕ ꯌꯥꯔꯣꯏ: ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ AMT ꯗꯒꯤ ꯍꯦꯟꯗꯦ꯫',
    'Regular tax is worked out in the old regime, at slab rates.':
        'ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯃꯗ, ꯁ꯭ꯂꯦꯕ ꯔꯦꯠꯇ ꯊꯤꯔꯦ꯫',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT ꯀ꯭ꯔꯦꯗꯤꯠꯇ ꯏꯟꯇꯔꯦꯁꯠ ꯐꯪꯗꯦ (ꯁꯦꯛꯁꯟ 206(2)(f))꯫',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ꯅꯍꯥꯛꯅ ꯑꯂꯇꯔꯅꯦꯠ ꯃꯤꯅꯤꯃꯝ ꯇꯦꯛꯁ ꯄꯤꯒꯅꯤ: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ꯅꯍꯥꯛꯅ ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ ꯄꯤꯒꯅꯤ: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'ꯃꯁꯤ ꯅꯍꯥꯛꯀꯤ $2ꯒꯤ ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁꯇꯒꯤ $1 ꯍꯦꯟꯏ꯫ $3 ꯑꯁꯤ ꯃꯇꯨꯡꯒꯤ ꯆꯍꯤꯁꯤꯡꯒꯤꯗꯃꯛ ꯀ꯭ꯔꯦꯗꯤꯠꯅꯤ, ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ AMT ꯗꯒꯤ ꯍꯦꯟꯂꯀꯄꯥ ꯃꯇꯃꯗ, ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯦꯟꯅ $4 ꯇꯦꯛꯁ ꯆꯍꯤ ꯐꯥꯎꯕ꯫'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT ꯆꯠꯅꯗꯦ: ꯅꯍꯥꯛꯀꯤ ꯑꯦꯗꯖꯁ꯭ꯠ ꯇꯧꯔꯕ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ $1 ꯗꯒꯤ ꯍꯦꯟꯗꯦ (ꯁꯦꯛꯁꯟ 206(2)(d)(iii))꯫'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1ꯒꯤ ꯔꯦꯒꯨꯂꯔ ꯇꯦꯛꯁ $2ꯒꯤ AMT ꯗꯒꯤ ꯍꯟꯊꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ AMT ꯄꯤꯒꯗꯕ ꯅꯠꯇꯦ꯫'),
    ('^AMT at ([\\d.]+%)$',
     '$1 ꯔꯦꯠꯇ AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'ꯑꯦꯗꯖꯁ꯭ꯠ ꯇꯧꯔꯕ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝꯒꯤ $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
