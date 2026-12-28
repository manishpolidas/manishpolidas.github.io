"""Santali page sat/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
English keys and regexes as in tools/i18n/hi/calc/senior_citizen_tax_calculator.py."""
import config as C

from tools.i18n.sat.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name='ᱦᱟᱲᱟᱢ ᱦᱚᱲ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    title=f'ᱦᱟᱲᱟᱢ ᱦᱚᱲ (senior citizen) ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ, {Y} | {C.SITE_NAME}',
    desc='60 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱩᱢᱮᱨ ᱦᱚᱲ ᱞᱟᱹᱜᱤᱫ: ᱯᱮᱱᱥᱚᱱ, ᱥᱩᱫ, SCSS ᱟᱨ ᱵᱷᱟᱲᱟ ᱨᱮ ᱵᱟᱨᱮᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱴᱮᱠᱥ, 80TTB, TDS, ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱟᱨ 75 ᱥᱮᱨᱢᱟ ᱨᱮ ᱨᱤᱴᱟᱨᱱ ᱵᱟᱝ ᱚᱞ ᱨᱮᱭᱟᱜ ᱱᱤᱭᱚᱢ᱾',
    blurb='60 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱩᱢᱮᱨ: ᱯᱮᱱᱥᱚᱱ, ᱥᱩᱫ ᱟᱨ ᱵᱷᱟᱲᱟ ᱨᱮ ᱵᱟᱨᱮᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱴᱮᱠᱥ, 80TTB ᱥᱟᱶ᱾',
    h1='ᱦᱟᱲᱟᱢ ᱦᱚᱲ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    lede='ᱟᱢᱟᱜ ᱯᱮᱱᱥᱚᱱ, ᱥᱩᱫ, SCSS ᱟᱨ ᱵᱷᱟᱲᱟ ᱚᱞ ᱢᱮ᱾ ᱵᱟᱨᱮᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱧᱮᱞ ᱢᱮ, ᱢᱟᱨᱮ ᱨᱮ 80TTB ᱠᱷᱚᱱ ᱪᱮᱛ ᱵᱟᱧᱪᱟᱣ ᱚᱜᱼᱟ, TDS ᱛᱤᱥ ᱠᱟᱴᱟᱣ ᱚᱜᱼᱟ, ᱟᱨ 75 ᱥᱮᱨᱢᱟ ᱨᱮ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱡᱚᱨᱩᱨᱤ ᱥᱮ ᱵᱟᱝ᱾',
    small=f'{Y} ᱨᱮ ᱡᱟᱦᱟᱱ ᱚᱠᱛᱮ ᱦᱚ ᱟᱢᱟᱜ ᱩᱢᱮᱨ 60 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱢᱮᱱᱛᱮᱟᱧ ᱞᱮᱠᱷᱟᱠᱮᱫᱟ᱾ ᱵᱷᱟᱲᱟ 30% ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ ᱩᱫᱩᱟᱠᱟᱱᱟ, ᱢᱚᱱᱤᱥᱤᱯᱟᱞ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ᱾ SCSS ᱥᱩᱫ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱚᱜᱼᱟ ᱟᱨ 80TTB ᱨᱮ ᱟᱢᱟᱜ ᱮᱴᱟᱜ ᱡᱚᱢᱟ ᱥᱩᱫ ᱥᱟᱶ ᱢᱤᱛ ₹50,000 ᱥᱤᱢᱟ ᱨᱮ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ᱾ ' + SHORT,
    secs=[
        ('ᱱᱚᱣᱟ ᱪᱮᱛ ᱞᱮᱠᱟ ᱠᱟᱢᱤ ᱮᱟ', [
            'ᱢᱟᱨᱮ ᱢᱟᱞᱤᱠ ᱠᱷᱚᱱ ᱧᱟᱢᱟᱠᱟᱱ ᱯᱮᱱᱥᱚᱱ ᱫᱚᱨᱢᱟᱦᱟ ᱞᱮᱠᱟ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱚᱜᱼᱟ, ᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ ᱚᱱᱟ ᱨᱮ ᱤᱥᱴᱮᱱᱰᱟᱨᱰ ᱠᱟᱴᱟᱣ ᱧᱟᱢᱚᱜᱼᱟ: ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ₹75,000, ᱢᱟᱨᱮ ᱨᱮ ₹50,000, ᱯᱮᱱᱥᱚᱱ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱵᱟᱝ᱾ ᱮᱱᱩᱤᱴᱤ (annuity) ᱟᱨ ᱜᱩᱥᱴᱤ ᱯᱮᱱᱥᱚᱱ ᱫᱚᱨᱢᱟᱦᱟ ᱵᱟᱝ ᱠᱟᱱᱟ᱾',
            'ᱡᱚᱢᱟ ᱥᱩᱫ, SCSS ᱥᱩᱫ ᱟᱨ ᱵᱷᱟᱲᱟ (30% ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ) ᱥᱞᱟᱵ ᱨᱮᱴ ᱨᱮ ᱥᱮᱞᱮᱫᱚᱜᱼᱟ᱾',
            'ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ: ᱡᱟᱦᱟᱱ ᱩᱢᱮᱨ ᱨᱮ ᱦᱚ ₹4 ᱞᱟᱠᱷ ᱦᱟᱵᱤᱪ ᱵᱟᱹᱱᱩᱜ, ᱟᱨ ᱨᱤᱵᱮᱴ ₹12 ᱞᱟᱠᱷ ᱦᱟᱵᱤᱪ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ ᱵᱮᱱᱟᱣ ᱮᱟ᱾ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ: ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱟᱹᱜᱤᱫ 60 ᱠᱷᱚᱱ ₹3 ᱞᱟᱠᱷ ᱟᱨ 80 ᱠᱷᱚᱱ ₹5 ᱞᱟᱠᱷ ᱦᱟᱵᱤᱪ ᱵᱟᱹᱱᱩᱜ, ᱡᱚᱢᱟ ᱥᱩᱫ ᱨᱮᱭᱟᱜ ₹50,000 ᱦᱟᱵᱤᱪ 80TTB, ᱟᱨ ᱟᱢᱟᱜ ᱮᱴᱟᱜ ᱠᱟᱴᱟᱣ᱾',
            'ᱵᱮᱯᱟᱨ ᱟᱨᱡᱟᱣ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ ᱟᱢ ᱯᱚᱨᱛᱤ ᱥᱮᱨᱢᱟ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱡᱚᱠᱷᱚᱱ ᱨᱤᱡᱤᱢ ᱵᱟᱪᱷᱟᱣ ᱮᱟ᱾',
        ]),
        ('TDS, ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱟᱨ ᱨᱤᱴᱟᱨᱱ', [
            'ᱵᱮᱝᱠ, ᱥᱚᱢᱵᱟᱭ ᱵᱮᱝᱠ ᱥᱮ ᱯᱳᱥᱴ ᱳᱯᱷᱤᱥ ᱦᱟᱲᱟᱢ ᱦᱚᱲ ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱨᱮ TDS ᱚᱱᱛᱮ ᱜᱮᱭᱮ ᱠᱟᱴᱟᱣ ᱮᱟ ᱡᱚᱠᱷᱚᱱ ᱚᱱᱟ ᱵᱮᱝᱠ ᱨᱮ ᱥᱩᱫ ᱥᱮᱨᱢᱟ ᱨᱮ ₹1 ᱞᱟᱠᱷ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱦᱩᱭᱩᱜ᱾ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ ᱯᱚᱨᱛᱤ ᱵᱮᱝᱠ Form 121 ᱮᱢ ᱢᱮ (ᱱᱚᱣᱟ Form 15G ᱟᱨ 15H ᱨᱮᱭᱟᱜ ᱡᱟᱭᱜᱟ ᱨᱮ)᱾',
            'ᱵᱮᱯᱟᱨ ᱥᱮ ᱯᱮᱥᱟ ᱟᱨᱡᱟᱣ ᱵᱟᱹᱱᱩᱜ 60 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱩᱢᱮᱨ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱵᱟᱝ ᱮᱢᱟ᱾ ᱵᱟᱠᱤ ᱴᱮᱠᱥ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱞᱟᱦᱟ ᱟᱪᱛᱮ ᱞᱮᱠᱷᱟ ᱴᱮᱠᱥ (self-assessment tax) ᱞᱮᱠᱟ ᱮᱢᱟ ᱢᱮ᱾',
            'ᱯᱮᱱᱥᱚᱱ ᱟᱨ ᱯᱮᱱᱥᱚᱱ ᱮᱢᱟᱜ ᱵᱮᱝᱠ ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱜᱮᱭᱮ ᱢᱮᱱᱟᱜ 75 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱩᱢᱮᱨ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱚᱱᱟ ᱵᱮᱝᱠ Form 125 (ᱢᱟᱨᱮ Form 12BBA) ᱮᱢᱟ ᱟᱨ ᱵᱮᱝᱠ ᱴᱮᱠᱥ ᱠᱟᱴᱟᱣ ᱮᱟ᱾ ᱚᱱᱟ ᱠᱷᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱡᱚᱨᱩᱨᱤ ᱵᱟᱝ; ᱨᱤᱯᱷᱟᱱᱰ ᱞᱟᱹᱜᱤᱫ ᱥᱮ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ ᱢᱮᱱᱟᱜ ᱠᱷᱟᱱ ᱚᱞ ᱢᱮ᱾',
        ]),
    ],
)

