"""sat page sat/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ᱟᱯᱤᱞ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱯᱷᱤ',
    title='ᱤᱱᱠᱟᱢ ᱴᱮᱠᱥ ᱟᱯᱤᱞ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱯᱷᱤ: ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ) ᱟᱨ ᱴᱨᱟᱭᱵᱭᱩᱱᱟᱞ' + " | " + C.SITE_NAME,
    desc='ᱤᱱᱠᱟᱢ ᱴᱮᱠᱥ ᱦᱩᱠᱩᱢ ᱵᱤᱨᱩᱫᱷ ᱟᱯᱤᱞ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ, ᱯᱷᱤ, ᱯᱷᱚᱨᱢ (Form 35 / 99 ᱥᱮ Form 36 / 115) ᱟᱨ ᱞᱟᱦᱟ ᱮᱢ ᱞᱟᱹᱠᱛᱤ ᱴᱮᱠᱥ, ᱫᱷᱟᱨᱟ 358 ᱟᱨ 362 ᱞᱮᱠᱟᱛᱮ᱾',
    blurb='ᱤᱱᱠᱟᱢ ᱴᱮᱠᱥ ᱦᱩᱠᱩᱢ ᱵᱤᱨᱩᱫᱷ ᱟᱯᱤᱞ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ, ᱯᱷᱤ, ᱯᱷᱚᱨᱢ, ᱟᱨ ᱟᱯᱤᱞ ᱞᱟᱦᱟ ᱮᱢ ᱞᱟᱹᱠᱛᱤ ᱴᱮᱠᱥ᱾',
    h1='ᱟᱯᱤᱞ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱯᱷᱤ',
    lede='ᱴᱮᱠᱥ ᱴᱷᱤᱠ, ᱡᱚᱨᱤᱢᱟᱱᱟ ᱥᱮ ᱮᱴᱟᱜ ᱦᱩᱠᱩᱢ ᱵᱷᱩᱞ ᱞᱟᱹᱜᱤᱫ ᱢᱮᱱᱮᱢ ᱠᱟᱱᱟ? ᱚᱱᱟ ᱟᱢ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾ ᱟᱯᱤᱞ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ, ᱯᱷᱤ, ᱯᱷᱚᱨᱢ, ᱯᱩᱭᱞᱩ ᱟᱯᱤᱞ ᱞᱟᱦᱟ ᱮᱢ ᱞᱟᱹᱠᱛᱤ ᱴᱮᱠᱥ, ᱟᱨ ᱥᱩᱫᱷᱨᱟᱹᱣ (rectification) ᱟᱞᱜᱟ ᱦᱩᱭᱩᱜᱼᱟ ᱥᱮ ᱵᱟᱝ ᱧᱮᱞᱚᱜᱼᱟ᱾',
    small='ᱯᱮᱵᱮᱥᱤ ᱫᱤᱱ ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱛᱟᱭᱚᱢ ᱫᱤᱱ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ, ᱡᱮᱞᱮᱠᱟ ᱥᱟᱫᱷᱟᱨᱚᱬ ᱦᱩᱭᱩᱜᱼᱟ; ᱪᱷᱩᱴᱤ ᱫᱤᱱ ᱨᱮ ᱯᱟᱲᱟᱣ ᱢᱩᱪᱟᱹᱫ ᱫᱤᱱ ᱵᱟᱝ ᱥᱮᱞᱮᱫᱚᱜᱼᱟ᱾ ᱱᱚᱣᱟ ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱨᱮᱭᱟᱜ ᱦᱚᱨ ᱩᱫᱩᱜ, ᱟᱢᱟᱜ ᱢᱚᱠᱚᱫᱽᱫᱚᱢᱟ ᱨᱮᱭᱟᱜ ᱥᱤᱫᱽᱫᱷᱟᱱᱛ ᱵᱟᱝ᱾ ' + SHORT,
    secs=[
        ('ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ, ᱯᱷᱤ ᱟᱨ ᱯᱷᱚᱨᱢ', [
            'ᱯᱩᱭᱞᱩ ᱟᱯᱤᱞ: ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ) ᱥᱮ ᱡᱚᱭᱮᱱᱴ ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ) ᱴᱷᱮᱱ Form 35 / 99 (ᱱᱤᱭᱚᱢ 167), ᱤ-ᱯᱷᱟᱭᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ ᱨᱮ, ᱫᱟᱵᱤ ᱱᱚᱴᱤᱥ ᱥᱮ ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱠᱷᱚᱱ 30 ᱫᱤᱱ ᱵᱷᱤᱛᱨᱤ (ᱤᱱᱠᱟᱢ-ᱴᱮᱠᱥ ᱮᱠᱴ, 2025 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 358(3); ᱢᱟᱨᱮ 249)᱾ ᱯᱷᱤ (ᱫᱷᱟᱨᱟ 358(2)): ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ₹1,00,000 ᱦᱟᱵᱤᱪ ₹250, ₹2,00,000 ᱦᱟᱵᱤᱪ ₹500, ᱚᱱᱟ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ₹1,000; ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱵᱟᱵᱚᱛ ᱵᱟᱝ ᱠᱷᱟᱱ ₹250᱾',
            'ᱟᱯᱤᱞ ᱴᱨᱟᱭᱵᱭᱩᱱᱟᱞ: Form 36 / 115 (ᱱᱤᱭᱚᱢ 193), ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱪᱟᱸᱫᱚ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱵᱟᱨ ᱪᱟᱸᱫᱚ ᱵᱷᱤᱛᱨᱤ (ᱫᱷᱟᱨᱟ 362(3); ᱢᱟᱨᱮ 253)᱾ ᱯᱷᱤ (ᱫᱷᱟᱨᱟ 362(6)): ₹500, ₹1,500, ᱥᱮ ᱴᱷᱤᱠ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ 1%, ᱡᱟᱹᱥᱛᱤ ᱠᱷᱚᱱ ᱡᱟᱹᱥᱛᱤ ₹10,000; ᱮᱴᱟᱜ ᱨᱮ ₹500᱾ ᱰᱷᱮᱨ ᱟᱯᱤᱞ ᱡᱚᱛᱚ ᱠᱟᱨᱚᱬ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ ᱜᱮ ᱢᱟᱱᱟᱣᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 358(5), 362(5))᱾',
        ]),
        ('ᱯᱩᱭᱞᱩ ᱴᱮᱠᱥ ᱮᱢ ᱢᱮ, ᱟᱨ ᱪᱷᱟᱲ ᱟᱨᱡᱤ', [
            'ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱮᱢ ᱠᱷᱟᱱ ᱜᱮ ᱯᱩᱭᱞᱩ ᱟᱯᱤᱞ ᱢᱟᱱᱟᱣᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 358(6)(a)); ᱨᱤᱴᱟᱨᱱ ᱵᱟᱝ ᱠᱷᱟᱱ ᱵᱟᱠᱤ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱥᱟᱢᱟᱱ ᱴᱟᱠᱟ, ᱚᱱᱟ ᱠᱷᱚᱱ ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ) ᱪᱷᱟᱲ ᱮᱢ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ (ᱫᱷᱟᱨᱟ 358(7))᱾',
            'ᱫᱷᱟᱨᱟ 440 ᱞᱮᱠᱟᱛᱮ ᱟᱯᱤᱞ ᱵᱚᱫᱚᱞ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱪᱷᱟᱲ ᱠᱩᱞᱤ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ (ᱯᱷᱟᱭᱱᱟᱱᱥ ᱮᱠᱴ, 2026 ᱫᱷᱟᱨᱟ 440 ᱵᱚᱫᱚᱞ ᱠᱟᱫᱟ)᱾ ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱠᱷᱟᱱ ᱟᱨᱡᱤ ᱠᱷᱚᱱ ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱦᱟᱵᱤᱪ ᱫᱤᱱ ᱯᱮᱵᱮᱥᱤ ᱫᱤᱱ ᱨᱮ ᱵᱟᱝ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 358(4)); ᱢᱟᱱᱟᱣ ᱠᱷᱟᱱ ᱟᱯᱤᱞ ᱵᱟᱝ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾ ᱱᱚᱣᱟ ᱥᱤᱫᱽᱫᱷᱟᱱᱛ ᱪᱟᱨᱴᱟᱨᱰ ᱮᱠᱟᱣᱩᱱᱴᱮᱱᱴ ᱥᱟᱶ ᱦᱟᱛᱟᱣ ᱢᱮ᱾',
        ]),
        ('ᱥᱩᱫᱷᱨᱟᱹᱣ ᱥᱮ ᱟᱯᱤᱞ?', [
            'ᱥᱩᱫᱷᱨᱟᱹᱣ (rectification) (ᱫᱷᱟᱨᱟ 287, ᱢᱟᱨᱮ 154) ᱨᱮᱠᱚᱨᱰ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱪᱟᱭ ᱵᱷᱩᱞ ᱴᱷᱤᱠ ᱮᱫᱟ, ᱡᱮᱢᱚᱱ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ TDS ᱠᱨᱮᱰᱤᱴ᱾ ᱯᱷᱤ ᱵᱟᱹᱱᱩᱜᱼᱟ; ᱦᱩᱠᱩᱢ ᱨᱮᱭᱟᱜ ᱯᱚᱭᱥᱟ ᱥᱮᱨᱢᱟ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱯᱩᱱ ᱥᱮᱨᱢᱟ ᱦᱟᱵᱤᱪ ᱠᱩᱞᱤ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 287(8))᱾',
            'ᱟᱯᱤᱞ ᱫᱚ ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱞᱟᱹᱜᱤᱫ᱾ ᱟᱵᱚᱣᱟᱜ ᱵᱩᱡᱷᱟᱹᱣ ᱨᱮ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱠᱩᱞᱤ ᱛᱮ ᱟᱯᱤᱞ ᱚᱠᱛᱚ ᱵᱟᱝ ᱛᱷᱤᱨᱚᱜᱼᱟ, ᱚᱱᱟᱛᱮ ᱡᱚᱨᱩᱨ ᱠᱷᱟᱱ ᱚᱠᱛᱚ ᱨᱮ ᱟᱯᱤᱞ ᱦᱚᱸ ᱢᱮ᱾',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ᱦᱩᱠᱩᱢ',
    'Where does the appeal go?':
        'ᱟᱯᱤᱞ ᱚᱠᱟᱨᱮ ᱪᱟᱞᱟᱜᱼᱟ?',
    'Commissioner (Appeals)':
        'ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ)',
    'Appellate Tribunal':
        'ᱟᱯᱤᱞ ᱴᱨᱟᱭᱵᱭᱩᱱᱟᱞ',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱟᱨ ᱨᱮᱭᱟᱜ ᱦᱩᱠᱩᱢ ᱵᱤᱨᱩᱫᱷ ᱯᱩᱭᱞᱩ ᱟᱯᱤᱞ ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ) ᱥᱮ ᱡᱚᱭᱮᱱᱴ ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ) ᱴᱷᱮᱱ ᱪᱟᱞᱟᱜᱼᱟ᱾ ᱩᱱᱠᱩ ᱨᱮᱭᱟᱜ ᱦᱩᱠᱩᱢ ᱵᱤᱨᱩᱫᱷ ᱟᱯᱤᱞ ᱟᱯᱤᱞ ᱴᱨᱟᱭᱵᱭᱩᱱᱟᱞ ᱴᱷᱮᱱ ᱪᱟᱞᱟᱜᱼᱟ᱾',
    'What is the order?':
        'ᱦᱩᱠᱩᱢ ᱫᱚ ᱪᱮᱫ ᱞᱮᱠᱟᱱ?',
    'Assessment or reassessment':
        'ᱴᱮᱠᱥ ᱴᱷᱤᱠ ᱥᱮ ᱫᱩᱦᱲᱟᱹ ᱴᱷᱤᱠ',
    'Penalty order':
        'ᱡᱚᱨᱤᱢᱟᱱᱟ ᱨᱮᱭᱟᱜ ᱦᱩᱠᱩᱢ',
    'Intimation that changed your return':
        'ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱵᱚᱫᱚᱞ ᱠᱟᱫ ᱠᱷᱚᱵᱚᱨ',
    'Rectification order':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ (rectification) ᱨᱮᱭᱟᱜ ᱦᱩᱠᱩᱢ',
    'TDS or TCS order':
        'TDS ᱥᱮ TCS ᱨᱮᱭᱟᱜ ᱦᱩᱠᱩᱢ',
    'Other order':
        'ᱮᱴᱟᱜ ᱦᱩᱠᱩᱢ',
    'Used for an appeal to the Commissioner (Appeals)':
        'ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ) ᱴᱷᱮᱱ ᱟᱯᱤᱞ ᱞᱟᱹᱜᱤᱫ ᱵᱮᱵᱷᱟᱨᱚᱜᱼᱟ',
    'Date you received it':
        'ᱟᱢ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'ᱴᱮᱠᱥ ᱴᱷᱤᱠ ᱥᱮ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱞᱟᱹᱜᱤᱫ, ᱫᱟᱵᱤ ᱱᱚᱴᱤᱥ (notice of demand) ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ; ᱮᱴᱟᱜ ᱦᱩᱠᱩᱢ ᱞᱟᱹᱜᱤᱫ, ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ',
    'Check as on':
        'ᱱᱚᱣᱟ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱧᱮᱞ ᱢᱮ',
    'Blank is today':
        'ᱯᱷᱟᱸᱠᱟ ᱠᱷᱟᱱ ᱛᱮᱦᱮᱧ',
    'Fee':
        'ᱯᱷᱤ',
    'Total income in the order':
        'ᱦᱩᱠᱩᱢ ᱨᱮ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱟᱨ ᱞᱮᱠᱷᱟ ᱠᱟᱫᱮ ᱞᱮᱠᱟ᱾ ᱟᱯᱤᱞ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱵᱟᱵᱚᱛ ᱵᱟᱝ ᱠᱷᱟᱱ ᱯᱷᱟᱸᱠᱟ ᱵᱟᱹᱜᱤ ᱢᱮ',
    'Tax to pay before a first appeal':
        'ᱯᱩᱭᱞᱩ ᱟᱯᱤᱞ ᱞᱟᱦᱟ ᱮᱢ ᱞᱟᱹᱠᱛᱤ ᱴᱮᱠᱥ',
    'Did you file a return for that year?':
        'ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱟᱢ ᱚᱞᱟᱠᱟᱫᱟ?',
    'Tax due on the income in your return':
        'ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮ ᱮᱢ ᱞᱟᱹᱠᱛᱤ ᱴᱮᱠᱥ',
    'Tax on the income you returned, before TDS and other payments':
        'ᱟᱢ ᱩᱫᱩᱜ ᱟᱨᱡᱟᱣ ᱨᱮ ᱴᱮᱠᱥ, TDS ᱟᱨ ᱮᱴᱟᱜ ᱮᱢ ᱞᱟᱦᱟ',
    'Tax already paid for that year':
        'ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱞᱟᱹᱜᱤᱫ ᱞᱟᱦᱟ ᱜᱮ ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱟᱨ ᱟᱡᱮ ᱴᱷᱤᱠ ᱴᱮᱠᱥ',
    'Waiver application (section 440)':
        'ᱪᱷᱟᱲ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱤ (ᱫᱷᱟᱨᱟ 440)',
    'Date you applied for the waiver':
        'ᱪᱷᱟᱲ ᱞᱟᱹᱜᱤᱫ ᱟᱨᱡᱤ ᱮᱢ ᱢᱟᱹᱦᱤᱛ',
    'Date the rejection reached you':
        'ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ',
    'Blank if there is no decision yet':
        'ᱱᱤᱛ ᱦᱟᱵᱤᱪ ᱥᱤᱫᱽᱫᱷᱟᱱᱛ ᱵᱟᱝ ᱠᱷᱟᱱ ᱯᱷᱟᱸᱠᱟ ᱵᱟᱹᱜᱤ ᱢᱮ',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱟᱨ ᱴᱷᱮᱱ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱪᱷᱟᱲ ᱟᱨᱡᱤ ᱮᱢᱟᱠᱟᱫ ᱠᱷᱟᱱ ᱜᱮᱭᱮ',
    'Your appeal':
        'ᱟᱢᱟᱜ ᱟᱯᱤᱞ',
    'Enter the date you received the order.':
        'ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾',
    'Check the dates.':
        'ᱢᱟᱹᱦᱤᱛ ᱠᱚ ᱧᱮᱞ ᱢᱮ᱾',
    'Enter the date you applied for the waiver as well.':
        'ᱪᱷᱟᱲ ᱟᱨᱡᱤ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱦᱚᱸ ᱚᱞ ᱢᱮ᱾',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'ᱢᱟᱹᱦᱤᱛ ᱠᱚ ᱧᱮᱞ ᱢᱮ: ᱪᱷᱟᱲ ᱟᱨᱡᱤ ᱦᱩᱠᱩᱢ ᱛᱟᱭᱚᱢ ᱦᱮᱡᱚᱜᱼᱟ, ᱟᱨ ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱟᱨᱡᱤ ᱛᱟᱭᱚᱢ᱾',
    'Amounts can’t be below zero.':
        'ᱴᱟᱠᱟ ᱥᱩᱱ ᱠᱷᱚᱱ ᱠᱚᱢ ᱵᱟᱝ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
    'Appeal not about total income':
        'ᱟᱯᱤᱞ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱵᱟᱵᱚᱛ ᱵᱟᱝ',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'ᱟᱢᱟᱜ ᱪᱷᱟᱲ ᱟᱨᱡᱤ ᱯᱮᱵᱮᱥᱤ ᱫᱤᱱ ᱪᱟᱵᱟ ᱛᱟᱭᱚᱢ ᱮᱢᱟᱠᱟᱱᱟ, ᱚᱱᱟᱛᱮ ᱡᱟᱦᱟᱱ ᱚᱠᱛᱚ ᱵᱟᱝ ᱵᱟᱹᱜᱤᱜᱼᱟ᱾',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'ᱫᱷᱟᱨᱟ 440 ᱨᱮᱭᱟᱜ ᱪᱷᱟᱲ ᱟᱨᱡᱤ ᱴᱮᱠᱥ ᱴᱷᱤᱠ ᱥᱮ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱦᱩᱠᱩᱢ ᱨᱮ ᱜᱮ ᱚᱠᱛᱚ ᱛᱷᱤᱨ ᱮᱫᱟ, ᱚᱱᱟᱛᱮ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱱᱚᱸᱰᱮ ᱵᱟᱝ ᱦᱟᱛᱟᱣ ᱮᱱᱟ᱾',
    'Time paused while your waiver application is pending':
        'ᱪᱷᱟᱲ ᱟᱨᱡᱤ ᱵᱟᱠᱤ ᱛᱟᱦᱮᱸ ᱦᱟᱵᱤᱪ ᱚᱠᱛᱚ ᱛᱷᱤᱨ ᱢᱮᱱᱟᱜᱼᱟ',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'ᱟᱨᱡᱤ ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱠᱷᱟᱱ, ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱧᱟᱢ ᱛᱟᱭᱚᱢ ᱫᱤᱱ ᱠᱷᱚᱱ ᱵᱟᱠᱤ ᱫᱤᱱ ᱫᱩᱦᱲᱟᱹ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 358(4))᱾',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ᱤ-ᱯᱷᱟᱭᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ ᱨᱮ ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ) ᱴᱷᱮᱱ Form 35 / 99 ᱚᱞ ᱢᱮ᱾',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'ᱟᱯᱤᱞ ᱴᱨᱟᱭᱵᱭᱩᱱᱟᱞ ᱴᱷᱮᱱ Form 36 / 115 ᱚᱞ ᱢᱮ᱾',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'ᱰᱷᱮᱨ ᱨᱮᱭᱟᱜ ᱢᱟᱯᱷ ᱟᱨᱡᱤ ᱥᱟᱶ ᱟᱢ ᱱᱤᱛᱦᱚᱸ ᱟᱯᱤᱞ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱢ᱾ ᱡᱚᱛᱚ ᱠᱟᱨᱚᱬ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ ᱜᱮ ᱢᱟᱱᱟᱣᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 358(5))᱾',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'ᱰᱷᱮᱨ ᱨᱮᱭᱟᱜ ᱢᱟᱯᱷ ᱟᱨᱡᱤ ᱥᱟᱶ ᱟᱢ ᱱᱤᱛᱦᱚᱸ ᱟᱯᱤᱞ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱢ᱾ ᱡᱚᱛᱚ ᱠᱟᱨᱚᱬ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ ᱜᱮ ᱢᱟᱱᱟᱣᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 362(5))᱾',
    'Appeal to':
        'ᱟᱯᱤᱞ ᱚᱠᱟᱭ ᱴᱷᱮᱱ',
    'Form':
        'ᱯᱷᱚᱨᱢ',
    'Time limit':
        'ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ',
    '30 days, section 358(3)':
        '30 ᱫᱤᱱ, ᱫᱷᱟᱨᱟ 358(3)',
    'Two months, section 362(3)':
        'ᱵᱟᱨ ᱪᱟᱸᱫᱚ, ᱫᱷᱟᱨᱟ 362(3)',
    'Days left once the rejection reaches you':
        'ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱧᱟᱢ ᱛᱟᱭᱚᱢ ᱵᱟᱠᱤ ᱫᱤᱱ',
    'Last date':
        'ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ',
    'Days left':
        'ᱵᱟᱠᱤ ᱫᱤᱱ',
    'Days late':
        'ᱰᱷᱮᱨ ᱫᱤᱱ',
    'Waiver application days left out (section 358(4))':
        'ᱪᱷᱟᱲ ᱟᱨᱡᱤ ᱞᱟᱹᱜᱤᱫ ᱵᱟᱹᱜᱤ ᱫᱤᱱ (ᱫᱷᱟᱨᱟ 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'ᱪᱷᱟᱲ ᱟᱨᱡᱤ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ (ᱫᱷᱟᱨᱟ 440(2))',
    'Appeal fee':
        'ᱟᱯᱤᱞ ᱯᱷᱤ',
    'Pay before filing (section 358(6))':
        'ᱟᱯᱤᱞ ᱞᱟᱦᱟ ᱮᱢ ᱢᱮ (ᱫᱷᱟᱨᱟ 358(6))',
    'Advance tax due':
        'ᱵᱟᱠᱤ ᱞᱟᱦᱟ ᱴᱮᱠᱥ',
    'Rectification open until (section 287(8))':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ ᱱᱚᱣᱟ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱵᱤᱪ (ᱫᱷᱟᱨᱟ 287(8))',
    'Form 35 / 99':
        'ᱯᱷᱚᱨᱢ 35 / 99',
    'Form 36 / 115':
        'ᱯᱷᱚᱨᱢ 36 / 115',
    'As you entered':
        'ᱟᱢ ᱚᱞ ᱞᱮᱠᱟ',
    'Less tax already paid':
        'ᱠᱟᱴᱟᱣ: ᱞᱟᱦᱟ ᱜᱮ ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, ᱞᱟᱦᱟ ᱟᱨ ᱟᱡᱮ ᱴᱷᱤᱠ ᱴᱮᱠᱥ',
    'Pay before filing':
        'ᱟᱯᱤᱞ ᱞᱟᱦᱟ ᱮᱢ ᱢᱮ',
    'Not less than zero':
        'ᱥᱩᱱ ᱠᱷᱚᱱ ᱠᱚᱢ ᱵᱟᱝ',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'ᱟᱢ ᱨᱤᱴᱟᱨᱱ ᱵᱟᱝ ᱚᱞᱟᱠᱟᱫᱟ, ᱚᱱᱟᱛᱮ ᱟᱯᱤᱞ ᱞᱟᱦᱟ ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱵᱟᱠᱤ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱥᱟᱢᱟᱱ ᱴᱟᱠᱟ ᱮᱢ ᱢᱮ, ᱥᱮ ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ) ᱴᱷᱮᱱ ᱪᱷᱟᱲ ᱠᱩᱞᱤ ᱢᱮ (ᱫᱷᱟᱨᱟ 358(7))᱾',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ ᱫᱚ ᱨᱮᱠᱚᱨᱰ ᱨᱮ ᱯᱷᱟᱨᱪᱟᱭ ᱧᱮᱞᱚᱜ ᱵᱷᱩᱞ ᱞᱟᱹᱜᱤᱫ, ᱟᱨ ᱯᱩᱱ ᱥᱮᱨᱢᱟ ᱦᱩᱠᱩᱢ ᱦᱩᱭ ᱠᱟᱱ ᱯᱚᱭᱥᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ: ᱪᱮᱛᱟᱱ ᱢᱟᱹᱦᱤᱛ ᱚᱱᱟ ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱥᱮᱨᱢᱟ ᱞᱮᱠᱟ ᱦᱟᱛᱟᱣ ᱮᱫᱟ᱾',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'ᱯᱮᱵᱮᱥᱤ ᱫᱤᱱ ᱥᱮ ᱵᱟᱨ ᱪᱟᱸᱫᱚ ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱛᱟᱭᱚᱢ ᱫᱤᱱ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟ ᱮᱱᱟ᱾ ᱢᱩᱪᱟᱹᱫ ᱫᱤᱱ ᱥᱤᱝᱜᱮ ᱥᱮ ᱪᱷᱩᱴᱤ ᱠᱷᱟᱱ, ᱚᱱᱟ ᱞᱟᱦᱟ ᱜᱮ ᱚᱞ ᱢᱮ᱾',
    'Before you file':
        'ᱚᱞ ᱞᱟᱦᱟ',
    'Keep the order, the notice of demand and the date each reached you.':
        'ᱦᱩᱠᱩᱢ, ᱫᱟᱵᱤ ᱱᱚᱴᱤᱥ ᱟᱨ ᱡᱚᱛᱚ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ ᱫᱚᱦᱚ ᱢᱮ᱾',
    'Pay the tax on your own return first, and keep the challan.':
        'ᱯᱩᱭᱞᱩ ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱮᱢ ᱢᱮ, ᱟᱨ ᱪᱟᱞᱟᱱ ᱫᱚᱦᱚ ᱢᱮ᱾',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'ᱠᱚᱢᱤᱥᱱᱟᱨ (ᱟᱯᱤᱞ) ᱨᱮᱭᱟᱜ ᱦᱩᱠᱩᱢ ᱟᱨ ᱟᱢᱟᱜ Form 35 / 99 ᱟᱯᱤᱞ ᱫᱚᱦᱚ ᱢᱮ᱾',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'ᱟᱯᱤᱞ ᱨᱮᱭᱟᱜ ᱠᱟᱨᱚᱬ (grounds of appeal) ᱚᱞ ᱢᱮ: ᱡᱟᱦᱟᱸ ᱠᱟᱛᱷᱟ ᱨᱮ ᱵᱟᱝ ᱢᱟᱱᱟᱣ, ᱥᱟᱱᱟᱢ ᱮᱴᱟᱜ ᱮᱴᱟᱜ ᱜᱟᱫᱮᱞ ᱨᱮ᱾',
    'Value':
        'ᱜᱚᱱᱚᱝ',
    'Notice explainer':
        'ᱱᱚᱴᱤᱥ ᱵᱩᱡᱷᱟᱹᱣ',
    'Revised return checker':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱧᱮᱞ',
    'Intimation checker':
        'ᱠᱷᱚᱵᱚᱨ (intimation) ᱧᱮᱞ',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ᱟᱯᱤᱞ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ᱟᱯᱤᱞ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ $1$2$3 ᱨᱮ ᱪᱟᱵᱟ ᱮᱱᱟ'),
    ('^(\\d+) days?$',
     '$1 ᱫᱤᱱ'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ $1 ᱦᱟᱵᱤᱪ'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ $1 ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ $1, ᱡᱟᱹᱥᱛᱤ ᱠᱷᱚᱱ ᱡᱟᱹᱥᱛᱤ $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ $1, ᱛᱟᱭᱚᱢ ᱯᱩᱨᱟᱹ ᱴᱟᱠᱟ ᱦᱟᱵᱤᱪ'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ᱴᱨᱟᱭᱵᱭᱩᱱᱟᱞ ᱴᱷᱮᱱ ᱫᱟᱵᱤ ᱛᱷᱤᱨ (stay of demand) ᱠᱩᱞᱤ ᱞᱟᱹᱜᱤᱫ ᱟᱨᱦᱚᱸ $1 (ᱫᱷᱟᱨᱟ 362(8))᱾ ᱫᱷᱟᱨᱟ 358(6) ᱞᱮᱠᱟᱛᱮ ᱟᱯᱤᱞ ᱞᱟᱦᱟ ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱮᱢ ᱞᱟᱹᱠᱛᱤᱭᱟ: ᱚᱱᱟ ᱯᱩᱭᱞᱩ ᱟᱯᱤᱞ ᱨᱮ ᱜᱮ ᱦᱩᱭ ᱮᱱᱟ᱾'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 ᱯᱷᱤ ᱮᱢ ᱢᱮ ᱟᱨ ᱤ-ᱯᱷᱟᱭᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ ᱨᱮ Form 35 / 99 ᱚᱞ ᱢᱮ᱾'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 ᱯᱷᱤ ᱮᱢ ᱢᱮ ᱟᱨ ᱴᱨᱟᱭᱵᱭᱩᱱᱟᱞ ᱴᱷᱮᱱ Form 36 / 115 ᱚᱞ ᱢᱮ᱾'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'ᱱᱚᱴᱤᱥ ᱚᱠᱛᱚ ᱨᱮ ᱦᱮᱡ ᱠᱟᱱᱟ ᱥᱮ?'})
# ---- END round-64 tax-time-limits-checker
