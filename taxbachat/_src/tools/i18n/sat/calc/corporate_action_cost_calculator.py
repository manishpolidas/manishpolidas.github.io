"""sat page sat/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ᱵᱳᱱᱟᱥ, ᱨᱟᱭᱤᱴᱥ ᱟᱨ ᱰᱤᱢᱟᱨᱡᱟᱨ ᱠᱷᱚᱨᱚᱪ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    title='ᱵᱳᱱᱟᱥ ᱥᱮᱭᱟᱨ, ᱨᱟᱭᱤᱴᱥ ᱤᱥᱩ ᱟᱨ ᱰᱤᱢᱟᱨᱡᱟᱨ: ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱫᱚᱦᱚ ᱢᱟᱹᱦᱤᱛ' + " | " + C.SITE_NAME,
    desc='ᱵᱳᱱᱟᱥ ᱤᱥᱩ, ᱨᱟᱭᱤᱴᱥ ᱤᱥᱩ ᱥᱮ ᱰᱤᱢᱟᱨᱡᱟᱨ ᱛᱟᱭᱚᱢ ᱡᱚᱛᱚ ᱞᱚᱴ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱫᱚᱦᱚ ᱢᱟᱹᱦᱤᱛ, 2025 ᱟᱭᱤᱱ ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 90(6), 73 ᱟᱨ 2(101) ᱞᱮᱠᱟᱛᱮ᱾',
    blurb='ᱵᱳᱱᱟᱥ ᱥᱮᱭᱟᱨ, ᱨᱟᱭᱤᱴᱥ ᱥᱮᱭᱟᱨ ᱥᱮ ᱰᱤᱢᱟᱨᱡᱟᱨ ᱠᱷᱚᱱ ᱥᱮᱭᱟᱨ ᱧᱟᱢᱠᱮᱫᱟ? ᱡᱚᱛᱚ ᱞᱚᱴ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱫᱚᱦᱚ ᱢᱟᱹᱦᱤᱛ ᱧᱮᱞ ᱢᱮ᱾',
    h1='ᱵᱳᱱᱟᱥ, ᱨᱟᱭᱤᱴᱥ ᱟᱨ ᱰᱤᱢᱟᱨᱡᱟᱨ ᱠᱷᱚᱨᱚᱪ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    lede='ᱵᱳᱱᱟᱥ ᱤᱥᱩ, ᱨᱟᱭᱤᱴᱥ ᱤᱥᱩ ᱥᱮ ᱰᱤᱢᱟᱨᱡᱟᱨ ᱫᱚ ᱟᱢᱟᱜ ᱥᱮᱭᱟᱨ ᱠᱚ ᱮᱴᱟᱜ ᱮᱴᱟᱜ ᱞᱚᱴ ᱨᱮ ᱦᱟᱹᱴᱤᱧᱟ, ᱡᱚᱛᱚ ᱨᱮᱭᱟᱜ ᱟᱡᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱢᱟᱹᱦᱤᱛ᱾ ᱟᱢ ᱴᱷᱮᱱ ᱢᱮᱱᱟᱜ ᱥᱮᱭᱟᱨ ᱟᱨ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱥᱚᱨᱛᱚ ᱥᱮᱞᱮᱫ ᱢᱮ᱾ ᱡᱚᱛᱚ ᱞᱚᱴ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ, ᱢᱤᱛ ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ, ᱚᱠᱟ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱜᱼᱟ ᱟᱨ ᱪᱮᱫ ᱡᱷᱚᱜ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱦᱩᱭᱩᱜᱼᱟ, ᱧᱮᱞᱚᱜᱼᱟ᱾',
    small='ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱦᱟᱹᱴᱤᱧ ᱠᱚ ᱵᱟᱝ ᱞᱮᱠᱷᱟᱜᱼᱟ᱾ ᱩᱫᱩᱜ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ 12 ᱪᱟᱸᱫᱚ (ᱞᱤᱥᱴᱮᱰ) ᱥᱮ 24 ᱪᱟᱸᱫᱚ ᱯᱩᱨᱟᱹᱣ ᱛᱟᱭᱚᱢ ᱟᱭᱟᱢ ᱫᱤᱱ ᱠᱷᱚᱱ ᱞᱚᱴ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱦᱩᱭᱩᱜᱼᱟ, ᱚᱱᱟᱛᱮ ᱴᱷᱤᱠ ᱥᱮᱨᱢᱟ ᱯᱩᱨᱟᱹᱣ ᱫᱤᱱ ᱟᱠᱷᱨᱤᱧ ᱫᱚ ᱱᱤᱛᱚᱜ ᱦᱚᱸ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱠᱟᱱᱟ᱾ ᱥᱟᱹᱨᱤ ᱞᱮᱠᱷᱟ ᱟᱢᱟᱜ ᱠᱚᱱᱴᱨᱮᱠᱴ ᱱᱚᱴ ᱟᱨ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ ᱛᱮ ᱴᱷᱤᱠᱚᱜᱼᱟ᱾ ' + SHORT,
    secs=[
        ('ᱡᱚᱛᱚ ᱠᱚᱨᱯᱚᱨᱮᱴ ᱮᱠᱥᱚᱱ ᱨᱮᱭᱟᱜ ᱱᱤᱭᱚᱢ', [
            'ᱵᱳᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱵᱟᱹᱱᱩᱜ, ᱟᱨ ᱩᱱᱠᱩ ᱦᱟᱹᱴᱤᱧ (allotment) ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 90(6)(d), ᱢᱟᱨᱮ 55(2)(aa); ᱫᱷᱟᱨᱟ 2(101))᱾ ᱢᱩᱞ ᱥᱮᱭᱟᱨ ᱫᱚ ᱟᱡᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱢᱟᱹᱦᱤᱛ ᱫᱚᱦᱚᱭᱟ᱾ ᱦᱟᱛᱟᱣ ᱨᱟᱭᱤᱴᱥ ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱫᱚ ᱟᱢ ᱮᱢ ᱟᱠᱟᱱ ᱴᱟᱠᱟ ᱜᱮ (ᱫᱷᱟᱨᱟ 90(6)(c)), ᱟᱨ ᱦᱟᱹᱴᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱜᱼᱟ᱾ ᱟᱠᱷᱨᱤᱧ ᱥᱮ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱨᱟᱭᱤᱴᱥ ᱦᱚᱠ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱵᱟᱹᱱᱩᱜ, ᱚᱯᱷᱟᱨ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 90(6)(b))᱾',
            'ᱰᱤᱢᱟᱨᱡᱟᱨ ᱨᱮ ᱱᱟᱣᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱫᱚ ᱟᱢᱟᱜ ᱢᱩᱞ ᱠᱷᱚᱨᱚᱪ ᱨᱮᱭᱟᱜ A × B ÷ C, ᱵᱟᱠᱤ ᱢᱩᱞ ᱥᱮᱭᱟᱨ ᱴᱷᱮᱱ ᱛᱟᱦᱮᱸᱭᱟ (ᱫᱷᱟᱨᱟ 73, ᱛᱟᱞᱤᱠᱟ: ᱞᱮᱠᱷᱟ 14 ᱟᱨ 15, ᱢᱟᱨᱮ 49(2C) ᱟᱨ (2D))᱾ B ᱫᱚ ᱰᱤᱢᱟᱨᱡᱟᱨ ᱨᱮ ᱥᱮᱞᱮᱫ ᱟᱠᱟᱱ ᱥᱟᱢᱯᱚᱛᱤ ᱨᱮᱭᱟᱜ ᱱᱮᱴ ᱵᱩᱠ ᱵᱷᱮᱞᱭᱩ, C ᱫᱚ ᱰᱤᱢᱟᱨᱡᱟᱨ ᱞᱟᱦᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱱᱮᱴᱣᱟᱨᱛᱷ: ᱮᱢ ᱟᱠᱟᱱ ᱥᱮᱭᱟᱨ ᱯᱩᱸᱡᱤ ᱟᱨ ᱥᱟᱫᱷᱟᱨᱚᱬ ᱨᱤᱡᱟᱨᱵᱷ (ᱫᱷᱟᱨᱟ 73(2)(c))᱾ ᱱᱟᱣᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱵᱷᱟᱨᱚᱛ ᱨᱮᱭᱟᱜ ᱠᱷᱟᱱ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ ᱫᱚ ᱢᱩᱞ ᱥᱮᱭᱟᱨ ᱠᱤᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 2(101))᱾',
        ]),
        ('ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱥᱮ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ', [
            'ᱵᱷᱟᱨᱚᱛ ᱨᱮᱭᱟᱜ ᱥᱴᱚᱠ ᱮᱠᱥᱪᱮᱧᱡ ᱨᱮ ᱞᱤᱥᱴᱮᱰ ᱥᱮᱭᱟᱨ 12 ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱫᱚᱦᱚ ᱠᱷᱟᱱ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ; ᱟᱱ-ᱞᱤᱥᱴᱮᱰ ᱥᱮ ᱵᱤᱫᱮᱥ ᱥᱮᱭᱟᱨ 24 ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ (ᱫᱷᱟᱨᱟ 2(101), ᱢᱟᱨᱮ 2(42A))᱾ ᱵᱳᱱᱟᱥ ᱟᱨ ᱨᱟᱭᱤᱴᱥ ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱷᱟ ᱦᱟᱹᱴᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱮᱴᱟᱜ ᱮᱦᱚᱵᱚᱜᱼᱟ, ᱚᱱᱟᱛᱮ ᱢᱩᱞ ᱥᱮᱭᱟᱨ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ ᱦᱚᱸ ᱱᱚᱶᱟ ᱠᱚ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
            'ᱥᱮᱭᱟᱨ ᱧᱟᱢ ᱫᱚ ᱟᱠᱷᱨᱤᱧ ᱫᱚ ᱵᱟᱝ ᱠᱟᱱᱟ᱾ ᱟᱵᱚᱣᱟᱜ ᱵᱩᱡᱷᱟᱹᱣ ᱛᱮ ᱴᱮᱠᱥ ᱫᱚ ᱟᱠᱷᱨᱤᱧ ᱡᱚᱠᱷᱚᱱ ᱜᱮ ᱞᱟᱜᱟᱜᱼᱟ, ᱟᱨ ᱚᱱ ᱡᱚᱠᱷᱚᱱ ᱱᱚᱣᱟ ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱢᱟᱹᱦᱤᱛ ᱠᱟᱹᱢᱤ ᱨᱮ ᱦᱮᱡᱚᱜᱼᱟ᱾',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'ᱠᱚᱨᱯᱚᱨᱮᱴ ᱮᱠᱥᱚᱱ',
    'What did the company do?':
        'ᱠᱚᱢᱯᱟᱱᱤ ᱪᱮᱫ ᱠᱟᱹᱢᱤ ᱠᱮᱫᱟ?',
    'Bonus issue':
        'ᱵᱳᱱᱟᱥ ᱤᱥᱩ',
    'Rights issue':
        'ᱨᱟᱭᱤᱴᱥ ᱤᱥᱩ',
    'Demerger':
        'ᱰᱤᱢᱟᱨᱡᱟᱨ',
    'Are the shares listed on a stock exchange in India?':
        'ᱥᱮᱭᱟᱨ ᱠᱚ ᱵᱷᱟᱨᱚᱛ ᱨᱮᱭᱟᱜ ᱢᱤᱫ ᱥᱴᱚᱠ ᱮᱠᱥᱪᱮᱧᱡ ᱨᱮ ᱞᱤᱥᱴᱮᱰ ᱢᱮᱱᱟᱜ-ᱟ ᱥᱮ?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'ᱞᱤᱥᱴᱮᱰ: 12 ᱪᱟᱸᱫᱚ ᱛᱟᱭᱚᱢ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ᱾ ᱵᱟᱝᱠᱷᱟᱱ 24 ᱪᱟᱸᱫᱚ ᱛᱟᱭᱚᱢ (ᱫᱷᱟᱨᱟ 2(101))',
    'Your shares before it':
        'ᱚᱱᱟ ᱞᱟᱦᱟ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱥᱮᱭᱟᱨ',
    'Number of shares you held':
        'ᱟᱢ ᱴᱷᱮᱱ ᱛᱤᱱᱟᱹᱜ ᱥᱮᱭᱟᱨ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ',
    'Before the bonus, rights or demerger':
        'ᱵᱳᱱᱟᱥ, ᱨᱟᱭᱤᱴᱥ ᱥᱮ ᱰᱤᱢᱟᱨᱡᱟᱨ ᱞᱟᱦᱟ',
    'What you paid for them, in all':
        'ᱩᱱᱠᱩ ᱞᱟᱹᱜᱤᱫ ᱡᱚᱛᱚᱛᱮ ᱛᱤᱱᱟᱹᱜ ᱮᱢ ᱠᱟᱫᱟ',
    '₹, with the charges of buying':
        '₹, ᱠᱤᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ ᱥᱟᱶ',
    'Date you bought them':
        'ᱟᱢ ᱩᱱᱠᱩ ᱪᱮᱫ ᱡᱷᱚᱜ ᱠᱤᱨᱤᱧ ᱠᱮᱫᱟ',
    'Shares bought on different days: one purchase at a time':
        'ᱮᱴᱟᱜ ᱮᱴᱟᱜ ᱫᱤᱱ ᱠᱤᱨᱤᱧ ᱥᱮᱭᱟᱨ: ᱢᱤᱫ ᱫᱷᱟᱣ ᱨᱮ ᱢᱤᱫ ᱠᱤᱨᱤᱧ',
    'The company’s terms':
        'ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱥᱚᱨᱛᱚ',
    'New shares in the ratio':
        'ᱮᱱᱛᱮᱞᱮᱠᱷᱟ ᱨᱮ ᱱᱟᱣᱟ ᱥᱮᱭᱟᱨ',
    'The first number: 1 in a 1:2 ratio':
        'ᱯᱩᱭᱞᱩ ᱞᱮᱠᱷᱟ: 1:2 ᱮᱱᱛᱮᱞᱮᱠᱷᱟ ᱨᱮ 1',
    'For every this many shares held':
        'ᱡᱚᱛᱚ ᱱᱚᱠᱟ ᱥᱮᱭᱟᱨ ᱨᱮ',
    'The second number: 2 in a 1:2 ratio':
        'ᱫᱚᱥᱟᱨ ᱞᱮᱠᱷᱟ: 1:2 ᱮᱱᱛᱮᱞᱮᱠᱷᱟ ᱨᱮ 2',
    'Date of allotment':
        'ᱦᱟᱹᱴᱤᱧ (allotment) ᱢᱟᱹᱦᱤᱛ',
    'For rights you sold, the date of the offer':
        'ᱟᱠᱷᱨᱤᱧ ᱨᱟᱭᱤᱴᱥ ᱞᱟᱹᱜᱤᱫ ᱚᱯᱷᱟᱨ ᱢᱟᱹᱦᱤᱛ',
    'Did you take the rights shares?':
        'ᱟᱢ ᱨᱟᱭᱤᱴᱥ ᱥᱮᱭᱟᱨ ᱦᱟᱛᱟᱣ ᱠᱮᱫᱟ ᱥᱮ?',
    'Yes, I paid for them':
        'ᱦᱮᱸ, ᱤᱧ ᱩᱱᱠᱩᱣᱟᱜ ᱴᱟᱠᱟ ᱮᱢ ᱠᱮᱫᱟ',
    'No, I sold or gave up the right':
        'ᱵᱟᱝ, ᱤᱧ ᱦᱚᱠ ᱟᱠᱷᱨᱤᱧ ᱠᱮᱫᱟ ᱥᱮ ᱵᱟᱹᱜᱤ ᱠᱮᱫᱟ',
    'Price paid per rights share':
        'ᱢᱤᱛ ᱨᱟᱭᱤᱴᱥ ᱥᱮᱭᱟᱨ ᱨᱮ ᱮᱢ ᱟᱠᱟᱱ ᱫᱟᱢ',
    '₹, as in the offer':
        '₹, ᱚᱯᱷᱟᱨ ᱨᱮ ᱡᱮᱞᱮᱠᱟ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ',
    'What did the company publish?':
        'ᱠᱚᱢᱯᱟᱱᱤ ᱪᱮᱫ ᱯᱟᱨᱥᱟᱞ ᱠᱮᱫᱟ?',
    'Net book value and net worth':
        'ᱱᱮᱴ ᱵᱩᱠ ᱵᱷᱮᱞᱭᱩ ᱟᱨ ᱱᱮᱴᱣᱟᱨᱛᱷ',
    'A cost split percentage':
        'ᱠᱷᱚᱨᱚᱪ ᱦᱟᱹᱴᱤᱧ ᱨᱮᱭᱟᱜ ᱯᱨᱚᱛᱤᱥᱚᱛ',
    'Net book value of the assets transferred':
        'ᱰᱤᱢᱟᱨᱡᱟᱨ ᱨᱮ ᱥᱮᱞᱮᱫ ᱟᱠᱟᱱ ᱥᱟᱢᱯᱚᱛᱤ ᱨᱮᱭᱟᱜ ᱱᱮᱴ ᱵᱩᱠ ᱵᱷᱮᱞᱭᱩ (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'ᱠᱚᱢᱯᱟᱱᱤ ᱡᱮᱞᱮᱠᱟ ᱯᱟᱨᱥᱟᱞ ᱠᱮᱫᱟ, ᱡᱟᱦᱟᱱ ᱮᱠᱟᱭ ᱨᱮ, ᱡᱮᱞᱮᱠᱟ ₹ ᱠᱚᱨᱚᱲ',
    'Net worth of the company before the demerger':
        'ᱰᱤᱢᱟᱨᱡᱟᱨ ᱞᱟᱦᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱱᱮᱴᱣᱟᱨᱛᱷ',
    'Paid-up capital plus general reserves, in the same unit':
        'ᱮᱢ ᱟᱠᱟᱱ ᱯᱩᱸᱡᱤ ᱟᱨ ᱥᱟᱫᱷᱟᱨᱚᱬ ᱨᱤᱡᱟᱨᱵᱷ, ᱚᱱᱟ ᱜᱮ ᱮᱠᱟᱭ ᱨᱮ',
    'Share of the cost for the new company, in %':
        'ᱱᱟᱣᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱦᱟᱹᱴᱤᱧ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ, % ᱨᱮ',
    'From the company’s note to shareholders':
        'ᱥᱮᱭᱟᱨ ᱫᱚᱦᱚᱭᱤᱡ ᱠᱚ ᱞᱟᱹᱜᱤᱫ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱱᱚᱴ ᱠᱷᱚᱱ',
    'Enter your shares and the company’s terms to see each lot.':
        'ᱡᱚᱛᱚ ᱞᱚᱴ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱟᱢᱟᱜ ᱥᱮᱭᱟᱨ ᱟᱨ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱥᱚᱨᱛᱚ ᱥᱮᱞᱮᱫ ᱢᱮ᱾',
    'Your lots':
        'ᱟᱢᱟᱜ ᱞᱚᱴ',
    'Short-term or long-term on the sale date':
        'ᱟᱠᱷᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱥᱮ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ',
    'Tax on the shares you sell':
        'ᱟᱠᱷᱨᱤᱧ ᱥᱮᱭᱟᱨ ᱨᱮ ᱴᱮᱠᱥ',
    'Check the dates.':
        'ᱢᱟᱹᱦᱤᱛ ᱠᱚ ᱧᱮᱞ ᱢᱮ᱾',
    'Enter the number of shares you held and the date you bought them.':
        'ᱟᱢ ᱴᱷᱮᱱ ᱛᱤᱱᱟᱹᱜ ᱥᱮᱭᱟᱨ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ ᱟᱨ ᱪᱮᱫ ᱡᱷᱚᱜ ᱠᱤᱨᱤᱧ ᱠᱮᱫᱟ, ᱥᱮᱞᱮᱫ ᱢᱮ᱾',
    'Enter what you paid for the shares.':
        'ᱥᱮᱭᱟᱨ ᱞᱟᱹᱜᱤᱫ ᱟᱢ ᱡᱟᱦᱟᱸ ᱮᱢ ᱠᱟᱫᱟ, ᱥᱮᱞᱮᱫ ᱢᱮ᱾',
    'Enter the ratio: new shares for every so many shares held.':
        'ᱮᱱᱛᱮᱞᱮᱠᱷᱟ ᱥᱮᱞᱮᱫ ᱢᱮ: ᱡᱚᱛᱚ ᱱᱚᱠᱟ ᱥᱮᱭᱟᱨ ᱨᱮ ᱛᱤᱱᱟᱹᱜ ᱱᱟᱣᱟ ᱥᱮᱭᱟᱨ᱾',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'ᱱᱚᱣᱟ ᱮᱱᱛᱮᱞᱮᱠᱷᱟ ᱨᱮ ᱟᱢ ᱢᱤᱫᱴᱟᱹᱝ ᱦᱚᱸ ᱱᱟᱣᱟ ᱥᱮᱭᱟᱨ ᱵᱟᱢ ᱧᱟᱢᱟ᱾ ᱮᱱᱛᱮᱞᱮᱠᱷᱟ ᱟᱨ ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱷᱟ ᱧᱮᱞ ᱢᱮ᱾',
    'Enter the date of the offer.':
        'ᱚᱯᱷᱟᱨ ᱢᱟᱹᱦᱤᱛ ᱥᱮᱞᱮᱫ ᱢᱮ᱾',
    'Enter the date of allotment.':
        'ᱦᱟᱹᱴᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱥᱮᱞᱮᱫ ᱢᱮ᱾',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'ᱦᱟᱹᱴᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱫᱚ ᱥᱮᱭᱟᱨ ᱠᱤᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱞᱟᱦᱟ ᱨᱮ᱾ ᱵᱟᱨᱭᱟ ᱢᱟᱹᱦᱤᱛ ᱦᱚᱸ ᱧᱮᱞ ᱢᱮ᱾',
    'Enter the price you paid per rights share.':
        'ᱢᱤᱛ ᱨᱟᱭᱤᱴᱥ ᱥᱮᱭᱟᱨ ᱨᱮ ᱮᱢ ᱟᱠᱟᱱ ᱫᱟᱢ ᱥᱮᱞᱮᱫ ᱢᱮ᱾',
    'Enter the net book value and the net worth the company published.':
        'ᱠᱚᱢᱯᱟᱱᱤ ᱯᱟᱨᱥᱟᱞ ᱟᱠᱟᱱ ᱱᱮᱴ ᱵᱩᱠ ᱵᱷᱮᱞᱭᱩ ᱟᱨ ᱱᱮᱴᱣᱟᱨᱛᱷ ᱥᱮᱞᱮᱫ ᱢᱮ᱾',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'ᱱᱮᱴ ᱵᱩᱠ ᱵᱷᱮᱞᱭᱩ ᱫᱚ ᱱᱮᱴᱣᱟᱨᱛᱷ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ: ᱱᱚᱣᱟ ᱛᱮ ᱱᱟᱣᱟ ᱥᱮᱭᱟᱨ ᱨᱮ ᱟᱢᱟᱜ ᱡᱚᱛᱚ ᱠᱷᱚᱨᱚᱪ ᱠᱷᱚᱱ ᱦᱚᱸ ᱵᱟᱹᱲᱛᱤ ᱪᱟᱞᱟᱜᱼᱟ᱾ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱷᱟ ᱠᱚ ᱧᱮᱞ ᱢᱮ᱾',
    'Lot':
        'ᱞᱚᱴ',
    'Shares':
        'ᱥᱮᱭᱟᱨ',
    'Cost per share':
        'ᱢᱤᱛ ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ',
    'Held from':
        'ᱚᱠᱟ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ',
    'Long-term if sold from':
        'ᱱᱚᱣᱟ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱟᱱ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ',
    'Original shares':
        'ᱢᱩᱞ ᱥᱮᱭᱟᱨ',
    'Original shares, after the demerger':
        'ᱢᱩᱞ ᱥᱮᱭᱟᱨ, ᱰᱤᱢᱟᱨᱡᱟᱨ ᱛᱟᱭᱚᱢ',
    'Bonus shares':
        'ᱵᱳᱱᱟᱥ ᱥᱮᱭᱟᱨ',
    'Rights shares':
        'ᱨᱟᱭᱤᱴᱥ ᱥᱮᱭᱟᱨ',
    'Rights entitlement sold':
        'ᱟᱠᱷᱨᱤᱧ ᱨᱟᱭᱤᱴᱥ ᱦᱚᱠ',
    'New company’s shares':
        'ᱱᱟᱣᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ',
    'New shares':
        'ᱱᱟᱣᱟ ᱥᱮᱭᱟᱨ',
    'Cost of the bonus shares':
        'ᱵᱳᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ',
    'Nil (section 90(6)(d))':
        'ᱵᱟᱹᱱᱩᱜ (ᱫᱷᱟᱨᱟ 90(6)(d))',
    'Cost of the rights shares':
        'ᱨᱟᱭᱤᱴᱥ ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ',
    'Cost of the rights entitlement':
        'ᱨᱟᱭᱤᱴᱥ ᱦᱚᱠ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ',
    'Nil (section 90(6)(b))':
        'ᱵᱟᱹᱱᱩᱜ (ᱫᱷᱟᱨᱟ 90(6)(b))',
    'New company’s share of the cost':
        'ᱱᱟᱣᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱦᱟᱹᱴᱤᱧ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ',
    'Left with the original shares':
        'ᱢᱩᱞ ᱥᱮᱭᱟᱨ ᱴᱷᱮᱱ ᱵᱟᱠᱤ ᱠᱷᱚᱨᱚᱪ',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'ᱨᱟᱭᱤᱴᱥ ᱦᱚᱠ ᱫᱚ 12 ᱪᱟᱸᱫᱚ ᱱᱤᱭᱚᱢ ᱞᱟᱹᱜᱤᱫ ᱞᱤᱥᱴᱮᱰ ᱞᱮᱠᱟ ᱵᱟᱰᱟᱭᱚᱜᱼᱟ ᱥᱮ ᱵᱟᱝ, ᱱᱚᱸᱰᱮ ᱵᱟᱝ ᱴᱷᱤᱠ ᱟᱠᱟᱱᱟ᱾ ᱡᱟᱹᱥᱛᱤ ᱦᱚᱠ ᱫᱚ ᱚᱯᱷᱟᱨ ᱛᱟᱭᱚᱢ ᱛᱤᱱᱟᱹᱜ ᱦᱟᱯᱛᱟ ᱨᱮ ᱜᱮ ᱟᱠᱷᱨᱤᱧᱚᱜᱼᱟ, ᱚᱱᱟ ᱵᱟᱨᱭᱟ ᱦᱟᱹᱞᱚᱛ ᱨᱮ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱜᱮ᱾',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'ᱟᱵᱚᱣᱟᱜ ᱵᱩᱡᱷᱟᱹᱣ ᱛᱮ ᱱᱟᱣᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱵᱷᱟᱨᱚᱛ ᱨᱮᱭᱟᱜ ᱠᱚᱢᱯᱟᱱᱤ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ ᱜᱮ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ ᱫᱚ ᱟᱢᱟᱜ ᱠᱤᱨᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱫᱚᱦᱚᱭᱟ (ᱫᱷᱟᱨᱟ 2(101))᱾ ᱱᱮᱴᱣᱟᱨᱛᱷ ᱫᱚ ᱰᱤᱢᱟᱨᱡᱟᱨ ᱞᱟᱦᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱠᱷᱟᱛᱟ ᱨᱮ ᱮᱢ ᱟᱠᱟᱱ ᱥᱮᱭᱟᱨ ᱯᱩᱸᱡᱤ ᱟᱨ ᱥᱟᱫᱷᱟᱨᱚᱬ ᱨᱤᱡᱟᱨᱵᱷ ᱠᱟᱱᱟ (ᱫᱷᱟᱨᱟ 73(2)(c))᱾ ᱠᱚᱢᱯᱟᱱᱤ ᱯᱟᱨᱥᱟᱞ ᱟᱠᱟᱱ ᱞᱮᱠᱷᱟ ᱜᱮ ᱵᱮᱵᱷᱟᱨ ᱢᱮ᱾',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱦᱟᱹᱴᱤᱧ ᱠᱚ ᱵᱟᱝ ᱞᱮᱠᱷᱟ ᱟᱠᱟᱱᱟ; ᱠᱚᱢᱯᱟᱱᱤ ᱠᱚ ᱡᱟᱹᱥᱛᱤ ᱚᱱᱟ ᱵᱚᱫᱚᱞ ᱨᱮ ᱱᱚᱜᱚᱫ ᱠᱚ ᱮᱢᱚᱜᱼᱟ᱾ ᱟᱢᱟᱜ ᱰᱤᱢᱮᱴ ᱠᱷᱟᱛᱟ ᱨᱮ ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱷᱟ ᱧᱮᱞ ᱢᱮ᱾',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 ᱯᱮᱵᱨᱩᱣᱟᱨᱤ 2018 ᱞᱟᱦᱟ ᱠᱤᱨᱤᱧ ᱞᱤᱥᱴᱮᱰ ᱥᱮᱭᱟᱨ, ᱥᱮ ᱚᱱᱟ ᱞᱟᱦᱟ ᱦᱟᱹᱴᱤᱧ ᱟᱠᱟᱱ ᱵᱳᱱᱟᱥ ᱥᱮᱭᱟᱨ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱚᱨᱚᱪ ᱦᱟᱛᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ: 31 ᱡᱟᱱᱣᱟᱨᱤ 2018 ᱨᱮᱭᱟᱜ ᱫᱟᱢ (ᱫᱷᱟᱨᱟ 90(7))᱾ ᱥᱮᱭᱟᱨ ᱠᱮᱯᱤᱴᱟᱞ ᱜᱮᱱ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱚᱱᱟ ᱞᱮᱠᱷᱟᱭᱟ᱾',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 ᱮᱯᱨᱤᱞ 2001 ᱞᱟᱦᱟ ᱠᱷᱚᱱ ᱫᱚᱦᱚ ᱟᱠᱟᱱ ᱥᱮᱭᱟᱨ ᱞᱟᱹᱜᱤᱫ ᱠᱷᱚᱨᱚᱪ ᱵᱚᱫᱚᱞ ᱨᱮ 1 ᱮᱯᱨᱤᱞ 2001 ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ ᱦᱟᱛᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱢ (ᱫᱷᱟᱨᱟ 90(9)(a))᱾',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'ᱱᱚᱣᱟ ᱠᱷᱚᱵᱚᱨ ᱠᱟᱱᱟ, ᱥᱟᱞᱦᱟ ᱵᱟᱝ᱾ ᱥᱟᱹᱨᱤ ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱢᱟᱹᱦᱤᱛ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ ᱟᱨ ᱟᱢᱟᱜ ᱠᱚᱱᱴᱨᱮᱠᱴ ᱱᱚᱴ ᱛᱮ ᱴᱷᱤᱠᱚᱜᱼᱟ᱾ ᱥᱮᱭᱟᱨ ᱧᱟᱢ ᱫᱚ ᱟᱠᱷᱨᱤᱧ ᱵᱟᱝ ᱠᱟᱱᱟ: ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱢᱟᱹᱦᱤᱛ ᱟᱠᱷᱨᱤᱧ ᱡᱚᱠᱷᱚᱱ ᱠᱟᱹᱢᱤ ᱨᱮ ᱦᱮᱡᱚᱜᱼᱟ᱾',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 ᱵᱳᱱᱟᱥ ᱥᱮᱭᱟᱨ, $4ᱵᱟᱹᱱᱩᱜ$5 ᱠᱷᱚᱨᱚᱪ ᱨᱮ'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 ᱨᱟᱭᱤᱴᱥ ᱥᱮᱭᱟᱨ, ᱠᱷᱚᱨᱚᱪ $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'ᱟᱠᱷᱨᱤᱧ ᱨᱟᱭᱤᱴᱥ ᱦᱚᱠ: ᱠᱷᱚᱨᱚᱪ $1ᱵᱟᱹᱱᱩᱜ$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'ᱟᱢᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱠᱷᱚᱱ $1$2$3 ᱱᱟᱣᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ ᱛᱮ ᱪᱟᱞᱟᱜᱼᱟ'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'ᱟᱢᱟᱜ ᱵᱳᱱᱟᱥ ᱥᱮᱭᱟᱨ $1 ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱜᱼᱟ, ᱚᱱᱟ ᱫᱚ ᱦᱟᱹᱴᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱠᱟᱱᱟ (ᱫᱷᱟᱨᱟ 2(101))᱾ ᱢᱩᱞ ᱥᱮᱭᱟᱨ ᱫᱚ ᱟᱡᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱢᱟᱹᱦᱤᱛ ᱫᱚᱦᱚᱭᱟ᱾'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'ᱟᱢᱟᱜ ᱨᱟᱭᱤᱴᱥ ᱥᱮᱭᱟᱨ $1 ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱜᱼᱟ, ᱚᱱᱟ ᱫᱚ ᱦᱟᱹᱴᱤᱧ ᱢᱟᱹᱦᱤᱛ ᱠᱟᱱᱟ (ᱫᱷᱟᱨᱟ 2(101))᱾ ᱢᱩᱞ ᱥᱮᱭᱟᱨ ᱫᱚ ᱟᱡᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱢᱟᱹᱦᱤᱛ ᱫᱚᱦᱚᱭᱟ᱾'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'ᱦᱚᱠ ᱞᱟᱹᱜᱤᱫ ᱧᱟᱢ ᱟᱠᱟᱱ ᱡᱚᱛᱚ ᱫᱟᱢ, ᱟᱠᱷᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ ᱠᱟᱴᱟᱣ ᱠᱟᱛᱮ, ᱞᱟᱵᱷ ᱠᱟᱱᱟ᱾ ᱱᱚᱣᱟ $1 ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱜᱼᱟ, ᱚᱱᱟ ᱫᱚ ᱚᱯᱷᱟᱨ ᱢᱟᱹᱦᱤᱛ ᱠᱟᱱᱟ (ᱫᱷᱟᱨᱟ 2(101))᱾'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'ᱵᱟᱨᱭᱟ ᱞᱚᱴ $1 ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱜᱼᱟ, ᱟᱢ ᱢᱩᱞ ᱥᱮᱭᱟᱨ ᱠᱤᱨᱤᱧ ᱫᱤᱱ (ᱫᱷᱟᱨᱟ 2(101))᱾ ᱵᱟᱨᱭᱟ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱥᱮᱞᱮᱫ ᱠᱟᱛᱮ ᱟᱢ ᱮᱢ ᱟᱠᱟᱱ $2᱾'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, ᱯᱩᱨᱟᱹ ᱥᱮᱭᱟᱨ ᱜᱮ'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (ᱫᱷᱟᱨᱟ 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (ᱫᱷᱟᱨᱟ 73, ᱛᱟᱞᱤᱠᱟ: ᱞᱮᱠᱷᱟ 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (ᱫᱷᱟᱨᱟ 73, ᱛᱟᱞᱤᱠᱟ: ᱞᱮᱠᱷᱟ 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (ᱞᱮᱠᱷᱟ 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'ᱠᱚᱢᱯᱟᱱᱤ ᱮᱢ ᱟᱠᱟᱱ ᱯᱨᱚᱛᱤᱥᱚᱛ ᱥᱮᱞᱮᱫ ᱢᱮ, $1 ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱟᱨ $2 ᱦᱟᱹᱵᱤᱡ᱾'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ᱥᱮᱭᱟᱨ, ᱠᱷᱚᱨᱚᱪ $2, $3 ᱠᱷᱚᱱ'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