E = {
    'About you': 'ᱟᱢ ᱵᱟᱵᱳᱛ',
    '60 to 79, or 80 and over': '60 ᱠᱷᱚᱱ 79, ᱥᱮ 80 ᱟᱨ ᱵᱟᱹᱲᱛᱤ',
    'Only residents get the higher old-regime limit and 80TTB': 'ᱨᱮᱡᱤᱰᱮᱱᱴ ᱜᱮᱭᱮ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮᱭᱟᱜ ᱵᱟᱹᱲᱛᱤ ᱥᱤᱢᱟ ᱟᱨ 80TTB ᱧᱟᱢᱟ',
    'Your income for the year': 'ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ',
    'Pension from a former employer': 'ᱢᱟᱨᱮ ᱢᱟᱞᱤᱠ ᱠᱷᱚᱱ ᱯᱮᱱᱥᱚᱱ',
    'Taxed as salary; the standard deduction comes off': 'ᱫᱚᱨᱢᱟᱦᱟ ᱞᱮᱠᱟ ᱴᱮᱠᱥ; ᱤᱥᱴᱮᱱᱰᱟᱨᱰ ᱠᱟᱴᱟᱣ ᱚᱜᱼᱟ',
    'Interest on bank, co-operative bank and post office deposits': 'ᱵᱮᱝᱠ, ᱥᱚᱢᱵᱟᱭ ᱵᱮᱝᱠ ᱟᱨ ᱯᱳᱥᱴ ᱳᱯᱷᱤᱥ ᱡᱚᱢᱟ ᱨᱮᱭᱟᱜ ᱥᱩᱫ',
    'Savings, fixed and recurring deposits': 'ᱥᱮᱶᱤᱱᱜ, ᱯᱷᱤᱠᱥᱰ ᱟᱨ ᱨᱤᱠᱟᱨᱤᱝ ᱡᱚᱢᱟ',
    'Senior Citizens Savings Scheme interest': 'ᱦᱟᱲᱟᱢ ᱦᱚᱲ ᱵᱟᱧᱪᱟᱣ ᱭᱳᱡᱚᱱᱟ (SCSS) ᱨᱮᱭᱟᱜ ᱥᱩᱫ',
    'Taxable; counts for 80TTB with your deposit interest': 'ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ; ᱟᱢᱟᱜ ᱡᱚᱢᱟ ᱥᱩᱫ ᱥᱟᱶ 80TTB ᱨᱮ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ',
    'Annuity and other income': 'ᱮᱱᱩᱤᱴᱤ ᱟᱨ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ',
    'Annuity from an insurer, dividends and the like': 'ᱵᱤᱢᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱠᱷᱚᱱ ᱮᱱᱩᱤᱴᱤ, ᱰᱤᱵᱷᱤᱰᱮᱱᱰ ᱟᱨ ᱚᱱᱠᱟ',
    'Rent received a year': 'ᱥᱮᱨᱢᱟ ᱨᱮ ᱧᱟᱢᱟᱠᱟᱱ ᱵᱷᱟᱲᱟ',
    '30% comes off automatically': '30% ᱟᱪᱛᱮ ᱠᱟᱴᱟᱣ ᱚᱜᱼᱟ',
    'Deductions and other facts': 'ᱠᱟᱴᱟᱣ ᱟᱨ ᱮᱴᱟᱜ ᱠᱟᱛᱷᱟ',
    '80C, 80D, 80DDB and the like': '80C, 80D, 80DDB ᱟᱨ ᱚᱱᱠᱟ',
    'I have business or professional income': 'ᱤᱧᱟᱜ ᱵᱮᱯᱟᱨ ᱥᱮ ᱯᱮᱥᱟ ᱟᱨᱡᱟᱣ ᱢᱮᱱᱟᱜᱼᱟ',
    'No advance tax exemption then': 'ᱚᱱᱟ ᱠᱷᱟᱱ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱪᱷᱩᱴ ᱵᱟᱹᱱᱩᱜ',
    'My pension and interest are all with the one bank that pays my pension': 'ᱤᱧᱟᱜ ᱯᱮᱱᱥᱚᱱ ᱟᱨ ᱥᱩᱫ ᱡᱚᱛᱚ ᱤᱧᱟᱜ ᱯᱮᱱᱥᱚᱱ ᱮᱢᱟᱜ ᱢᱤᱛ ᱵᱮᱝᱠ ᱨᱮ ᱢᱮᱱᱟᱜᱼᱟ',
    'For the 75-and-over no-return rule': '75 ᱟᱨ ᱵᱟᱹᱲᱛᱤ ᱩᱢᱮᱨ ᱨᱮᱭᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱵᱟᱝ ᱚᱞ ᱱᱤᱭᱚᱢ ᱞᱟᱹᱜᱤᱫ',
    'Can you file Form 15H?': 'ᱟᱢ Form 15H ᱚᱞ ᱫᱟᱨᱮᱟᱜᱼᱟ?',
    'Senior Citizens Savings Scheme': 'ᱦᱟᱲᱟᱢ ᱦᱚᱲ ᱵᱟᱧᱪᱟᱣ ᱭᱳᱡᱚᱱᱟ',
    'Health insurance deduction (80D)': 'ᱦᱚᱨᱢᱚ ᱵᱤᱢᱟ ᱠᱟᱴᱟᱣ (80D)',
    'Enter your pension, interest or rent for the year.': 'ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱯᱮᱱᱥᱚᱱ, ᱥᱩᱫ ᱥᱮ ᱵᱷᱟᱲᱟ ᱚᱞ ᱢᱮ᱾',
    'Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.': '31 ᱢᱟᱨᱪ 2027 ᱨᱮ ᱟᱢᱟᱜ ᱩᱢᱮᱨ ᱚᱞ ᱢᱮ᱾ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮᱭᱟᱜ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ ᱥᱤᱢᱟ 60 ᱨᱮ ᱟᱨ ᱟᱨᱦᱚᱸ 80 ᱨᱮ ᱮᱛᱚᱦᱚᱵᱚᱜᱼᱟ᱾',
    'This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.': 'ᱱᱚᱣᱟ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱥᱮᱨᱢᱟ ᱨᱮ ᱡᱟᱦᱟᱱ ᱚᱠᱛᱮ ᱦᱚ 60 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱩᱢᱮᱨ ᱦᱚᱲ ᱞᱟᱹᱜᱤᱫ ᱠᱟᱱᱟ᱾ ᱦᱩᱰᱤᱧ ᱩᱢᱮᱨ ᱦᱚᱲ ᱞᱟᱹᱜᱤᱫ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱵᱮᱵᱷᱟᱨ ᱢᱮ᱾',
    'Check the age: it should be your age in years.': 'ᱩᱢᱮᱨ ᱧᱮᱞ ᱢᱮ: ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱨᱮ ᱟᱢᱟᱜ ᱩᱢᱮᱨ ᱦᱳᱭᱳᱜ ᱡᱚᱨᱩᱨᱤ᱾',
    'Both regimes give the same tax.': 'ᱵᱟᱨᱮᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱴᱮᱠᱥ ᱢᱤᱛ ᱞᱮᱠᱟ᱾',
    'Non-resident.': 'ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ᱾',
    'There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.': 'ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱟᱹᱜᱤᱫ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ ᱥᱤᱢᱟ, 80TTB ᱟᱨ ᱨᱤᱵᱮᱴ ᱵᱟᱹᱱᱩᱜ, ᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ₹2.5 ᱞᱟᱠᱷ ᱠᱷᱚᱱ ᱮᱛᱚᱦᱚᱵᱚᱜᱼᱟ᱾',
    '80TTB.': '80TTB.',
    'TDS.': 'TDS.',
    'Form 121.': 'Form 121.',
    'Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.': 'ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ, ᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ ᱟᱢᱟᱜ ᱥᱩᱫ ᱨᱮ TDS ᱵᱚᱱᱫᱚ ᱞᱟᱹᱜᱤᱫ ᱟᱢ ᱯᱚᱨᱛᱤ ᱵᱮᱝᱠ Form 121 ᱜᱷᱳᱥᱚᱱᱟ (ᱢᱟᱨᱮ Form 15H) ᱮᱢᱟ ᱫᱟᱨᱮᱟᱜᱼᱟ᱾',
    'No advance tax.': 'ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ᱾',
    'You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.': 'ᱟᱢ ᱵᱮᱯᱟᱨ ᱟᱨᱡᱟᱣ ᱵᱟᱹᱱᱩᱜ 60 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱩᱢᱮᱨ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱠᱟᱱᱟᱢ, ᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱞᱟᱦᱟ ᱮᱢᱚᱜ ᱴᱟᱠᱟ ᱢᱤᱛ ᱰᱷᱟᱳ ᱨᱮ ᱮᱢᱟ ᱫᱟᱨᱮᱟᱜᱼᱟ᱾',
    'Advance tax applies.': 'ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱚᱜᱼᱟ᱾',
    'With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.': 'ᱵᱮᱯᱟᱨ ᱥᱮ ᱯᱮᱥᱟ ᱟᱨᱡᱟᱣ ᱥᱟᱶ ᱦᱟᱲᱟᱢ ᱦᱚᱲ ᱪᱷᱩᱴ ᱟᱲᱟᱹᱜᱼᱟ, ᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ TDS ᱛᱟᱭᱚᱢ ᱵᱟᱠᱤ ᱴᱮᱠᱥ ₹10,000 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ ᱠᱤᱥᱛᱤ ᱨᱮ ᱴᱮᱠᱥ ᱮᱢᱟ ᱢᱮ᱾',
    'As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.': 'ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱮᱠᱟ, TDS ᱛᱟᱭᱚᱢ ᱵᱟᱠᱤ ᱴᱮᱠᱥ ₹10,000 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ ᱠᱤᱥᱛᱤ ᱨᱮ ᱴᱮᱠᱥ ᱮᱢᱟ ᱢᱮ᱾',
    'You may not need to file a return.': 'ᱟᱢ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱡᱚᱨᱩᱨᱤ ᱵᱟᱝ ᱦᱳᱭᱳᱜ ᱫᱟᱨᱮᱟᱜᱼᱟ᱾',
    'At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.': '75 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱩᱢᱮᱨ ᱨᱮ, ᱯᱮᱱᱥᱚᱱ ᱟᱨ ᱥᱩᱫ ᱜᱮᱭᱮ ᱟᱨ ᱡᱚᱛᱚ ᱯᱮᱱᱥᱚᱱ ᱮᱢᱟᱜ ᱢᱤᱛ ᱵᱮᱝᱠ ᱨᱮ ᱢᱮᱱᱟᱜ ᱠᱷᱟᱱ, ᱟᱢ ᱚᱱᱟ ᱵᱮᱝᱠ Form 125 (ᱱᱚᱣᱟ Form 12BBA ᱨᱮᱭᱟᱜ ᱡᱟᱭᱜᱟ ᱨᱮ) ᱮᱢᱟ ᱫᱟᱨᱮᱟᱜᱼᱟ ᱟᱨ ᱵᱮᱝᱠ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱠᱟᱴᱟᱣ ᱮᱟ᱾ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱨᱤᱯᱷᱟᱱᱰ ᱞᱟᱹᱜᱤᱫ ᱥᱮ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ ᱢᱮᱱᱟᱜ ᱠᱷᱟᱱ ᱚᱞ ᱜᱮ ᱡᱚᱨᱩᱨᱤ᱾',
    'The no-return rule for age 75 and over does not apply yet.': '75 ᱟᱨ ᱵᱟᱹᱲᱛᱤ ᱩᱢᱮᱨ ᱨᱮᱭᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱵᱟᱝ ᱚᱞ ᱱᱤᱭᱚᱢ ᱱᱤᱛᱚᱜ ᱵᱟᱝ ᱞᱟᱜᱟᱣ ᱚᱜᱼᱟ᱾',
    'It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.': 'ᱱᱚᱣᱟ ᱞᱟᱹᱜᱤᱫ ᱯᱮᱱᱥᱚᱱ ᱟᱨ ᱥᱩᱫ ᱜᱮᱭᱮ ᱡᱚᱨᱩᱨᱤ, ᱯᱮᱱᱥᱚᱱ ᱮᱢᱟᱜ ᱵᱮᱝᱠ ᱠᱷᱚᱱ ᱜᱮ ᱥᱩᱫ, ᱟᱨ ᱵᱷᱟᱲᱟ, SCSS ᱥᱮ ᱮᱱᱩᱤᱴᱤ ᱞᱮᱠᱟ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ ᱵᱟᱹᱱᱩᱜ᱾',
    'It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.': 'ᱱᱚᱣᱟ ᱞᱟᱹᱜᱤᱫ ᱯᱮᱱᱥᱚᱱ ᱟᱨ ᱥᱩᱫ ᱜᱮᱭᱮ ᱡᱚᱨᱩᱨᱤ, ᱯᱮᱱᱥᱚᱱ ᱮᱢᱟᱜ ᱵᱮᱝᱠ ᱠᱷᱚᱱ ᱜᱮ ᱥᱩᱫ, ᱟᱨ ᱵᱷᱟᱲᱟ, SCSS ᱥᱮ ᱮᱱᱩᱤᱴᱤ ᱞᱮᱠᱟ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ ᱵᱟᱹᱱᱩᱜ᱾ ᱟᱢᱟᱜ ᱯᱮᱱᱥᱚᱱ ᱟᱨ ᱥᱩᱫ ᱢᱤᱛ ᱵᱮᱝᱠ ᱨᱮ ᱢᱮᱱᱟᱜ ᱠᱷᱟᱱ ᱵᱟᱠᱥ ᱨᱮ ᱴᱤᱠ ᱢᱮ᱾',
    'Taxed as salary': 'ᱫᱚᱨᱢᱟᱦᱟ ᱞᱮᱠᱟ ᱴᱮᱠᱥ',
    'Standard deduction on it': 'ᱱᱚᱣᱟ ᱨᱮ ᱤᱥᱴᱮᱱᱰᱟᱨᱰ ᱠᱟᱴᱟᱣ',
    'Bank, co-operative and post office deposit interest': 'ᱵᱮᱝᱠ, ᱥᱚᱢᱵᱟᱭ ᱟᱨ ᱯᱳᱥᱴ ᱳᱯᱷᱤᱥ ᱡᱚᱢᱟ ᱥᱩᱫ',
    'SCSS interest': 'SCSS ᱥᱩᱫ',
    'No standard deduction': 'ᱤᱥᱴᱮᱱᱰᱟᱨᱰ ᱠᱟᱴᱟᱣ ᱵᱟᱹᱱᱩᱜ',
    'Rent after the 30% deduction': '30% ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ ᱵᱷᱟᱲᱟ',
    'New regime: income taxed at slab rates': 'ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ: ᱥᱞᱟᱵ ᱨᱮᱴ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱟᱨᱡᱟᱣ',
    'New regime: tax with cess': 'ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ: ᱥᱮᱥ ᱥᱟᱶ ᱴᱮᱠᱥ',
    'Old regime: income before deductions': 'ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ: ᱠᱟᱴᱟᱣ ᱞᱟᱦᱟ ᱟᱨᱡᱟᱣ',
    'Less 80TTB': '80TTB ᱠᱟᱴᱟᱣ',
    'Less other old-regime deductions': 'ᱮᱴᱟᱜ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱠᱟᱴᱟᱣ ᱠᱟᱴᱟᱣ',
    '80C, 80D and the like': '80C, 80D ᱟᱨ ᱚᱱᱠᱟ',
    'Old regime: income taxed at slab rates': 'ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ: ᱥᱞᱟᱵ ᱨᱮᱴ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱟᱨᱡᱟᱣ',
    'Old regime: tax with cess': 'ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ: ᱥᱮᱥ ᱥᱟᱶ ᱴᱮᱠᱥ',
    'The cheaper regime': 'ᱠᱟᱹᱢ ᱴᱮᱠᱥ ᱨᱤᱡᱤᱢ',
    'Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.': 'TDS ᱠᱟᱴᱟᱣ ᱥᱮ ᱵᱟᱝ, ᱥᱩᱫ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱚᱜᱼᱟ; ᱟᱢᱟᱜ Form 26AS ᱟᱨ AIS ᱧᱮᱞ ᱢᱮ᱾ ᱵᱷᱟᱲᱟ 30% ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ, ᱢᱚᱱᱤᱥᱤᱯᱟᱞ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ ᱩᱫᱩᱟᱠᱟᱱᱟ; ᱚᱲᱟᱜ ᱨᱤᱱ ᱥᱩᱫ ᱞᱟᱹᱜᱤᱫ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱠᱟᱴᱟᱣ ᱨᱮ ᱥᱮᱞᱮᱫ ᱢᱮ᱾',
}

