"""sat page sat/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='ᱴᱮᱠᱥ ᱱᱚᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱧᱮᱞ',
    title='ᱟᱭ ᱴᱮᱠᱥ ᱱᱚᱴᱤᱥ ᱚᱠᱛᱚ ᱨᱮ ᱦᱮᱡ ᱠᱟᱱᱟ ᱥᱮ? 2025 ᱟᱭᱤᱱ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ' + " | " + C.SITE_NAME,
    desc='ᱧᱮᱞ ᱢᱮ ᱠᱷᱚᱵᱚᱨ, ᱡᱟᱸᱪ (scrutiny) ᱱᱚᱴᱤᱥ, ᱫᱩᱦᱲᱟᱹ ᱴᱷᱤᱠ ᱱᱚᱴᱤᱥ ᱥᱮ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱚᱠᱛᱚ ᱨᱮ ᱦᱮᱡ ᱠᱟᱱᱟ ᱥᱮ ᱵᱟᱝ: ᱟᱭ ᱴᱮᱠᱥ ᱟᱭᱤᱱ, 2025 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 270, 282 ᱟᱨ 287᱾',
    blurb='ᱱᱚᱴᱤᱥ ᱚᱠᱛᱚ ᱨᱮ ᱢᱮᱱᱟᱜᱼᱟ ᱥᱮ? ᱠᱷᱚᱵᱚᱨ, ᱡᱟᱸᱪ ᱱᱚᱴᱤᱥ, ᱫᱩᱦᱲᱟᱹ ᱴᱷᱤᱠ ᱱᱚᱴᱤᱥ ᱟᱨ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ᱾',
    h1='ᱴᱮᱠᱥ ᱱᱚᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱧᱮᱞ',
    lede='ᱠᱷᱚᱵᱚᱨ (intimation), ᱡᱟᱸᱪ (scrutiny) ᱱᱚᱴᱤᱥ, ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ (escaped income) ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ ᱥᱮ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱮᱭᱟᱜ ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱟᱠᱟᱫᱟ ᱥᱮ? ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ, ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱱᱚᱴᱤᱥ ᱨᱮ ᱢᱮᱱᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾ ᱡᱚᱛᱚ ᱫᱷᱟᱯ ᱞᱟᱹᱜᱤᱫ ᱟᱭᱤᱱ ᱮᱢ ᱟᱠᱟᱱ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ, ᱟᱨ ᱟᱢᱟᱜ ᱱᱚᱴᱤᱥ ᱚᱱᱟ ᱵᱷᱤᱛᱨᱤ ᱦᱮᱡ ᱠᱟᱱᱟ ᱥᱮ ᱵᱟᱝ ᱧᱮᱞᱚᱜᱼᱟ᱾',
    small='ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27 ᱠᱷᱚᱱ ᱟᱭ ᱴᱮᱠᱥ ᱟᱭᱤᱱ, 2025 ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱦᱤᱥᱟᱹᱵ ᱮᱫᱟ᱾ ᱢᱤᱫ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱯᱩᱱ ᱥᱮᱨᱢᱟ 31 ᱢᱟᱨᱪ ᱨᱮ, ᱟᱨ ᱯᱩᱱ ᱥᱮᱨᱢᱟ ᱯᱮ ᱪᱟᱸᱫᱚ 30 ᱡᱩᱱ ᱨᱮ ᱪᱟᱵᱟᱜᱼᱟ ᱢᱮᱱᱛᱮ ᱦᱟᱛᱟᱣ ᱟᱠᱟᱱᱟ᱾ ᱱᱚᱣᱟ ᱟᱭᱤᱱ ᱨᱮᱭᱟᱜ ᱟᱞᱮᱭᱟᱜ ᱵᱩᱡᱷᱟᱹᱣ ᱠᱟᱱᱟ, ᱟᱢᱟᱜ ᱢᱚᱠᱚᱫᱽᱫᱚᱢᱟ ᱨᱮᱭᱟᱜ ᱥᱤᱫᱽᱫᱷᱟᱱᱛ ᱵᱟᱝ᱾ ' + SHORT,
    secs=[
        ('ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ', [
            'ᱯᱨᱚᱥᱮᱥ ᱛᱟᱭᱚᱢ ᱠᱷᱚᱵᱚᱨ: ᱡᱟᱦᱟᱸ ᱯᱚᱭᱥᱟ ᱥᱮᱨᱢᱟ ᱨᱮ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱞᱮᱫᱟ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱟᱨᱮ ᱪᱟᱸᱫᱚ (ᱫᱷᱟᱨᱟ 270(4); ᱢᱟᱨᱮ 143(1))᱾ ᱡᱟᱸᱪ (scrutiny) ᱱᱚᱴᱤᱥ: ᱚᱱᱟ ᱜᱮ ᱯᱚᱭᱥᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱯᱮ ᱪᱟᱸᱫᱚ (ᱫᱷᱟᱨᱟ 270(9); ᱢᱟᱨᱮ 143(2))᱾',
            'ᱠᱟᱨᱚᱬ ᱩᱫᱩᱜ ᱱᱚᱴᱤᱥ: ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱯᱩᱱ ᱥᱮᱨᱢᱟ; ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ ₹50 ᱞᱟᱠᱷ ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ ᱛᱩᱨᱩᱭ ᱥᱮᱨᱢᱟ (ᱫᱷᱟᱨᱟ 282(2); ᱢᱟᱨᱮ 148A)᱾ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ: ᱯᱩᱱ ᱥᱮᱨᱢᱟ ᱯᱮ ᱪᱟᱸᱫᱚ, ᱥᱮ ₹50 ᱞᱟᱠᱷ ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ ᱛᱩᱨᱩᱭ ᱥᱮᱨᱢᱟ ᱯᱮ ᱪᱟᱸᱫᱚ (ᱫᱷᱟᱨᱟ 282(1); ᱢᱟᱨᱮ 148)᱾ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱢᱤᱫ ᱥᱮᱨᱢᱟ ᱵᱷᱤᱛᱨᱤ ᱱᱚᱶᱟ ᱠᱚ ᱛᱮᱫᱽ ᱡᱟᱦᱟᱱ ᱱᱚᱴᱤᱥ ᱵᱟᱝ (ᱫᱷᱟᱨᱟ 282(3))᱾',
            'ᱥᱩᱫᱷᱨᱟᱹᱣ (rectification): ᱡᱟᱦᱟᱸ ᱯᱚᱭᱥᱟ ᱥᱮᱨᱢᱟ ᱨᱮ ᱦᱩᱠᱩᱢ ᱥᱮ ᱠᱷᱚᱵᱚᱨ ᱯᱟᱥ ᱮᱱᱟ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱯᱩᱱ ᱥᱮᱨᱢᱟ (ᱫᱷᱟᱨᱟ 287(8); ᱢᱟᱨᱮ 154)᱾',
        ]),
        ('ᱯᱟᱛᱭᱟᱹᱣ ᱞᱟᱦᱟ', [
            'ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27 ᱠᱷᱚᱱ ᱥᱮᱫ ᱞᱟᱹᱜᱤᱫ᱾ ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱠᱚ ᱞᱟᱹᱜᱤᱫ ᱟᱭ ᱴᱮᱠᱥ ᱟᱭᱤᱱ, 1961 ᱟᱨ 2025 ᱟᱭᱤᱱ ᱨᱮᱭᱟᱜ ᱵᱚᱫᱚᱞ ᱱᱤᱭᱚᱢ (ᱫᱷᱟᱨᱟ 536) ᱴᱷᱤᱠ ᱮᱫᱟ: ᱪᱟᱨᱴᱟᱨᱰ ᱮᱠᱟᱩᱱᱴᱮᱱᱴ ᱥᱟᱶ ᱧᱮᱞ ᱢᱮ᱾',
            'ᱟᱯᱤᱞ ᱥᱮ ᱠᱚᱨᱴ ᱨᱮᱭᱟᱜ ᱦᱩᱠᱩᱢ, ᱥᱮ ᱢᱟᱱᱭᱚᱛᱟ ᱯᱮᱱᱮᱞ (Approving Panel) ᱨᱮᱭᱟᱜ ᱱᱤᱨᱫᱮᱥ ᱞᱟᱹᱜᱩ ᱞᱟᱹᱜᱤᱫ ᱱᱚᱴᱤᱥ ᱡᱟᱦᱟᱱ ᱚᱠᱛᱚ ᱦᱮᱡ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 283, ᱯᱚᱭᱥᱟ ᱟᱭᱤᱱ, 2026 ᱵᱚᱫᱚᱞ ᱠᱟᱫᱟ)᱾',
            'ᱢᱩᱪᱟᱹᱫ ᱫᱤᱱ ᱫᱚ ᱪᱮᱫ ᱞᱮᱠᱟ ᱞᱮᱠᱷᱟ, ᱱᱚᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱚᱠᱟ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱛᱟᱣ, ᱟᱨ ᱰᱷᱮᱨ ᱛᱮ ᱦᱮᱡ ᱱᱚᱴᱤᱥ ᱵᱟᱝ ᱪᱟᱞᱟᱣᱜ ᱥᱮ, ᱱᱚᱣᱟ ᱫᱚ ᱠᱚᱨᱴ ᱴᱷᱤᱠ ᱮᱫᱟ᱾ ᱢᱟᱹᱦᱤᱛ ᱥᱟᱢᱟᱝ ᱨᱮ ᱠᱷᱟᱱ ᱪᱟᱨᱴᱟᱨᱰ ᱮᱠᱟᱩᱱᱴᱮᱱᱴ ᱥᱟᱶ ᱧᱟᱯᱟᱢ ᱢᱮ, ᱟᱨ ᱛᱮᱞᱟ ᱚᱠᱛᱚ ᱨᱮ ᱮᱢ ᱢᱮ᱾',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱟᱨ ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ',
    'Before 2026-27':
        '2026-27 ᱞᱟᱦᱟ',
    'The year the income was earned':
        'ᱟᱭ ᱦᱩᱭ ᱥᱮᱨᱢᱟ',
    'Date you filed the return':
        'ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱢᱟᱹᱦᱤᱛ',
    'Blank if you have not filed':
        'ᱵᱟᱝ ᱚᱞ ᱞᱮᱠᱷᱟᱱ ᱯᱷᱟᱸᱠᱟ ᱟᱲᱟᱜ ᱢᱮ',
    'The notice or order':
        'ᱱᱚᱴᱤᱥ ᱥᱮ ᱦᱩᱠᱩᱢ',
    'What did you get?':
        'ᱟᱢ ᱪᱮᱫ ᱧᱟᱢ ᱟᱠᱟᱫᱟ?',
    'Nothing yet: show the dates':
        'ᱱᱤᱛ ᱦᱟᱹᱵᱤᱡ ᱪᱮᱫ ᱦᱚᱸ ᱵᱟᱹᱱᱩᱜ: ᱢᱟᱹᱦᱤᱛ ᱠᱚ ᱩᱫᱩᱜ ᱢᱮ',
    'Intimation after processing (section 270(1))':
        'ᱯᱨᱚᱥᱮᱥ ᱛᱟᱭᱚᱢ ᱠᱷᱚᱵᱚᱨ (ᱫᱷᱟᱨᱟ 270(1))',
    'Scrutiny notice (section 270(8))':
        'ᱡᱟᱸᱪ (scrutiny) ᱱᱚᱴᱤᱥ (ᱫᱷᱟᱨᱟ 270(8))',
    'Notice to show cause (section 281)':
        'ᱠᱟᱨᱚᱬ ᱩᱫᱩᱜ ᱱᱚᱴᱤᱥ (ᱫᱷᱟᱨᱟ 281)',
    'Notice about escaped income (section 280)':
        'ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ (ᱫᱷᱟᱨᱟ 280)',
    'Rectification order (section 287)':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ (rectification) ᱨᱮᱭᱟᱜ ᱦᱩᱠᱩᱢ (ᱫᱷᱟᱨᱟ 287)',
    'Date on the notice or order':
        'ᱱᱚᱴᱤᱥ ᱥᱮ ᱦᱩᱠᱩᱢ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ',
    'For a scrutiny notice, the date it was served on you':
        'ᱡᱟᱸᱪ ᱱᱚᱴᱤᱥ ᱞᱟᱹᱜᱤᱫ, ᱟᱢ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ',
    'Escaped income named in the notice':
        'ᱱᱚᱴᱤᱥ ᱨᱮ ᱞᱟᱹᱭ ᱟᱠᱟᱱ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ',
    'Blank if the notice does not say':
        'ᱱᱚᱴᱤᱥ ᱨᱮ ᱵᱟᱝ ᱚᱞ ᱠᱷᱟᱱ ᱯᱷᱟᱸᱠᱟ ᱟᱲᱟᱜ ᱢᱮ',
    'Rectification':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ (rectification)',
    'Date of the order or intimation being corrected':
        'ᱥᱩᱫᱷᱨᱟᱹᱣᱚᱜ ᱠᱟᱱ ᱦᱩᱠᱩᱢ ᱥᱮ ᱠᱷᱚᱵᱚᱨ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ',
    'Only for a rectification order':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ ᱦᱩᱠᱩᱢ ᱞᱟᱹᱜᱤᱫ ᱜᱮ',
    'Time limits':
        'ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ',
    'Pick the tax year to see the time limits.':
        'ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱵᱟᱪᱷᱟᱣ ᱢᱮ᱾',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27 ᱠᱷᱚᱱ ᱟᱭ ᱴᱮᱠᱥ ᱟᱭᱤᱱ, 2025 ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱦᱤᱥᱟᱹᱵ ᱮᱫᱟ᱾ ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱞᱟᱹᱜᱤᱫ ᱢᱟᱨᱮ ᱟᱭᱤᱱ ᱨᱮᱭᱟᱜ ᱥᱤᱢᱟᱹ ᱟᱨ 2025 ᱟᱭᱤᱱ ᱨᱮᱭᱟᱜ ᱵᱚᱫᱚᱞ ᱱᱤᱭᱚᱢ (ᱫᱷᱟᱨᱟ 536) ᱴᱷᱤᱠ ᱮᱫᱟ: ᱪᱟᱨᱴᱟᱨᱰ ᱮᱠᱟᱩᱱᱴᱮᱱᱴ ᱥᱟᱶ ᱧᱮᱞ ᱢᱮ᱾',
    'Pick the tax year.':
        'ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱵᱟᱪᱷᱟᱣ ᱢᱮ᱾',
    'Check the dates.':
        'ᱢᱟᱹᱦᱤᱛ ᱠᱚ ᱧᱮᱞ ᱢᱮ᱾',
    'Amounts can’t be below zero.':
        'ᱴᱟᱠᱟ ᱥᱩᱱ ᱠᱷᱚᱱ ᱠᱚᱢ ᱵᱟᱝ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
    'Check the filing date: a return is filed after its tax year ends.':
        'ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱢᱟᱹᱦᱤᱛ ᱧᱮᱞ ᱢᱮ: ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱪᱟᱵᱟ ᱛᱟᱭᱚᱢ ᱜᱮ ᱨᱤᱴᱟᱨᱱ ᱚᱞᱚᱜᱼᱟ᱾',
    'Enter the date on the notice or order.':
        'ᱱᱚᱴᱤᱥ ᱥᱮ ᱦᱩᱠᱩᱢ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ: ᱠᱷᱚᱵᱚᱨ ᱟᱨ ᱡᱟᱸᱪ ᱱᱚᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱚᱱᱟ ᱠᱷᱚᱱ ᱜᱮ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ᱾',
    'Enter the date of the order or intimation being corrected.':
        'ᱥᱩᱫᱷᱨᱟᱹᱣᱚᱜ ᱠᱟᱱ ᱦᱩᱠᱩᱢ ᱥᱮ ᱠᱷᱚᱵᱚᱨ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'ᱢᱟᱹᱦᱤᱛ ᱠᱚ ᱧᱮᱞ ᱢᱮ: ᱱᱚᱴᱤᱥ ᱨᱤᱴᱟᱨᱱ ᱛᱟᱭᱚᱢ ᱦᱮᱡᱚᱜᱼᱟ, ᱟᱨ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱚᱠᱟ ᱦᱩᱠᱩᱢ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱮᱫᱟ ᱚᱱᱟ ᱛᱟᱭᱚᱢ᱾',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'ᱫᱷᱟᱨᱟ 270(4): ᱡᱟᱦᱟᱸ ᱯᱚᱭᱥᱟ ᱥᱮᱨᱢᱟ ᱨᱮ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱮᱱᱟ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱟᱨᱮ ᱪᱟᱸᱫᱚ ᱛᱟᱭᱚᱢ ᱡᱟᱦᱟᱱ ᱠᱷᱚᱵᱚᱨ ᱵᱟᱝ᱾',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'ᱫᱷᱟᱨᱟ 270(9): ᱡᱟᱦᱟᱸ ᱯᱚᱭᱥᱟ ᱥᱮᱨᱢᱟ ᱨᱮ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱮᱱᱟ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱯᱮ ᱪᱟᱸᱫᱚ ᱛᱟᱭᱚᱢ ᱡᱟᱦᱟᱱ ᱡᱟᱸᱪ ᱱᱚᱴᱤᱥ ᱵᱟᱝ᱾',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'ᱫᱷᱟᱨᱟ 287(8): ᱥᱩᱫᱷᱨᱟᱹᱣᱚᱜ ᱠᱟᱱ ᱦᱩᱠᱩᱢ ᱥᱮ ᱠᱷᱚᱵᱚᱨ ᱨᱮᱭᱟᱜ ᱯᱚᱭᱥᱟ ᱥᱮᱨᱢᱟ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱯᱩᱱ ᱥᱮᱨᱢᱟ ᱛᱟᱭᱚᱢ ᱡᱟᱦᱟᱱ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱵᱟᱝ᱾',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'ᱡᱚᱛᱚ ᱫᱷᱟᱯ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ, ᱟᱭ ᱴᱮᱠᱥ ᱟᱭᱤᱱ, 2025 ᱞᱮᱠᱟ᱾',
    'Days to spare':
        'ᱵᱟᱠᱤ ᱫᱤᱱ',
    'Days after the last date':
        'ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱛᱟᱭᱚᱢ ᱫᱤᱱ',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'ᱱᱚᱴᱤᱥ ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱞᱟᱹᱜᱤᱫ ᱮᱢ ᱫᱟᱲᱮᱭᱟᱜ ᱥᱟᱱᱟᱢ ᱠᱷᱚᱱ ᱞᱟᱦᱟ ᱢᱟᱹᱦᱤᱛ (ᱫᱷᱟᱨᱟ 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'ᱱᱚᱴᱤᱥ ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱞᱟᱹᱜᱤᱫ ᱮᱢ ᱫᱟᱲᱮᱭᱟᱜ ᱥᱟᱱᱟᱢ ᱠᱷᱚᱱ ᱛᱟᱭᱚᱢ ᱢᱟᱹᱦᱤᱛ (ᱫᱷᱟᱨᱟ 280(1)(c))',
    'Needs the filing date':
        'ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱢᱟᱹᱦᱤᱛ ᱞᱟᱹᱠᱛᱤ',
    'Intimation after processing, last date (section 270(4))':
        'ᱯᱨᱚᱥᱮᱥ ᱛᱟᱭᱚᱢ ᱠᱷᱚᱵᱚᱨ, ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ (ᱫᱷᱟᱨᱟ 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'ᱡᱟᱸᱪ ᱱᱚᱴᱤᱥ, ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ (ᱫᱷᱟᱨᱟ 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'ᱠᱟᱨᱚᱬ ᱩᱫᱩᱜ ᱥᱮ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ, ᱱᱚᱣᱟ ᱞᱟᱦᱟ ᱵᱟᱝ (ᱫᱷᱟᱨᱟ 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'ᱠᱟᱨᱚᱬ ᱩᱫᱩᱜ ᱱᱚᱴᱤᱥ, ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ (ᱫᱷᱟᱨᱟ 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'ᱠᱟᱨᱚᱬ ᱩᱫᱩᱜ ᱱᱚᱴᱤᱥ, ᱢᱟᱨᱟᱝ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ (ᱫᱷᱟᱨᱟ 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ, ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ (ᱫᱷᱟᱨᱟ 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ, ᱢᱟᱨᱟᱝ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ (ᱫᱷᱟᱨᱟ 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ, ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ (ᱫᱷᱟᱨᱟ 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱢᱟᱹᱦᱤᱛ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ ᱠᱷᱚᱵᱚᱨ ᱟᱨ ᱡᱟᱸᱪ ᱱᱚᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱦᱤᱥᱟᱹᱵ ᱵᱟᱝ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'ᱟᱯᱤᱞ ᱥᱮ ᱠᱚᱨᱴ ᱨᱮᱭᱟᱜ ᱦᱩᱠᱩᱢ, ᱥᱮ ᱢᱟᱱᱭᱚᱛᱟ ᱯᱮᱱᱮᱞ (Approving Panel) ᱨᱮᱭᱟᱜ ᱱᱤᱨᱫᱮᱥ ᱞᱟᱹᱜᱩ ᱞᱟᱹᱜᱤᱫ ᱱᱚᱴᱤᱥ ᱛᱟᱭᱚᱢ ᱦᱚᱸ ᱦᱮᱡ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 283, ᱯᱚᱭᱥᱟ ᱟᱭᱤᱱ, 2026 ᱵᱚᱫᱚᱞ ᱠᱟᱫᱟ)᱾',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'ᱱᱚᱴᱤᱥ ᱥᱮ ᱦᱩᱠᱩᱢ ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱵᱟᱦᱨᱮ ᱦᱮᱡ ᱠᱷᱟᱱ, ᱛᱮᱞᱟ ᱨᱮ ᱚᱱᱟ ᱚᱞ ᱢᱮ, ᱟᱨ ᱪᱟᱨᱴᱟᱨᱰ ᱮᱠᱟᱩᱱᱴᱮᱱᱴ ᱫᱚ ᱩᱫᱩᱜ ᱟᱭ ᱢᱮ: ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱟᱭᱤᱱ ᱨᱮᱭᱟᱜ ᱵᱩᱡᱷᱟᱹᱣ ᱠᱟᱱᱟ, ᱟᱢᱟᱜ ᱢᱚᱠᱚᱫᱽᱫᱚᱢᱟ ᱨᱮᱭᱟᱜ ᱥᱤᱫᱽᱫᱷᱟᱱᱛ ᱵᱟᱝ᱾',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'ᱟᱭᱤᱱ ᱨᱮᱭᱟᱜ ᱟᱞᱮᱭᱟᱜ ᱵᱩᱡᱷᱟᱹᱣ ᱞᱮᱠᱟ ᱞᱮᱠᱷᱟ ᱟᱠᱟᱱᱟ: ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱯᱩᱱ ᱥᱮᱨᱢᱟ 31 ᱢᱟᱨᱪ ᱨᱮ, ᱟᱨ ᱯᱩᱱ ᱥᱮᱨᱢᱟ ᱯᱮ ᱪᱟᱸᱫᱚ 30 ᱡᱩᱱ ᱨᱮ ᱪᱟᱵᱟᱜᱼᱟ᱾ ᱡᱟᱸᱪ ᱱᱚᱴᱤᱥ ᱨᱮ ᱟᱭᱤᱱ ᱫᱚ ᱟᱢ ᱱᱚᱴᱤᱥ ᱧᱟᱢ ᱫᱤᱱ ᱞᱮᱠᱷᱟ ᱮᱫᱟ; ᱮᱴᱟᱜ ᱨᱮ ᱚᱱᱟ ᱡᱟᱨᱤ ᱦᱩᱭ ᱫᱤᱱ᱾',
    'Value':
        'ᱜᱚᱱᱚᱝ',
    'Notice explainer':
        'ᱱᱚᱴᱤᱥ ᱵᱩᱡᱷᱟᱹᱣ',
    'Appeal deadline and fee calculator':
        'ᱟᱯᱤᱞ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱯᱷᱤ',
    'Intimation checker':
        'ᱠᱷᱚᱵᱚᱨ (intimation) ᱧᱮᱞ',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $1$2$3 ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱵᱷᱤᱛᱨᱤ, ᱚᱱᱟ $1$2$3 ᱦᱟᱵᱤᱪ'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱛᱟᱭᱚᱢ, ᱚᱱᱟ $1$2$3 ᱨᱮ ᱪᱟᱵᱟ ᱮᱱᱟ'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'ᱚᱠᱛᱚ ᱨᱮ, ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ $1$2$3 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ ᱜᱮ'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'ᱟᱭᱤᱱ ᱦᱩᱠᱩᱢ ᱮᱢ ᱞᱟᱦᱟ: $1$2$3 ᱞᱟᱦᱟ ᱵᱟᱝ'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'ᱫᱷᱟᱨᱟ 282(2): ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱯᱩᱱ ᱥᱮᱨᱢᱟ, ᱥᱮ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ $1 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ ᱛᱩᱨᱩᱭ ᱥᱮᱨᱢᱟ᱾'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'ᱫᱷᱟᱨᱟ 282(1): ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱯᱩᱱ ᱥᱮᱨᱢᱟ ᱯᱮ ᱪᱟᱸᱫᱚ, ᱥᱮ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ $1 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ ᱛᱩᱨᱩᱭ ᱥᱮᱨᱢᱟ ᱯᱮ ᱪᱟᱸᱫᱚ᱾'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'ᱢᱟᱨᱟᱝ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱭ ᱢᱮᱱᱮᱛ ᱫᱚ $1 ᱥᱮ ᱵᱟᱹᱲᱛᱤ (ᱫᱷᱟᱨᱟ 282(1)(b) ᱟᱨ (2)(b))᱾ ᱫᱷᱟᱨᱟ 280 ᱱᱚᱴᱤᱥ ᱞᱟᱹᱜᱤᱫ ᱚᱯᱷᱤᱥᱟᱨ ᱴᱷᱮᱱ ᱚᱱᱟ ᱩᱫᱩᱜ ᱦᱤᱥᱟᱹᱵ ᱠᱟᱛᱟ, ᱠᱟᱜᱚᱡ ᱥᱮ ᱥᱟᱵᱩᱫ ᱦᱚᱸ ᱛᱟᱦᱮᱱ ᱞᱟᱹᱠᱛᱤ᱾'),
    ('^(\\d+) days?$',
     '$1 ᱫᱤᱱ'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
