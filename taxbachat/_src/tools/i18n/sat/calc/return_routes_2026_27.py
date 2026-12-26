"""sat page sat/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 ᱨᱤᱴᱟᱨᱱ: ᱦᱚᱨ, ᱯᱷᱤ ᱟᱨ ᱥᱩᱫ',
    title='2026-27 ᱨᱤᱴᱟᱨᱱ ᱵᱟᱹᱜᱤ ᱮᱱᱟ ᱥᱮ ᱵᱷᱩᱞ? ᱦᱚᱨ, ᱯᱷᱤ ᱟᱨ ᱥᱩᱫ' + " | " + C.SITE_NAME,
    desc='2026-27 ᱨᱤᱴᱟᱨᱱ ᱵᱟᱹᱜᱤ ᱮᱱᱟ ᱥᱮ ᱵᱷᱩᱞ ᱢᱮᱱᱟᱜᱼᱟ? ᱢᱤᱫ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱧᱮᱞ ᱢᱮ: ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ, ᱰᱷᱮᱨ, ᱥᱩᱫᱷᱨᱟᱳ ᱟᱨ ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ, ᱞᱮᱴ ᱯᱷᱤ ᱟᱨ ᱥᱩᱫ᱾',
    blurb='2026-27 ᱨᱤᱴᱟᱨᱱ ᱵᱟᱝ ᱚᱞ ᱞᱮᱫᱟ ᱥᱮ ᱵᱷᱩᱞ ᱧᱟᱢ ᱞᱮᱫᱟ? ᱮᱯᱨᱤᱞ 2027 ᱠᱷᱚᱱ ᱢᱤᱫ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱡᱷᱤᱡ ᱦᱚᱨ: ᱰᱷᱮᱨ, ᱥᱩᱫᱷᱨᱟᱳ ᱥᱮ ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ, ᱯᱷᱤ ᱟᱨ ᱥᱩᱫ᱾',
    h1='2026-27 ᱨᱤᱴᱟᱨᱱ ᱵᱟᱹᱜᱤ ᱮᱱᱟ ᱥᱮ ᱵᱷᱩᱞ? ᱟᱢᱟᱜ ᱦᱚᱨ, ᱯᱷᱤ ᱟᱨ ᱥᱩᱫ',
    lede='ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27 ᱫᱚ ᱤᱱᱠᱟᱢ-ᱴᱮᱠᱥ ᱮᱠᱴ, 2025 ᱞᱟᱛᱟᱨ ᱨᱮ ᱯᱩᱭᱞᱩ ᱥᱮᱨᱢᱟ ᱠᱟᱱᱟ, ᱟᱨ ᱱᱚᱣᱟ ᱨᱮᱭᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱮᱯᱨᱤᱞ 2027 ᱠᱷᱚᱱ ᱚᱞ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱪᱮᱫ ᱞᱮᱠᱟᱱ, ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱠᱟᱫᱟᱢ ᱥᱮ ᱵᱟᱝ, ᱟᱨ ᱚᱱᱟ ᱨᱮ ᱵᱚᱫᱚᱞ ᱞᱟᱹᱠᱛᱤ ᱥᱮ ᱵᱟᱝ ᱢᱮᱛᱟᱭ ᱢᱮ᱾ ᱚᱱᱟ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱡᱷᱤᱡ ᱦᱚᱨ, ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱫᱤᱱ, ᱯᱷᱤ ᱟᱨ ᱵᱟᱝ ᱮᱢ ᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱨᱮ ᱥᱩᱫ ᱧᱮᱞᱚᱜᱼᱟ᱾',
    small='ᱮᱠᱮᱱ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27 ᱟᱨ ᱥᱟᱫᱷᱟᱨᱚᱬ ᱢᱟᱢᱞᱟ ᱞᱟᱹᱜᱤᱫ: ᱡᱟᱦᱟᱸ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱴᱷᱤᱠ (assessment), ᱯᱟᱱᱛᱮ ᱥᱮ ᱥᱚᱨᱵᱷᱮ ᱪᱟᱞᱟᱜ ᱠᱟᱱᱟ ᱚᱱᱟ ᱫᱚ ᱵᱟᱝ, ᱟᱨ ᱴᱨᱟᱱᱥᱯᱷᱚᱨ ᱯᱨᱟᱭᱥᱤᱝ ᱨᱤᱯᱚᱨᱴ ᱢᱟᱢᱞᱟ ᱦᱚᱸ ᱵᱟᱝ᱾ ' + SHORT,
    secs=[
        ('2026-27 ᱨᱮᱭᱟᱜ ᱦᱚᱨ ᱟᱨ ᱢᱟᱹᱦᱤᱛ', [
            'ᱢᱩᱞ ᱨᱤᱴᱟᱨᱱ (ᱫᱷᱟᱨᱟ 263(1)): 31 ᱡᱩᱞᱟᱭ 2027 ᱦᱟᱵᱤᱪ; ᱚᱰᱤᱴ ᱵᱟᱹᱱᱩᱜ ᱠᱟᱹᱢᱤ ᱟᱨᱡᱟᱣ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ 31 ᱚᱜᱚᱥᱴ 2027, ᱚᱰᱤᱴ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ 31 ᱚᱠᱴᱳᱵᱚᱨ 2027᱾ ᱯᱷᱤ ᱵᱟᱹᱱᱩᱜ᱾',
            'ᱰᱷᱮᱨ ᱨᱤᱴᱟᱨᱱ (ᱫᱷᱟᱨᱟ 263(4)): 31 ᱰᱤᱥᱮᱢᱵᱚᱨ 2027 ᱦᱟᱵᱤᱪ, ᱢᱮᱱᱮᱛᱮ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱟᱨᱮ ᱪᱟᱸᱫᱚ ᱵᱷᱤᱛᱨᱤ᱾ ᱞᱮᱴ ᱯᱷᱤ: ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ₹5 ᱞᱟᱠᱷ ᱦᱟᱵᱤᱪ ᱠᱷᱟᱱ ₹1,000, ᱚᱱᱟ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ ₹5,000 (ᱫᱷᱟᱨᱟ 428(a)), ᱥᱟᱶ ᱵᱟᱝ ᱮᱢ ᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱨᱮ ᱪᱟᱸᱫᱚ ᱯᱤᱪᱷᱤ 1% ᱥᱩᱫ (ᱫᱷᱟᱨᱟ 423)᱾',
            'ᱥᱩᱫᱷᱨᱟᱳ ᱨᱤᱴᱟᱨᱱ (ᱫᱷᱟᱨᱟ 263(5), ᱯᱷᱟᱭᱱᱟᱱᱥ ᱮᱠᱴ, 2026 ᱛᱮ ᱵᱚᱫᱚᱞ ᱟᱠᱟᱱ): 31 ᱢᱟᱨᱪ 2028 ᱦᱟᱵᱤᱪ, ᱢᱮᱱᱮᱛᱮ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱜᱮᱞᱵᱟᱨ ᱪᱟᱸᱫᱚ ᱵᱷᱤᱛᱨᱤ᱾ 31 ᱰᱤᱥᱮᱢᱵᱚᱨ 2027 ᱛᱟᱭᱚᱢ ᱚᱱᱟ ᱜᱮ ᱯᱷᱤ ᱞᱟᱹᱜᱤᱫᱼᱟ (ᱫᱷᱟᱨᱟ 428(b))᱾',
            'ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ (ᱫᱷᱟᱨᱟ 263(6)): 31 ᱢᱟᱨᱪ 2032 ᱦᱟᱵᱤᱪ, ᱤᱱᱟᱹ ᱛᱟᱭᱚᱢ ᱯᱚᱭᱥᱟ ᱥᱮᱨᱢᱟ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ 48 ᱪᱟᱸᱫᱚ, ᱴᱮᱠᱥ ᱟᱨ ᱥᱩᱫ ᱨᱮᱭᱟᱜ 25% ᱠᱷᱚᱱ 70% ᱦᱟᱵᱤᱪ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱥᱟᱶ᱾',
        ]),
        ('ᱪᱮᱫ ᱞᱮᱠᱟ ᱵᱮᱵᱷᱟᱨ ᱦᱩᱭᱩᱜ', [
            'ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱟ ᱵᱟᱪᱷᱟᱣ ᱢᱮ, ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱠᱟᱫᱟᱢ ᱥᱮ ᱵᱟᱝ ᱟᱨ ᱚᱱᱟ ᱨᱮ ᱵᱚᱫᱚᱞ ᱞᱟᱹᱠᱛᱤ ᱥᱮ ᱵᱟᱝ ᱢᱮᱛᱟᱭ ᱢᱮ᱾',
            'ᱥᱟᱱᱟᱢ ᱠᱷᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱟᱨ ᱵᱟᱝ ᱮᱢ ᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱚᱞ ᱢᱮ: ᱟᱨᱡᱟᱣ ᱛᱮ ᱯᱷᱤ ᱛᱷᱤᱠᱚᱜᱼᱟ, ᱵᱟᱠᱤ ᱴᱮᱠᱥ ᱛᱮ ᱥᱩᱫ᱾',
            'ᱢᱟᱹᱦᱤᱛ ᱯᱷᱟᱸᱠᱟ ᱠᱷᱟᱱ ᱵᱷᱟᱨᱚᱛ ᱨᱮᱭᱟᱜ ᱛᱮᱦᱮᱧ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱛᱟᱣᱚᱜᱼᱟ; 31 ᱢᱟᱨᱪ 2027 ᱛᱟᱭᱚᱢ ᱢᱤᱫ ᱢᱟᱹᱦᱤᱛ ᱵᱟᱪᱷᱟᱣ ᱠᱟᱛᱮ ᱧᱮᱞ ᱢᱮ ᱚᱱ ᱚᱠᱛᱚ ᱪᱮᱫ ᱡᱷᱤᱡ ᱛᱟᱦᱮᱸᱱᱟ᱾',
        ]),
        ('ᱩᱭᱦᱟᱹᱨ ᱢᱮ', [
            '2026-27 ᱨᱤᱴᱟᱨᱱ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱢᱩᱪᱟᱹᱫ (31 ᱢᱟᱨᱪ 2027) ᱛᱟᱭᱚᱢ ᱜᱮ ᱚᱞ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾ 25 ᱰᱤᱥᱮᱢᱵᱚᱨ 2026 ᱦᱟᱵᱤᱪ ᱯᱚᱨᱴᱟᱞ ᱨᱮ 2026-27 ᱨᱮᱭᱟᱜ ᱯᱷᱚᱨᱢ ᱵᱟᱝ ᱦᱮᱡ ᱟᱠᱟᱱᱟ: ᱚᱞ ᱞᱟᱦᱟ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱯᱷᱤ ᱚᱸᱰᱮ ᱧᱮᱞ ᱧᱟᱯᱟᱢ ᱢᱮ᱾',
            'ᱱᱚᱶᱟ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱴᱟᱠᱟ ᱮᱠᱴ ᱟᱵᱚᱣᱟᱜ ᱵᱩᱡᱷᱟᱹᱣ ᱞᱮᱠᱟᱛᱮ ᱯᱟᱲᱦᱟᱣ ᱠᱟᱛᱮ ᱮᱢ ᱟᱠᱟᱱᱟ᱾ ᱡᱟᱦᱟᱸ ᱨᱤᱴᱟᱨᱱ ᱦᱚᱸ 30 ᱫᱤᱱ ᱵᱷᱤᱛᱨᱤ ᱤ-ᱵᱷᱮᱨᱤᱯᱷᱟᱭ ᱦᱩᱭ ᱠᱷᱟᱱ ᱜᱮ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ᱾',
            'ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱡᱟᱦᱱᱟᱜ ᱵᱟᱝ ᱚᱞᱟ, ᱰᱷᱮᱨ ᱤᱢᱟᱹ ᱵᱟᱵᱚᱛ ᱵᱟᱝ ᱛᱷᱤᱠᱟ, ᱟᱨ ᱱᱚᱵᱷᱮᱢᱵᱚᱨ 30 ᱨᱮᱭᱟᱜ ᱴᱨᱟᱱᱥᱯᱷᱚᱨ ᱯᱨᱟᱭᱥᱤᱝ ᱢᱟᱢᱞᱟ ᱵᱟᱝ ᱧᱮᱞᱟ᱾',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'ᱟᱢᱟᱜ 2026-27 ᱨᱤᱴᱟᱨᱱ',
    'Your income':
        'ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ',
    'Salary, pension or other income':
        'ᱫᱚᱨᱢᱟᱦᱟ, ᱯᱮᱱᱥᱚᱱ ᱥᱮ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ',
    'Business, no audit':
        'ᱠᱟᱹᱢᱤ ᱠᱟᱨᱵᱟᱨ, ᱚᱰᱤᱴ ᱵᱟᱹᱱᱩᱜ',
    'Accounts audited':
        'ᱦᱤᱥᱟᱹᱵ ᱨᱮᱭᱟᱜ ᱚᱰᱤᱴ ᱦᱩᱭᱩᱜᱼᱟ',
    'Filed your 2026-27 return?':
        '2026-27 ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱠᱟᱫᱟᱢ ᱥᱮ?',
    'Not yet':
        'ᱱᱤᱛ ᱦᱟᱵᱤᱪ ᱵᱟᱝ',
    'If filed: need to change something?':
        'ᱚᱞ ᱠᱟᱫᱟᱢ ᱠᱷᱟᱱ: ᱡᱟᱦᱱᱟᱜ ᱵᱚᱫᱚᱞ ᱞᱟᱹᱠᱛᱤᱭᱟ ᱥᱮ?',
    'Correct a mistake or add income':
        'ᱵᱷᱩᱞ ᱴᱷᱤᱠ ᱞᱟᱹᱠᱛᱤ ᱥᱮ ᱟᱨᱡᱟᱣ ᱥᱮᱞᱮᱫ ᱞᱟᱹᱠᱛᱤ',
    'Fee and interest':
        'ᱯᱷᱤ ᱟᱨ ᱥᱩᱫ',
    'Total income for 2026-27':
        '2026-27 ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ',
    'Tax unpaid at the due date':
        'ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱵᱟᱝ ᱮᱢ ᱟᱠᱟᱱ ᱴᱮᱠᱥ',
    'Your tax less TDS and advance tax':
        'ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱠᱷᱚᱱ TDS ᱟᱨ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱠᱚᱢ ᱠᱟᱛᱮ',
    'Check another date':
        'ᱮᱴᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱧᱮᱞ ᱢᱮ',
    'Blank is today; pick a date to plan ahead':
        'ᱯᱷᱟᱸᱠᱟ ᱠᱷᱟᱱ ᱛᱮᱦᱮᱧ; ᱞᱟᱦᱟ ᱯᱞᱟᱱ ᱞᱟᱹᱜᱤᱫ ᱢᱟᱹᱦᱤᱛ ᱵᱟᱪᱷᱟᱣ ᱢᱮ',
    'Your routes':
        'ᱟᱢᱟᱜ ᱦᱚᱨ',
    'Choose whether you filed your 2026-27 return.':
        'ᱟᱢ 2026-27 ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱠᱟᱫᱟᱢ ᱥᱮ ᱵᱟᱝ ᱵᱟᱪᱷᱟᱣ ᱢᱮ᱾',
    'Work out the late fee and interest':
        'ᱞᱮᱴ ᱯᱷᱤ ᱟᱨ ᱥᱩᱫ ᱞᱮᱠᱷᱟ ᱢᱮ',
    'Work out the tax on an updated return':
        'ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱴᱮᱠᱥ ᱞᱮᱠᱷᱟ ᱢᱮ',
    '1 day left':
        '1 ᱫᱤᱱ ᱵᱟᱠᱤ',
    'today is the last day':
        'ᱛᱮᱦᱮᱧ ᱜᱮ ᱢᱩᱪᱟᱹᱫ ᱫᱤᱱ',
    'Every window for 2026-27 has closed.':
        '2026-27 ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱦᱚᱨ ᱵᱚᱱᱫᱚᱮᱱᱟ᱾',
    'Enter the tax unpaid at the due date to see the interest.':
        'ᱥᱩᱫ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱵᱟᱝ ᱮᱢ ᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱚᱞ ᱢᱮ᱾',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱮᱠᱮᱱ ᱟᱨᱡᱟᱣ ᱥᱮ ᱴᱮᱠᱥ ᱥᱮᱞᱮᱫ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾ ᱡᱟᱦᱟᱸ ᱵᱷᱩᱞ ᱛᱮ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱠᱚᱢᱚᱜ ᱠᱟᱱ ᱛᱟᱦᱮᱸᱱᱟ, ᱚᱱᱟ ᱱᱚᱶᱟ ᱞᱮᱠᱟ ᱵᱟᱝ ᱴᱷᱤᱠ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
    'Route':
        'ᱦᱚᱨ',
    'On this date':
        'ᱱᱚᱣᱟ ᱢᱟᱹᱦᱤᱛ ᱨᱮ',
    'Cost':
        'ᱠᱷᱚᱨᱚᱪ',
    'Original return':
        'ᱢᱩᱞ ᱨᱤᱴᱟᱨᱱ',
    'Belated return (not filed)':
        'ᱰᱷᱮᱨ ᱨᱤᱴᱟᱨᱱ (ᱵᱟᱝ ᱚᱞ ᱟᱠᱟᱱ)',
    'Revised return (filed)':
        'ᱥᱩᱫᱷᱨᱟᱳ ᱨᱤᱴᱟᱨᱱ (ᱚᱞ ᱟᱠᱟᱱ)',
    'Updated return':
        'ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ',
    'No fee':
        'ᱯᱷᱤ ᱵᱟᱹᱱᱩᱜ',
    'Fee by income':
        'ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟᱛᱮ ᱯᱷᱤ',
    'Fee by income, plus interest':
        'ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟᱛᱮ ᱯᱷᱤ, ᱥᱟᱶ ᱥᱩᱫ',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'ᱱᱚᱣᱟ ᱛᱮ ᱛᱷᱤᱠᱚᱜᱼᱟ ᱯᱷᱤ $1 ᱥᱮ $2 ᱦᱩᱭᱩᱜᱼᱟ'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 ᱦᱟᱵᱤᱪ ᱟᱨᱡᱟᱣ ᱨᱮ $1 ᱟᱨ ᱚᱱᱟ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱨᱮ $3 (ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱞᱟᱹᱠᱛᱤ ᱵᱟᱝ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ ᱯᱷᱤ ᱵᱟᱹᱱᱩᱜ)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 ᱦᱟᱵᱤᱪ ᱟᱨᱡᱟᱣ ᱨᱮ $1 ᱟᱨ ᱚᱱᱟ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱨᱮ $3'),
    ('^(\\d+) days left$',
     '$1 ᱫᱤᱱ ᱵᱟᱠᱤ'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'ᱚᱞ ᱞᱟᱹᱠᱛᱤ ᱡᱟᱦᱱᱟᱜ ᱵᱟᱹᱱᱩᱜ: $1ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱚᱱᱟ ᱞᱮᱠᱟ ᱜᱮ ᱛᱟᱦᱮᱸᱱᱟ$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱦᱚᱨ ᱵᱚᱱᱫᱚᱮᱱᱟ: $1ᱪᱟᱨᱴᱟᱨᱰ ᱮᱠᱟᱣᱩᱱᱴᱮᱱᱴ ᱥᱟᱶ ᱜᱟᱞᱢᱟᱨᱟᱣ ᱢᱮ$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27 $1 ᱨᱮ ᱢᱩᱪᱟᱹᱫᱚᱜᱼᱟ: $2ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ $3 ᱦᱟᱵᱤᱪ ᱚᱞ ᱞᱟᱹᱠᱛᱤᱭᱟ$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ $1 ᱦᱟᱵᱤᱪ ᱚᱞ ᱞᱟᱹᱠᱛᱤᱭᱟ: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'ᱰᱷᱮᱨ ᱨᱤᱴᱟᱨᱱ $1 ᱦᱟᱵᱤᱪ ᱡᱷᱤᱡ ᱢᱮᱱᱟᱜᱼᱟ: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'ᱰᱷᱮᱨ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ $1 ᱨᱮ ᱵᱚᱱᱫᱚᱮᱱᱟ: $2ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱥᱮ ᱰᱷᱮᱨ ᱤᱢᱟᱹ$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱥᱩᱫᱷᱨᱟᱳ ᱢᱮ: $1$2 ᱦᱟᱵᱤᱪ ᱡᱷᱤᱡ$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'ᱥᱩᱫᱷᱨᱟᱳ ᱚᱠᱛᱚ $1 ᱨᱮ ᱵᱚᱱᱫᱚᱮᱱᱟ: $2ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 ᱨᱤᱴᱟᱨᱱ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱢᱩᱪᱟᱹᱫ ᱛᱟᱭᱚᱢ, ᱤ-ᱯᱷᱟᱭᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ ᱨᱮ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱯᱷᱚᱨᱢ ᱦᱮᱡ ᱠᱷᱟᱱ ᱜᱮ ᱚᱞ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾ $1 ᱦᱟᱵᱤᱪ ᱚᱞ ᱠᱷᱟᱱ ᱞᱮᱴ ᱯᱷᱤ ᱵᱟᱹᱱᱩᱜ, ᱰᱷᱮᱨ ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱦᱚᱸ ᱵᱟᱹᱱᱩᱜ᱾'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 ᱦᱟᱵᱤᱪ ᱚᱞ ᱠᱷᱟᱱ ᱞᱮᱴ ᱯᱷᱤ ᱵᱟᱹᱱᱩᱜ, ᱰᱷᱮᱨ ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱦᱚᱸ ᱵᱟᱹᱱᱩᱜ᱾'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ $1 ᱛᱟᱦᱮᱸᱠᱟᱱᱟ᱾ ᱱᱤᱛ ᱚᱞ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱨᱮ $2 ᱞᱮᱴ ᱯᱷᱤ (ᱫᱷᱟᱨᱟ 428(a)) ᱞᱟᱹᱜᱤᱫᱼᱟ, ᱟᱨ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱵᱟᱝ ᱮᱢ ᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱨᱮ ᱡᱚᱛᱚ ᱪᱟᱸᱫᱚ ᱥᱮ ᱪᱟᱸᱫᱚ ᱨᱮᱭᱟᱜ ᱦᱟᱹᱴᱤᱧ ᱞᱟᱹᱜᱤᱫ $3 ᱥᱩᱫ (ᱫᱷᱟᱨᱟ 423)᱾ $4ᱞᱮᱴ ᱯᱷᱟᱭᱤᱞᱤᱝ ᱯᱷᱤ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ$5 ᱧᱮᱞ ᱢᱮ᱾'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 ᱨᱮᱭᱟᱜ ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ (ᱫᱷᱟᱨᱟ 263(6)) $1 ᱦᱟᱵᱤᱪ ᱡᱷᱤᱡ ᱢᱮᱱᱟᱜᱼᱟ᱾ ᱱᱚᱣᱟ ᱨᱮ ᱴᱮᱠᱥ ᱵᱟᱹᱲᱛᱤ ᱦᱩᱭ ᱞᱟᱹᱠᱛᱤᱭᱟ: ᱱᱚᱣᱟ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱠᱚᱢ ᱥᱮ ᱨᱤᱯᱷᱟᱱᱰ ᱵᱟᱹᱲᱛᱤ ᱵᱟᱝ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ, ᱟᱨ ᱥᱮᱨᱢᱟ ᱨᱮ ᱢᱤᱫᱜᱮ ᱦᱩᱭᱩᱜᱼᱟ᱾ $2 ᱦᱟᱵᱤᱪ ᱚᱞ ᱠᱷᱟᱱ ᱴᱮᱠᱥ ᱟᱨ ᱥᱩᱫ ᱨᱮᱭᱟᱜ $3 ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱼᱟ (ᱫᱷᱟᱨᱟ 267(5))᱾ $4ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ$5 ᱧᱮᱞ ᱢᱮ᱾'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'ᱰᱷᱮᱨ ᱤᱢᱟᱹ ᱛᱟᱭᱚᱢ ᱨᱤᱴᱟᱨᱱ: ᱨᱤᱯᱷᱟᱱᱰ ᱦᱟᱛᱟᱣ ᱞᱟᱹᱠᱛᱤ ᱥᱮ ᱠᱷᱚᱛᱤ ᱞᱟᱦᱟ ᱤᱫᱤ ᱞᱟᱹᱠᱛᱤ, ᱟᱨ ᱥᱟᱹᱨᱤ ᱮᱴᱠᱮᱴᱚᱬᱮ ᱢᱮᱱᱟᱜ ᱠᱷᱟᱱ, ᱟᱢ ᱰᱷᱮᱨ ᱤᱢᱟᱹ (condonation) ᱠᱩᱞᱤ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱢ ᱟᱨ ᱢᱟᱱᱟᱣ ᱛᱟᱭᱚᱢ ᱜᱮ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱢ᱾ ᱨᱤᱴᱟᱨᱱ ᱯᱷᱟᱭᱤᱞᱤᱝ ᱜᱟᱭᱤᱰ ᱨᱮ $1ᱰᱷᱮᱨ ᱤᱢᱟᱹ ᱛᱟᱭᱚᱢ ᱯᱷᱟᱭᱤᱞᱤᱝ$2 ᱧᱮᱞ ᱢᱮ᱾'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 ᱦᱟᱵᱤᱪ ᱥᱩᱫᱷᱨᱟᱳ ᱠᱷᱟᱱ ᱯᱷᱤ ᱵᱟᱹᱱᱩᱜ; ᱱᱚᱣᱟ ᱫᱚ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱟᱨᱮ ᱪᱟᱸᱫᱚ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱠᱟᱱᱟ᱾ ᱚᱱᱟ ᱛᱟᱭᱚᱢ ᱯᱷᱤ $2 (ᱫᱷᱟᱨᱟ 428(b))᱾'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 ᱛᱟᱭᱚᱢ, ᱢᱮᱱᱮᱛᱮ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱟᱨᱮ ᱪᱟᱸᱫᱚ ᱛᱟᱭᱚᱢ, ᱥᱩᱫᱷᱨᱟᱳ ᱨᱤᱴᱟᱨᱱ ᱨᱮ $2 ᱯᱷᱤ ᱞᱟᱹᱜᱤᱫᱼᱟ (ᱫᱷᱟᱨᱟ 428(b))᱾'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'ᱥᱩᱫᱷᱨᱟᱳ ᱨᱤᱴᱟᱨᱱ ᱟᱢ ᱚᱞ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱡᱟᱭᱜᱟ ᱦᱟᱛᱟᱣᱟ: ᱟᱨᱡᱟᱣ, ᱠᱟᱴᱟᱣ, TDS ᱠᱨᱮᱰᱤᱴ ᱥᱮ ᱵᱤᱵᱨᱚᱬ᱾ $1ᱥᱩᱫᱷᱨᱟᱳ ᱨᱤᱴᱟᱨᱱ ᱧᱮᱞ ᱧᱟᱯᱟᱢ$2 ᱧᱮᱞ ᱢᱮ᱾'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'ᱡᱟᱦᱟᱸ ᱵᱷᱩᱞ ᱧᱟᱢ ᱠᱷᱟᱱ ᱥᱩᱫᱷᱨᱟᱳ ᱨᱤᱴᱟᱨᱱ $1 ᱦᱟᱵᱤᱪ ᱡᱷᱤᱡ ᱢᱮᱱᱟᱜᱼᱟ᱾ $2ᱥᱩᱫᱷᱨᱟᱳ ᱨᱤᱴᱟᱨᱱ ᱧᱮᱞ ᱧᱟᱯᱟᱢ$3 ᱧᱮᱞ ᱢᱮ᱾'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ᱥᱩᱫᱷᱨᱟᱳ ᱚᱠᱛᱚ $1 ᱨᱮ ᱵᱚᱱᱫᱚᱮᱱᱟ᱾ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱨᱡᱟᱣ ᱧᱟᱢ ᱠᱷᱟᱱ ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ $2 ᱦᱟᱵᱤᱪ ᱡᱷᱤᱡ ᱢᱮᱱᱟᱜᱼᱟ᱾'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'ᱱᱟᱣᱟ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ $1 ᱦᱟᱵᱤᱪ ᱛᱟᱦᱮᱸᱠᱟᱱᱟ᱾ ᱚᱱᱟ ᱛᱟᱭᱚᱢ ᱦᱚᱸ ᱵᱤᱵᱷᱟᱜ ᱫᱚᱦᱲᱟ ᱴᱷᱤᱠ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ᱾'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'ᱢᱟᱹᱦᱤᱛ ᱯᱟᱨᱚᱢ ᱠᱷᱟᱱ ᱰᱷᱮᱨ ᱨᱤᱴᱟᱨᱱ $1 ᱦᱟᱵᱤᱪ ᱡᱷᱤᱡ ᱢᱮᱱᱟᱜᱼᱟ, $2 ᱞᱮᱴ ᱯᱷᱤ (ᱫᱷᱟᱨᱟ 428(a)) ᱟᱨ ᱵᱟᱝ ᱮᱢ ᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱨᱮ ᱪᱟᱸᱫᱚ ᱯᱤᱪᱷᱤ $3 ᱥᱩᱫ (ᱫᱷᱟᱨᱟ 423) ᱥᱟᱶ᱾'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ᱵᱟᱠᱤ ᱴᱮᱠᱥ ᱨᱮ ᱥᱩᱫ: $4 ᱦᱟᱵᱤᱪ $3 ᱪᱟᱸᱫᱚ ᱨᱮᱭᱟᱜ $2, ᱟᱨ $6 ᱨᱮ ᱚᱞ ᱠᱷᱟᱱ $5᱾'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 ᱦᱟᱵᱤᱪ ᱡᱷᱤᱡ (ᱚᱞ ᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱛᱟᱭᱚᱢ ᱥᱟᱭᱫ $2 ᱨᱮᱭᱟᱜ ᱛᱟᱭᱚᱢ ᱫᱤᱱ ᱠᱷᱚᱱ ᱜᱮ: ᱯᱚᱨᱴᱟᱞ ᱨᱮ ᱧᱮᱞ ᱢᱮ)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ᱦᱟᱵᱤᱪ ᱡᱷᱤᱡ'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ᱠᱷᱚᱱ ᱵᱚᱱᱫᱚ'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ᱨᱮᱭᱟᱜ ᱛᱟᱭᱚᱢ ᱫᱤᱱ ᱠᱷᱚᱱ'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 ᱯᱷᱤ, ᱥᱟᱶ ᱥᱩᱫ'),
    ('^(₹[\\d,]+) fee$',
     '$1 ᱯᱷᱤ'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ᱦᱟᱵᱤᱪ ᱯᱷᱤ ᱵᱟᱹᱱᱩᱜ'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 ᱠᱷᱚᱱ $2 ᱦᱟᱵᱤᱪ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ'),
    ('^(\\d+%) more tax$',
     '$1 ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱧᱮᱞ ᱟᱠᱟᱱᱟ᱾ ᱡᱟᱦᱟᱸ ᱨᱤᱴᱟᱨᱱ ᱦᱚᱸ $2 ᱫᱤᱱ ᱵᱷᱤᱛᱨᱤ ᱤ-ᱵᱷᱮᱨᱤᱯᱷᱟᱭ ᱢᱮ, ᱵᱟᱝᱠᱷᱟᱱ ᱚᱱᱟ ᱵᱟᱝ ᱚᱞ ᱟᱠᱟᱱ ᱞᱮᱠᱟ ᱵᱩᱡᱷᱟᱹᱣᱚᱜᱼᱟ᱾ ᱱᱚᱣᱟ ᱫᱚ ᱵᱟᱰᱟᱭ ᱠᱟᱱᱟ, ᱥᱚᱞᱦᱟ ᱵᱟᱝ: ᱡᱟᱦᱟᱸ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱴᱷᱤᱠ ᱪᱟᱞᱟᱜ ᱠᱟᱱᱟ, ᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ ᱪᱟᱨᱴᱟᱨᱰ ᱮᱠᱟᱣᱩᱱᱴᱮᱱᱴ ᱥᱟᱶ ᱠᱩᱞᱤ ᱢᱮ᱾'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 ᱨᱤᱴᱟᱨᱱ ᱞᱟᱹᱜᱤᱫ ᱤᱧᱟᱜ ᱦᱚᱨ: $1'),
]