W = {
    ', SCSS interest included': ', SCSS ᱥᱩᱫ ᱥᱟᱶ',
    '60 to 79': '60 ᱠᱷᱚᱱ 79',
    '80 or older': '80 ᱥᱮ ᱵᱟᱹᱲᱛᱤ',
}

P = [
    ('^Your tax: <em>(−?₹[\\d,.]+)</em> in the (new|old) regime$',
     'ᱟᱢᱟᱜ ᱴᱮᱠᱥ: $2 ᱨᱤᱡᱤᱢ ᱨᱮ <em>$1</em>'),
    ('^Your tax: (−?₹[\\d,.]+) in the (new|old) regime$',
     'ᱟᱢᱟᱜ ᱴᱮᱠᱥ: $2 ᱨᱤᱡᱤᱢ ᱨᱮ $1'),
    ('^No tax: <em>₹0</em> in the (new|old) regime$',
     'ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ: $1 ᱨᱤᱡᱤᱢ ᱨᱮ <em>₹0</em>'),
    ('^No tax: ₹0 in the (new|old) regime$',
     'ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ: $1 ᱨᱤᱡᱤᱢ ᱨᱮ ₹0'),
    ('^The (new|old) regime is cheaper by (−?₹[\\d,.]+)\\.$',
     '$1 ᱨᱤᱡᱤᱢ $2 ᱠᱟᱹᱢ᱾'),
    ('^(−?₹[\\d,.]+) of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\\. Annuities and other income are not counted\\.$',
     'ᱵᱮᱝᱠ, ᱥᱚᱢᱵᱟᱭ ᱵᱮᱝᱠ ᱟᱨ ᱯᱳᱥᱴ ᱳᱯᱷᱤᱥ ᱡᱚᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱥᱩᱫ ᱠᱷᱚᱱ $1 ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ ᱠᱟᱴᱟᱣ ᱫᱟᱨᱮᱟᱜᱼᱟ$2. ᱮᱱᱩᱤᱴᱤ ᱟᱨ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ ᱵᱟᱝ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ᱾'),
    ('^If all your deposit interest of (−?₹[\\d,.]+) is with one bank, that bank deducts TDS at 10% on it \\((−?₹[\\d,.]+)\\) because it is over ₹1 lakh, unless you give Form 121\\. Interest with several banks is counted bank by bank\\.$',
     'ᱟᱢᱟᱜ ᱡᱚᱛᱚ ᱡᱚᱢᱟ ᱥᱩᱫ $1 ᱢᱤᱛ ᱵᱮᱝᱠ ᱨᱮ ᱢᱮᱱᱟᱜ ᱠᱷᱟᱱ, ᱚᱱᱟ ᱵᱮᱝᱠ ᱚᱱᱟ ᱨᱮ 10% TDS ($2) ᱠᱟᱴᱟᱣ ᱮᱟ ᱪᱮᱫᱟᱜ ᱱᱚᱣᱟ ₹1 ᱞᱟᱠᱷ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ, ᱟᱢ Form 121 ᱵᱟᱝ ᱮᱢ ᱦᱟᱵᱤᱪ᱾ ᱟᱭᱢᱟ ᱵᱮᱝᱠ ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱯᱚᱨᱛᱤ ᱵᱮᱝᱠ ᱨᱮ ᱮᱴᱟᱜ ᱮᱴᱟᱜ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ᱾'),
    ('^No TDS on your deposit interest of (−?₹[\\d,.]+) while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\\.$',
     'ᱯᱚᱨᱛᱤ ᱵᱮᱝᱠ, ᱯᱳᱥᱴ ᱳᱯᱷᱤᱥ ᱥᱮ ᱥᱚᱢᱵᱟᱭ ᱵᱮᱝᱠ ᱨᱮ ᱥᱩᱫ ᱥᱮᱨᱢᱟ ᱨᱮ ₹1 ᱞᱟᱠᱷ ᱥᱮ ᱠᱟᱹᱢ ᱛᱟᱦᱮᱸ ᱦᱟᱵᱤᱪ, ᱟᱢᱟᱜ $1 ᱡᱚᱢᱟ ᱥᱩᱫ ᱨᱮ TDS ᱵᱟᱝ ᱠᱟᱴᱟᱣ ᱚᱜᱼᱟ᱾'),
    ('^(−?₹[\\d,.]+) in the new regime, (−?₹[\\d,.]+) in the old, at most the pension$',
     'ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮ $1, ᱢᱟᱨᱮ ᱨᱮ $2, ᱯᱮᱱᱥᱚᱱ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱵᱟᱝ'),
    ('^(−?₹[\\d,.]+) × 70%$',
     '$1 × 70%'),
    ('^Nil up to (₹[\\d.]+ (?:lakh|crore)); rebate makes income up to (₹[\\d.]+ (?:lakh|crore)) tax-free$',
     '$1 ᱦᱟᱵᱤᱪ ᱵᱟᱹᱱᱩᱜ; ᱨᱤᱵᱮᱴ $2 ᱦᱟᱵᱤᱪ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ ᱵᱮᱱᱟᱣ ᱮᱟ'),
    ('^Up to (−?₹[\\d,.]+) of deposit and SCSS interest$',
     'ᱡᱚᱢᱟ ᱟᱨ SCSS ᱥᱩᱫ ᱨᱮᱭᱟᱜ $1 ᱦᱟᱵᱤᱪ'),
    ('^Nil up to (−?₹[\\d,.]+) for your age$',
     'ᱟᱢᱟᱜ ᱩᱢᱮᱨ ᱞᱟᱹᱜᱤᱫ $1 ᱦᱟᱵᱤᱪ ᱵᱟᱹᱱᱩᱜ'),
    ('^Age (\\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first (−?₹[\\d,.]+) of income is tax-free\\.$',
     '$1 ᱥᱮᱨᱢᱟ ᱩᱢᱮᱨ ᱨᱮ ᱟᱢ $2 ᱜᱚᱱᱚᱴ ᱨᱮ ᱢᱮᱱᱟᱢ: ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱯᱟᱦᱤᱞ $3 ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ᱾'),
    ('^Age (\\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first (−?₹[\\d,.]+) of income is tax-free only for residents, so non-residents start at ₹2\\.5 lakh\\.$',
     '$1 ᱥᱮᱨᱢᱟ ᱩᱢᱮᱨ ᱨᱮ ᱟᱢ $2 ᱜᱚᱱᱚᱴ ᱨᱮ ᱢᱮᱱᱟᱢ: ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱯᱟᱦᱤᱞ $3 ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱟᱹᱜᱤᱫ ᱜᱮᱭᱮ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ, ᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱨᱮ ₹2.5 ᱞᱟᱠᱷ ᱠᱷᱚᱱ ᱴᱮᱠᱥ ᱮᱛᱚᱦᱚᱵᱚᱜᱼᱟ᱾'),
    ('^My tax as a senior citizen for (\\d{4}-\\d{2}): (−?₹[\\d,.]+) in the (new|old) regime\\.$',
     'ᱦᱟᱲᱟᱢ ᱦᱚᱲ ᱞᱮᱠᱟ $1 ᱞᱟᱹᱜᱤᱫ ᱤᱧᱟᱜ ᱴᱮᱠᱥ: $3 ᱨᱤᱡᱤᱢ ᱨᱮ $2.'),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, ᱮᱱᱭᱩᱤᱴᱤ ᱥᱮ ᱵᱷᱟᱲᱟ",
    "Open if you have any other income":
        "ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ ᱢᱮᱱᱟᱜ ᱠᱷᱟᱱ ᱡᱷᱤᱡ ᱢᱮ",
})
