"""sat page sat/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='ᱵᱚᱫᱚᱞ ᱠᱚᱢᱥᱮ ᱠᱚᱢ ᱴᱮᱠᱥ (AMT) ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    title='ᱵᱚᱫᱚᱞ ᱠᱚᱢᱥᱮ ᱠᱚᱢ ᱴᱮᱠᱥ (AMT) ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ: ᱯᱷᱚᱨᱢ, LLP ᱟᱨ ᱮᱴᱟᱜ ᱞᱟᱹᱜᱤᱫ' + " | " + C.SITE_NAME,
    desc='ᱫᱷᱟᱨᱟ 206(2) ᱞᱮᱠᱟᱛᱮ 2026-27 ᱨᱮᱭᱟᱜ ᱵᱚᱫᱚᱞ ᱠᱚᱢᱥᱮ ᱠᱚᱢ ᱴᱮᱠᱥ: ᱢᱤᱞᱟᱹᱣ ᱠᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ, ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ ᱥᱟᱶ ᱛᱩᱞᱟᱹᱣ, ᱟᱨ ᱢᱟᱲᱟᱝ ᱤᱫᱤ ᱠᱟᱱ ᱠᱨᱮᱰᱤᱴ᱾',
    blurb='ᱞᱟᱵᱷ ᱨᱮ ᱠᱟᱴᱟᱣ ᱦᱟᱛᱟᱣᱤᱭᱟᱹ ᱯᱷᱚᱨᱢ, LLP, ᱠᱳ-ᱚᱯᱚᱨᱮᱴᱤᱵᱷ ᱥᱚᱥᱟᱭᱴᱤ ᱥᱮ ᱢᱤᱫ ᱦᱚᱲ ᱞᱟᱹᱜᱤᱫ: ᱵᱚᱫᱚᱞ ᱠᱚᱢᱥᱮ ᱠᱚᱢ ᱴᱮᱠᱥ, ᱱᱚᱣᱟ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱥᱮ ᱵᱟᱝ, ᱟᱨ ᱢᱟᱲᱟᱝ ᱥᱮᱱᱚᱜ ᱠᱨᱮᱰᱤᱴ᱾',
    h1='ᱵᱚᱫᱚᱞ ᱠᱚᱢᱥᱮ ᱠᱚᱢ ᱴᱮᱠᱥ (AMT) ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    lede='ᱞᱟᱵᱷ ᱨᱮ ᱠᱟᱴᱟᱣ ᱦᱟᱛᱟᱣᱤᱭᱟᱹ ᱯᱷᱚᱨᱢ, LLP, ᱠᱳ-ᱚᱯᱚᱨᱮᱴᱤᱵᱷ ᱥᱚᱥᱟᱭᱴᱤ ᱥᱮ ᱢᱤᱫ ᱦᱚᱲ ᱫᱚ ᱢᱤᱞᱟᱹᱣ ᱠᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱠᱚᱢᱥᱮ ᱠᱚᱢ {rate} ᱴᱮᱠᱥ ᱮᱢ ᱦᱩᱭᱩᱜᱼᱟ᱾ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱷᱟ ᱚᱞ ᱢᱮ ᱟᱨ ᱧᱮᱞ ᱢᱮ AMT ᱟᱢᱟᱜ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱥᱮ ᱵᱟᱝ, ᱟᱨ ᱛᱤᱱᱟᱹᱜ ᱠᱨᱮᱰᱤᱴ ᱵᱟᱠᱤ ᱛᱟᱦᱮᱸᱱᱟ᱾'.format(**R),
    small='ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27, ᱛᱟᱦᱮᱸᱱᱤᱭᱟᱹ, ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱨᱮᱴ ᱨᱮ (ᱥᱟᱹᱦᱤᱡ ᱨᱮᱴ ᱨᱮᱭᱟᱜ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱟᱵᱷ ᱵᱟᱹᱱᱩᱜ), ᱟᱨ ᱵᱤᱫᱮᱥ ᱴᱮᱠᱥ ᱠᱨᱮᱰᱤᱴ ᱵᱟᱹᱱᱩᱜ᱾ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ ᱟᱨ AMT ᱵᱟᱨᱭᱟ ᱨᱮ ᱥᱚᱨᱪᱟᱨᱡ (ᱢᱟᱨᱡᱤᱱᱟᱞ ᱨᱤᱞᱤᱯᱷ ᱥᱟᱶ) ᱟᱨ ᱥᱮᱥ ᱥᱮᱞᱮᱫ ᱢᱮᱱᱟᱜᱼᱟ, ᱨᱤᱴᱟᱨᱱ ᱯᱷᱚᱨᱢ ᱨᱮ ᱞᱮᱠᱟ; ᱪᱟᱨᱴᱟᱨᱰ ᱮᱠᱟᱩᱱᱴᱮᱱᱴ ᱴᱷᱮᱱ ᱥᱟᱹᱨᱤ ᱢᱮ᱾' + ' ' + SHORT,
    secs=[
        ('ᱱᱚᱣᱟ ᱪᱮᱫ ᱞᱮᱠᱟ ᱠᱟᱹᱢᱤᱭᱟ', [
            'ᱢᱤᱞᱟᱹᱣ ᱠᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ: ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ, ᱚᱱᱟ ᱨᱮ ᱫᱷᱟᱨᱟ 138 ᱠᱷᱚᱱ 152 (149 ᱵᱟᱝ) ᱨᱮᱭᱟᱜ ᱠᱟᱴᱟᱣ ᱥᱮᱞᱮᱫ ᱛᱮ, ᱟᱨ ᱫᱷᱟᱨᱟ 46 ᱠᱟᱴᱟᱣ ᱠᱷᱚᱱ ᱚᱱᱟ ᱥᱳᱢᱯᱚᱛᱤ ᱧᱟᱢ ᱫᱟᱲᱮᱭᱟᱜ ᱠᱟᱱ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱠᱟᱴᱟᱣ ᱛᱮ (ᱫᱷᱟᱨᱟ 206(2)(b)(i))᱾',
            'AMT: ᱢᱤᱞᱟᱹᱣ ᱠᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ {rate}; ᱠᱳ-ᱚᱯᱚᱨᱮᱴᱤᱵᱷ ᱥᱚᱥᱟᱭᱴᱤ ᱞᱟᱹᱜᱤᱫ {coop}, ᱟᱨ ᱵᱚᱫᱚᱞ ᱫᱟᱲᱮᱭᱟᱜ ᱵᱤᱫᱮᱥ ᱴᱟᱠᱟ ᱨᱮ ᱜᱮ ᱟᱨᱡᱟᱣᱤᱭᱟᱹ IFSC ᱭᱩᱱᱤᱴ ᱞᱟᱹᱜᱤᱫ {ifsc}᱾ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ ᱞᱮᱠᱟ ᱥᱚᱨᱪᱟᱨᱡ ᱟᱨ ᱥᱮᱥ ᱥᱮᱞᱮᱫᱚᱜᱼᱟ᱾'.format(**R),
            'ᱚᱠᱟ ᱮᱢ ᱦᱩᱭᱩᱜᱼᱟ: ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ AMT ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱠᱷᱟᱱ ᱟᱢ AMT ᱮᱢᱟ (ᱫᱷᱟᱨᱟ 206(2)(a))᱾',
            'ᱠᱨᱮᱰᱤᱴ: ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱮᱢ ᱠᱟᱱ AMT ᱠᱨᱮᱰᱤᱴ ᱦᱩᱭᱩᱜᱼᱟ᱾ ᱛᱟᱭᱚᱢ ᱡᱟᱦᱟᱱ ᱥᱮᱨᱢᱟ ᱨᱮ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ AMT ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ, ᱚᱱᱟ ᱯᱷᱟᱨᱟᱠ ᱦᱟᱵᱤᱪ ᱱᱚᱣᱟ ᱢᱤᱞᱟᱹᱣ ᱦᱩᱭᱩᱜᱼᱟ, ᱡᱟᱹᱥᱛᱤ ᱛᱮ {yrs} ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ᱾ ᱱᱚᱣᱟ ᱨᱮ ᱥᱩᱫ ᱵᱟᱝ ᱧᱟᱢᱚᱜᱼᱟ᱾'.format(**R),
        ]),
        ('ᱱᱚᱣᱟ ᱚᱠᱟᱭ ᱞᱟᱹᱜᱤᱫ ᱞᱟᱹᱜᱩ ᱵᱟᱝ ᱦᱩᱭᱩᱜᱼᱟ', [
            'ᱡᱟᱭ ᱫᱷᱟᱨᱟ 138 ᱠᱷᱚᱱ 152 (149 ᱵᱟᱹᱜᱤ ᱛᱮ) ᱥᱮ ᱫᱷᱟᱨᱟ 46 ᱞᱮᱠᱟᱛᱮ ᱡᱟᱦᱟᱱ ᱠᱟᱴᱟᱣ ᱵᱟᱭ ᱦᱟᱛᱟᱣ ᱮᱫᱟ᱾',
            'ᱱᱟᱣᱟ ᱴᱮᱠᱥ ᱨᱤᱡᱤᱢ (ᱫᱷᱟᱨᱟ 202), ᱟᱨ ᱫᱷᱟᱨᱟ 203 ᱥᱮ 204 ᱨᱮᱭᱟᱜ ᱨᱮᱴ ᱵᱟᱪᱷᱟᱣ ᱠᱟᱱ ᱠᱳ-ᱚᱯᱚᱨᱮᱴᱤᱵᱷ ᱥᱚᱥᱟᱭᱴᱤ (ᱱᱚᱣᱟ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱥᱚᱥᱟᱭᱴᱤ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱨᱮᱴ ᱨᱮ ᱦᱟᱛᱟᱣᱟᱭ)᱾',
            'ᱡᱟᱦᱟᱭ ᱨᱮᱭᱟᱜ ᱢᱤᱞᱟᱹᱣ ᱠᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ {free} ᱦᱟᱵᱤᱪ, ᱚᱱᱟ ᱢᱤᱫ ᱦᱚᱲ ᱥᱮ HUF᱾'.format(**R),
            'ᱠᱚᱢᱯᱟᱱᱤ: ᱩᱱᱠᱩ ᱞᱟᱹᱜᱤᱫ ᱱᱚᱣᱟ ᱵᱚᱫᱚᱞ ᱵᱩᱠ ᱯᱨᱚᱯᱷᱤᱴ ᱨᱮ ᱠᱚᱢᱥᱮ ᱠᱚᱢ ᱵᱚᱫᱚᱞ ᱴᱮᱠᱥ (MAT) ᱢᱮᱱᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 206(1))᱾',
        ]),
        ('ᱠᱩᱠᱞᱤ', [
            'LLP ᱪᱮᱫᱟᱜ AMT ᱮᱢᱟ? ᱥᱴᱟᱨᱴᱟᱯ ᱠᱟᱴᱟᱣ (ᱫᱷᱟᱨᱟ 140) ᱦᱟᱛᱟᱣᱤᱭᱟᱹ LLP ᱨᱮᱭᱟᱜ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ AMT ᱠᱷᱚᱱ ᱟᱹᱰᱤ ᱞᱟᱛᱟᱨ ᱥᱮᱱ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾ ᱚᱱ ᱚᱠᱛᱮ ᱱᱚᱣᱟ AMT ᱮᱢᱟ, ᱟᱨ ᱵᱟᱹᱲᱛᱤ ᱮᱢ ᱠᱟᱱ ᱴᱟᱠᱟ ᱛᱟᱭᱚᱢ ᱛᱮ ᱠᱨᱮᱰᱤᱴ ᱞᱮᱠᱟ ᱨᱩᱣᱟᱹᱲ ᱠᱟᱹᱢᱤ ᱨᱮ ᱦᱮᱡᱚᱜᱼᱟ᱾',
            'ᱨᱤᱯᱚᱨᱴ ᱞᱟᱹᱠᱛᱤ ᱥᱮ? ᱦᱮᱸ: ᱴᱷᱤᱠ ᱢᱟᱹᱦᱤᱛ ᱞᱟᱦᱟ ᱨᱮ Form No. 67 (ᱱᱤᱭᱚᱢ 138) ᱨᱮ ᱮᱠᱟᱩᱱᱴᱮᱱᱴ ᱨᱮᱭᱟᱜ ᱨᱤᱯᱚᱨᱴ (ᱫᱷᱟᱨᱟ 206(2)(j))᱾',
            'AMT ᱞᱟᱹᱜᱩ ᱵᱟᱝ ᱥᱮᱨᱢᱟ ᱨᱮ ᱢᱟᱨᱮ ᱠᱨᱮᱰᱤᱴ ᱵᱮᱵᱷᱟᱨ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ ᱥᱮ? ᱦᱮᱸ, ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ ᱠᱷᱚᱱ AMT ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ ᱡᱟᱦᱟᱸ ᱵᱟᱠᱤ ᱛᱟᱦᱮᱸᱱᱟ ᱚᱱᱟ ᱦᱟᱵᱤᱪ (ᱫᱷᱟᱨᱟ 206(2)(i))᱾',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'ᱚᱠᱟᱭ ᱮᱢᱟ',
    'You are':
        'ᱟᱢ ᱫᱚ',
    'An individual':
        'ᱢᱤᱫ ᱦᱚᱲ',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'ᱯᱷᱚᱨᱢ ᱥᱮ LLP',
    'A co-operative society':
        'ᱠᱳ-ᱚᱯᱚᱨᱮᱴᱤᱵᱷ ᱥᱚᱥᱟᱭᱴᱤ',
    'Tax regime':
        'ᱴᱮᱠᱥ ᱨᱤᱡᱤᱢ',
    'Old regime':
        'ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ',
    'New regime':
        'ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ',
    'Individuals and HUFs only':
        'ᱢᱤᱫ ᱦᱚᱲ ᱟᱨ HUF ᱜᱮᱭᱮ',
    'Age on 31 March 2027':
        '31 ᱢᱟᱨᱪ 2027 ᱨᱮ ᱩᱢᱮᱨ',
    'Individuals only':
        'ᱢᱤᱫ ᱦᱚᱲ ᱜᱮᱭᱮ',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'ᱟᱢ IFSC ᱨᱮ ᱚᱱᱟ ᱞᱮᱠᱟᱱ ᱭᱩᱱᱤᱴ ᱥᱮ ᱡᱟᱦᱟᱸ ᱵᱚᱫᱚᱞ ᱫᱟᱲᱮᱭᱟᱜ ᱵᱤᱫᱮᱥ ᱴᱟᱠᱟ ᱨᱮ ᱜᱮ ᱟᱨᱡᱟᱣᱟ?',
    'Tax year 2026-27':
        'ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27',
    'Total income':
        'ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ',
    'After all deductions':
        'ᱡᱚᱛᱚ ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ',
    'Deductions under sections 138 to 152':
        'ᱫᱷᱟᱨᱟ 138 ᱠᱷᱚᱱ 152 ᱞᱮᱠᱟᱛᱮ ᱠᱟᱴᱟᱣ',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'ᱥᱴᱟᱨᱴᱟᱯ, ᱵᱩᱱᱤᱭᱟᱫᱤ ᱰᱷᱟᱸᱪᱟ ᱟᱨ ᱞᱟᱵᱷ ᱨᱮ ᱮᱴᱟᱜ ᱠᱟᱴᱟᱣ (ᱢᱟᱨᱮ 80-IA ᱠᱷᱚᱱ 80RRB), ᱫᱷᱟᱨᱟ 149 ᱵᱟᱝ',
    'Section 46 deduction':
        'ᱫᱷᱟᱨᱟ 46 ᱠᱟᱴᱟᱣ',
    'Capital spending of a specified business (old 35AD)':
        'ᱴᱷᱤᱠ ᱠᱟᱱ ᱵᱮᱯᱟᱨ ᱨᱮᱭᱟᱜ ᱯᱩᱧᱡᱤ ᱠᱷᱚᱨᱚᱪ (ᱢᱟᱨᱮ 35AD)',
    'Depreciation those assets would have got':
        'ᱚᱱᱟ ᱥᱳᱢᱯᱚᱛᱤ ᱧᱟᱢ ᱫᱟᱲᱮᱭᱟᱜ ᱠᱟᱱ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ',
    'Under section 33':
        'ᱫᱷᱟᱨᱟ 33 ᱞᱮᱠᱟᱛᱮ',
    'AMT credit from earlier years':
        'ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ AMT ᱠᱨᱮᱰᱤᱴ',
    'AMT credit brought forward':
        'ᱢᱟᱲᱟᱝ ᱟᱹᱜᱩ ᱠᱟᱱ AMT ᱠᱨᱮᱰᱤᱴ',
    'Your alternate minimum tax':
        'ᱟᱢᱟᱜ ᱵᱚᱫᱚᱞ ᱠᱚᱢᱥᱮ ᱠᱚᱢ ᱴᱮᱠᱥ',
    'Enter your total income and the deductions you claimed.':
        'ᱟᱢᱟᱜ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱟᱨ ᱦᱟᱛᱟᱣ ᱠᱟᱱ ᱠᱟᱴᱟᱣ ᱚᱞ ᱢᱮ᱾',
    'Firm, company or sole proprietor: tax compared':
        'ᱯᱷᱚᱨᱢ, ᱠᱚᱢᱯᱟᱱᱤ ᱥᱮ ᱮᱥᱠᱟᱨ ᱢᱟᱞᱤᱠ: ᱴᱮᱠᱥ ᱛᱩᱞᱟᱹᱣ',
    'Tax saved by the section 46 write-off':
        'ᱫᱷᱟᱨᱟ 46 ᱯᱩᱨᱟᱹ ᱠᱟᱴᱟᱣ ᱛᱮ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ',
    'Work out your advance tax':
        'ᱟᱢᱟᱜ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱦᱤᱥᱟᱹᱵ ᱢᱮ',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'ᱟᱢ ᱫᱷᱟᱨᱟ 138 ᱠᱷᱚᱱ 152 (149 ᱵᱟᱹᱜᱤ ᱛᱮ) ᱥᱮ ᱫᱷᱟᱨᱟ 46 ᱞᱮᱠᱟᱛᱮ ᱠᱟᱴᱟᱣ ᱦᱟᱛᱟᱣ ᱠᱷᱟᱱ ᱜᱮ AMT ᱞᱟᱹᱜᱩ ᱦᱩᱭᱩᱜᱼᱟ (ᱫᱷᱟᱨᱟ 206(2)(c))᱾',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'ᱱᱟᱣᱟ ᱴᱮᱠᱥ ᱨᱤᱡᱤᱢ ᱨᱮ AMT ᱞᱟᱹᱜᱩ ᱵᱟᱝ ᱦᱩᱭᱩᱜᱼᱟ (ᱫᱷᱟᱨᱟ 206(2)(d)(ii))᱾',
    'Adjusted total income':
        'ᱢᱤᱞᱟᱹᱣ ᱠᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ',
    'Regular tax':
        'ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ',
    'Tax payable':
        'ᱮᱢ ᱞᱟᱹᱜᱤᱫ ᱴᱮᱠᱥ',
    'AMT credit made this year':
        'ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱦᱩᱭ ᱠᱟᱱ AMT ᱠᱨᱮᱰᱤᱴ',
    'AMT credit set off this year':
        'ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱢᱤᱞᱟᱹᱣ ᱠᱟᱱ AMT ᱠᱨᱮᱰᱤᱴ',
    'AMT credit carried forward':
        'ᱢᱟᱲᱟᱝ ᱤᱫᱤ ᱠᱟᱱ AMT ᱠᱨᱮᱰᱤᱴ',
    'As you entered':
        'ᱟᱢ ᱚᱞ ᱞᱮᱠᱟ',
    'Add: deductions under sections 138 to 152':
        'ᱥᱮᱞᱮᱫ: ᱫᱷᱟᱨᱟ 138 ᱠᱷᱚᱱ 152 ᱠᱟᱴᱟᱣ',
    'Section 206(2)(b)(i)(I)':
        'ᱫᱷᱟᱨᱟ 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'ᱥᱮᱞᱮᱫ: ᱫᱷᱟᱨᱟ 46 ᱠᱟᱴᱟᱣ, ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱠᱟᱴᱟᱣ ᱛᱮ',
    'Section 206(2)(b)(i)':
        'ᱫᱷᱟᱨᱟ 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ, ᱥᱚᱨᱪᱟᱨᱡ ᱟᱨ ᱥᱮᱥ ᱥᱟᱶ',
    'On total income':
        'ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱨᱮ',
    'AMT, with surcharge and cess':
        'AMT, ᱥᱚᱨᱪᱟᱨᱡ ᱟᱨ ᱥᱮᱥ ᱥᱟᱶ',
    'Less: AMT credit set off':
        'ᱠᱟᱴᱟᱣ: ᱢᱤᱞᱟᱹᱣ ᱠᱟᱱ AMT ᱠᱨᱮᱰᱤᱴ',
    'Up to regular tax less AMT, section 206(2)(g)':
        'ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ ᱠᱷᱚᱱ AMT ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ ᱵᱟᱠᱤ ᱦᱟᱵᱤᱪ, ᱫᱷᱟᱨᱟ 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, ᱫᱷᱟᱨᱟ 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'ᱴᱷᱤᱠ ᱢᱟᱹᱦᱤᱛ ᱞᱟᱦᱟ ᱨᱮ Form No. 67 (ᱱᱤᱭᱚᱢ 138) ᱨᱮ ᱮᱠᱟᱩᱱᱴᱮᱱᱴ ᱨᱮᱭᱟᱜ ᱨᱤᱯᱚᱨᱴ ᱞᱟᱹᱠᱛᱤᱭᱟ (ᱫᱷᱟᱨᱟ 206(2)(j))᱾',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱡᱟᱦᱟᱱ ᱠᱨᱮᱰᱤᱴ ᱵᱟᱝ ᱢᱤᱞᱟᱹᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ: ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ AMT ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱵᱟᱹᱱᱩᱜᱼᱟ᱾',
    'Regular tax is worked out in the old regime, at slab rates.':
        'ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ, ᱥᱞᱟᱵ ᱨᱮᱴ ᱨᱮ ᱦᱤᱥᱟᱹᱵ ᱟᱠᱟᱱᱟ᱾',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT ᱠᱨᱮᱰᱤᱴ ᱨᱮ ᱡᱟᱦᱟᱱ ᱥᱩᱫ ᱵᱟᱝ ᱧᱟᱢᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 206(2)(f))᱾',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ᱟᱢ ᱵᱚᱫᱚᱞ ᱠᱚᱢᱥᱮ ᱠᱚᱢ ᱴᱮᱠᱥ ᱮᱢᱟ: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ᱟᱢ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ ᱮᱢᱟ: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'ᱱᱚᱣᱟ ᱟᱢᱟᱜ $2 ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ ᱠᱷᱚᱱ $1 ᱵᱟᱹᱲᱛᱤ᱾ ᱱᱚᱣᱟ $3 ᱛᱟᱭᱚᱢ ᱥᱮᱨᱢᱟ ᱞᱟᱹᱜᱤᱫ ᱠᱨᱮᱰᱤᱴ ᱠᱟᱱᱟ, ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ AMT ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱚᱠᱛᱮ, ᱡᱟᱹᱥᱛᱤ ᱛᱮ $4 ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ᱾'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT ᱞᱟᱹᱜᱩ ᱵᱟᱝ: ᱟᱢᱟᱜ ᱢᱤᱞᱟᱹᱣ ᱠᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ $1 ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱵᱟᱹᱱᱩᱜᱼᱟ (ᱫᱷᱟᱨᱟ 206(2)(d)(iii))᱾'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 ᱥᱟᱫᱷᱟᱨᱚᱱ ᱴᱮᱠᱥ $2 AMT ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱵᱟᱹᱱᱩᱜᱼᱟ, ᱚᱱᱟᱛᱮ AMT ᱮᱢ ᱵᱟᱝ ᱞᱟᱹᱠᱛᱤᱭᱟ᱾'),
    ('^AMT at ([\\d.]+%)$',
     '$1 ᱨᱮᱴ ᱨᱮ AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'ᱢᱤᱞᱟᱹᱣ ᱠᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
