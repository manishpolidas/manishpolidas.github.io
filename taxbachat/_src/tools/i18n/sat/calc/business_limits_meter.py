"""Santali page sat/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='ᱵᱮᱯᱟᱨ ᱥᱤᱢᱟ ᱢᱤᱴᱟᱨ',
    title=f'ᱵᱮᱯᱟᱨ ᱥᱤᱢᱟ ᱢᱤᱴᱟᱨ: ᱚᱰᱤᱴ, ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ, GST, ᱟᱱᱫᱟ ᱴᱮᱠᱥ, ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ, {Y}' + f" | {C.SITE_NAME}",
    desc='ᱱᱤᱛᱚᱜ ᱦᱟᱵᱤᱪ ᱟᱨ ᱟᱥᱟ ᱧᱟᱢ ᱴᱟᱠᱟ ᱚᱞ ᱢᱮ: ᱟᱱᱫᱟ ᱴᱮᱠᱥ ᱭᱳᱡᱚᱱᱟ, ᱴᱮᱠᱥ ᱚᱰᱤᱴ, ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ ᱟᱨ GST ᱨᱮᱡᱤᱥᱴᱨᱮᱥᱚᱱ ᱥᱤᱢᱟ ᱞᱟᱦᱟ ᱛᱤᱱᱟᱹᱜ ᱵᱟᱠᱤ ᱢᱮᱱᱟᱜᱼᱟ᱾',
    blurb='ᱱᱚᱶᱟ ᱥᱮᱨᱢᱟ ᱟᱢᱟᱜ ᱵᱮᱯᱟᱨ ᱪᱮᱫ ᱥᱤᱢᱟ ᱠᱚ ᱯᱟᱨ ᱠᱮᱫᱟ, ᱟᱨ ᱛᱤᱱᱟᱹᱜ ᱵᱟᱠᱤ ᱢᱮᱱᱟᱜᱼᱟ᱾',
    h1='ᱵᱮᱯᱟᱨ ᱥᱤᱢᱟ ᱢᱤᱴᱟᱨ',
    lede='ᱱᱚᱶᱟ ᱥᱮᱨᱢᱟ ᱱᱤᱛᱚᱜ ᱦᱟᱵᱤᱪ ᱧᱟᱢ ᱴᱟᱠᱟ ᱟᱨ ᱵᱟᱠᱤ ᱥᱮᱨᱢᱟ ᱨᱮ ᱟᱥᱟ ᱧᱟᱢ ᱴᱟᱠᱟ ᱚᱞ ᱢᱮ᱾ ᱟᱱᱫᱟ ᱴᱮᱠᱥ ᱭᱳᱡᱚᱱᱟ, ᱴᱮᱠᱥ ᱚᱰᱤᱴ, ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ ᱟᱨ GST ᱨᱮᱡᱤᱥᱴᱨᱮᱥᱚᱱ ᱥᱤᱢᱟ ᱞᱟᱦᱟ ᱛᱤᱱᱟᱹᱜ ᱵᱟᱠᱤ ᱢᱮᱱᱟᱜᱼᱟ, ᱟᱨ ᱪᱮᱫ ᱥᱤᱢᱟ ᱠᱚ ᱟᱢ ᱞᱟᱦᱟ ᱜᱮ ᱯᱟᱨ ᱮᱢ ᱠᱮᱫᱟ ᱧᱮᱞ ᱢᱮ᱾',
    small=f'ᱛᱟᱦᱮᱸᱱᱤᱡ ᱦᱚᱲ ᱥᱮ HUF ᱞᱟᱹᱜᱤᱫ, ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ {Y}, ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮᱭᱟᱜ ᱢᱩᱞ ᱪᱷᱩᱴ ᱥᱟᱶ᱾ ᱮᱞ ᱠᱚ ᱵᱮᱯᱟᱨ ᱥᱮ ᱯᱮᱥᱟ ᱜᱮ ᱨᱮᱭᱟᱜ᱾' + " " + SHORT,
    secs=[('ᱥᱤᱢᱟ ᱠᱚ', [
        'ᱟᱱᱫᱟ ᱴᱮᱠᱥ ᱭᱳᱡᱚᱱᱟ (ᱫᱷᱟᱨᱟ 58): ᱴᱟᱨᱱᱳᱵᱷᱟᱨ ₹2 ᱠᱚᱨᱚᱲ ᱦᱟᱵᱤᱪ, ᱥᱮ ᱱᱟᱜᱟᱫ ᱧᱟᱢ ᱴᱟᱠᱟ ᱨᱮᱭᱟᱜ 5% ᱥᱮ ᱠᱟᱹᱢ ᱠᱷᱟᱱ ₹3 ᱠᱚᱨᱚᱲ; ᱫᱷᱟᱨᱟ 62(4) ᱞᱤᱥᱴ ᱨᱮᱭᱟᱜ ᱯᱮᱥᱟ ᱞᱟᱹᱜᱤᱫ ₹50 ᱞᱟᱠᱷ ᱥᱮ ₹75 ᱞᱟᱠᱷ᱾',
        'ᱴᱮᱠᱥ ᱚᱰᱤᱴ (ᱫᱷᱟᱨᱟ 63): ᱴᱟᱨᱱᱳᱵᱷᱟᱨ ₹1 ᱠᱚᱨᱚᱲ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ, ᱥᱮ ᱱᱟᱜᱟᱫ ᱧᱟᱢ ᱴᱟᱠᱟ ᱟᱨ ᱱᱟᱜᱟᱫ ᱮᱢ ᱴᱟᱠᱟ ᱵᱟᱨᱭᱟ ᱜᱮ 5% ᱥᱮ ᱠᱟᱹᱢ ᱠᱷᱟᱱ ₹10 ᱠᱚᱨᱚᱲ; ᱯᱮᱥᱟ ᱨᱮ ₹50 ᱞᱟᱠᱷ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ᱾ ᱭᱳᱡᱚᱱᱟ ᱥᱤᱢᱟ ᱵᱷᱤᱛᱤᱨ ᱟᱱᱫᱟ ᱞᱟᱵᱷ ᱜᱷᱳᱥᱚᱱᱟ ᱠᱷᱟᱱ ᱚᱰᱤᱴ ᱵᱟᱹᱱᱩᱜ᱾',
        'ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ (ᱫᱷᱟᱨᱟ 62): ᱞᱟᱦᱟ ᱯᱮ ᱥᱮᱨᱢᱟ ᱠᱷᱚᱱ ᱡᱟᱦᱟᱱ ᱥᱮᱨᱢᱟ ᱨᱮ ᱟᱨᱡᱟᱣ ₹2,50,000 ᱠᱷᱚᱱ ᱥᱮ ᱴᱟᱨᱱᱳᱵᱷᱟᱨ ₹25 ᱞᱟᱠᱷ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ; ᱫᱷᱟᱨᱟ 62(4) ᱞᱤᱥᱴ ᱨᱮᱭᱟᱜ ᱯᱮᱥᱟ ᱞᱟᱹᱜᱤᱫ ᱥᱟᱵᱚᱫᱤᱱ᱾',
        'GST ᱨᱮᱡᱤᱥᱴᱨᱮᱥᱚᱱ: ᱡᱤᱱᱤᱥ ᱞᱟᱹᱜᱤᱫ ₹40 ᱞᱟᱠᱷ, ᱥᱮᱵᱟ ᱞᱟᱹᱜᱤᱫ ₹20 ᱞᱟᱠᱷ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱴᱟᱨᱱᱳᱵᱷᱟᱨ, ᱛᱤᱱᱟᱹᱜ ᱨᱟᱡ ᱨᱮ ᱠᱟᱹᱢ᱾ ᱯᱟᱨ ᱛᱟᱭᱚᱢ 30 ᱫᱤᱱ ᱵᱷᱤᱛᱤᱨ ᱨᱮᱡᱤᱥᱴᱨᱮᱥᱚᱱ ᱢᱮ᱾',
    ]), ('ᱢᱤᱴᱟᱨ ᱪᱮᱛ ᱞᱮᱠᱟ ᱠᱟᱹᱢᱤ ᱮᱟ', [
        'ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱮᱞ = ᱱᱤᱛᱚᱜ ᱦᱟᱵᱤᱪ ᱧᱟᱢᱟᱠᱟᱱ ᱴᱟᱠᱟ ᱟᱨ 31 ᱢᱟᱨᱪ 2027 ᱦᱟᱵᱤᱪ ᱟᱥᱟ ᱴᱟᱠᱟ; ᱵᱟᱠᱤ ᱥᱤᱢᱟ ᱫᱚ ᱯᱚᱨᱛᱤ ᱥᱤᱢᱟ ᱦᱟᱵᱤᱪ ᱟᱸᱛᱚᱨ ᱠᱟᱱᱟ᱾',
        'ᱢᱩᱞ ᱪᱷᱩᱴ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱟᱨᱡᱟᱣ ᱥᱟᱶ ᱟᱱᱫᱟ ᱞᱟᱵᱷ ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱜᱷᱳᱥᱚᱱᱟ ᱠᱷᱟᱱ ᱱᱚᱶᱟ ᱥᱮᱨᱢᱟ ᱜᱮ ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ ᱟᱨ ᱚᱰᱤᱴ ᱡᱚᱨᱩᱨᱤ (ᱫᱷᱟᱨᱟ 58(3) ᱟᱨ 62(2)(c))᱾',
        'ᱱᱚᱶᱟ ᱫᱚ ᱠᱷᱚᱵᱚᱨ ᱠᱟᱱᱟ, ᱥᱟᱞᱦᱟ ᱵᱟᱝ᱾ ᱱᱤᱭᱚᱢ ᱠᱚ ᱫᱚ ᱴᱮᱠᱥ ᱚᱰᱤᱴ, ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ ᱟᱨ GST ᱨᱮᱡᱤᱥᱴᱨᱮᱥᱚᱱ ᱪᱮᱠᱟᱨ ᱨᱮ ᱢᱮᱱᱟᱜ ᱞᱮᱠᱟ ᱜᱮ᱾',
    ])])

W = {}

E = {
    'Your business':
        'ᱟᱢᱟᱜ ᱵᱮᱯᱟᱨ',
    'Your work':
        'ᱟᱢᱟᱜ ᱠᱟᱹᱢᱤ',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'ᱫᱷᱟᱨᱟ 62(4) ᱨᱮᱭᱟᱜ ᱞᱤᱥᱴ: ᱟᱹᱭᱤᱱ, ᱨᱟᱱ ᱫᱟᱨᱩ, ᱤᱱᱡᱤᱱᱤᱭᱟᱨᱤᱝ, ᱟᱨᱠᱤᱴᱮᱠᱪᱟᱨ, ᱮᱠᱟᱩᱱᱴᱮᱱᱥᱤ, ᱴᱮᱠᱱᱤᱠᱟᱞ ᱥᱟᱞᱦᱟ, ᱤᱱᱴᱮᱨᱤᱭᱟᱨ ᱰᱮᱠᱳᱨᱮᱥᱚᱱ, ᱠᱷᱚᱵᱚᱨ ᱴᱮᱠᱱᱳᱞᱳᱡᱤ (IT), ᱠᱚᱢᱯᱟᱱᱤ ᱥᱮᱠᱨᱮᱴᱟᱨᱤ',
    'A business selling goods':
        'ᱡᱤᱱᱤᱥ ᱟᱠᱤᱨᱤᱧ ᱵᱮᱯᱟᱨ',
    'A business selling services':
        'ᱥᱮᱵᱟ ᱮᱢ ᱵᱮᱯᱟᱨ',
    'A business selling goods and services':
        'ᱡᱤᱱᱤᱥ ᱟᱨ ᱥᱮᱵᱟ, ᱵᱟᱨᱭᱟ ᱜᱮ ᱵᱮᱯᱟᱨ',
    'A profession on the section 62(4) list':
        'ᱫᱷᱟᱨᱟ 62(4) ᱞᱤᱥᱴ ᱨᱮᱭᱟᱜ ᱯᱮᱥᱟ',
    'Another profession or freelancing':
        'ᱮᱴᱟᱜ ᱯᱮᱥᱟ ᱥᱮ ᱯᱷᱨᱤᱞᱟᱱᱥᱤᱝ',
    'Pick your state':
        'ᱟᱢᱟᱜ ᱨᱟᱡ ᱵᱟᱪᱷᱟᱣ ᱢᱮ',
    'Your state or union territory':
        'ᱟᱢᱟᱜ ᱨᱟᱡ ᱥᱮ ᱥᱮᱱᱴᱨᱟᱞ ᱥᱟᱥᱚᱱ ᱴᱚᱴᱷᱟ',
    'For the GST limit, which is lower in some states':
        'GST ᱥᱤᱢᱟ ᱞᱟᱹᱜᱤᱫ, ᱡᱟᱦᱟᱸ ᱫᱚ ᱛᱤᱱᱟᱹᱜ ᱨᱟᱡ ᱨᱮ ᱠᱟᱹᱢ',
    'Receipts for 2026-27':
        '2026-27 ᱨᱮᱭᱟᱜ ᱧᱟᱢ ᱴᱟᱠᱟ',
    'Receipts so far':
        'ᱱᱤᱛᱚᱜ ᱦᱟᱵᱤᱪ ᱧᱟᱢ ᱴᱟᱠᱟ',
    'Sales or fees since 1 April 2026':
        '1 ᱮᱯᱨᱤᱞ 2026 ᱠᱷᱚᱱ ᱟᱠᱤᱨᱤᱧ ᱥᱮ ᱯᱷᱤ',
    'Expected for the rest of the year':
        'ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱵᱟᱠᱤ ᱚᱠᱛᱚ ᱨᱮ ᱟᱥᱟ',
    'Up to 31 March 2027':
        '31 ᱢᱟᱨᱪ 2027 ᱦᱟᱵᱤᱪ',
    'Share received in cash (%)':
        'ᱱᱟᱜᱟᱫ ᱨᱮ ᱧᱟᱢᱟᱠᱟᱱ ᱦᱟᱹᱴᱤᱧ (%)',
    'Cash, and cheques or drafts that are not account payee':
        'ᱱᱟᱜᱟᱫ, ᱟᱨ ᱮᱠᱟᱩᱱᱴ-ᱯᱮ ᱵᱟᱝ ᱪᱮᱠ ᱥᱮ ᱰᱨᱟᱯᱴ',
    'More than 5% of my payments are in cash':
        'ᱤᱧᱟᱜ 5% ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱮᱢ ᱴᱟᱠᱟ ᱱᱟᱜᱟᱫ ᱨᱮ ᱦᱩᱭᱩᱜ ᱠᱟᱱᱟ',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'ᱚᱱ ᱚᱠᱛᱮ ᱚᱰᱤᱴ ᱥᱤᱢᱟ ₹10 ᱠᱚᱨᱚᱲ ᱵᱟᱝ, ₹1 ᱠᱚᱨᱚᱲ',
    'Profit and other income':
        'ᱞᱟᱵᱷ ᱟᱨ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ',
    'Profit you will declare for the year':
        'ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱞᱟᱵᱷ ᱡᱟᱦᱟᱸ ᱟᱢ ᱜᱷᱳᱥᱚᱱᱟ ᱮᱢ',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'ᱯᱷᱟᱸᱠᱟ: ᱟᱱᱫᱟ ᱞᱟᱵᱷ (6% ᱥᱮ 8%, ᱥᱮ 50%)',
    'Other income':
        'ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ',
    'Salary after the standard deduction, interest, rent and the rest':
        'ᱤᱥᱴᱮᱱᱰᱟᱨᱰ ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ ᱫᱚᱨᱢᱟᱦᱟ, ᱥᱩᱫ, ᱵᱷᱟᱲᱟ ᱟᱨ ᱮᱴᱟᱜ',
    'I used the presumptive scheme in any of the last five years':
        'ᱯᱟᱧᱪ ᱥᱮᱨᱢᱟ ᱞᱟᱦᱟ ᱠᱷᱚᱱ ᱡᱟᱦᱟᱱ ᱢᱤᱫ ᱥᱮᱨᱢᱟ ᱨᱮ ᱤᱧ ᱟᱱᱫᱟ ᱴᱮᱠᱥ ᱭᱳᱡᱚᱱᱟ ᱦᱟᱛᱟᱣ ᱞᱮᱫᱟᱹᱧ',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'ᱱᱤᱛᱚᱜ ᱠᱟᱹᱢ ᱜᱷᱳᱥᱚᱱᱟ ᱠᱷᱟᱱ ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ ᱟᱨ ᱚᱰᱤᱴ ᱡᱚᱨᱩᱨᱤ (ᱫᱷᱟᱨᱟ 58(7) ᱟᱨ (8))',
    'Do you need a tax audit?':
        'ᱟᱢ ᱴᱮᱠᱥ ᱚᱰᱤᱴ ᱡᱚᱨᱩᱨᱤ?',
    'Do you need books of account?':
        'ᱟᱢ ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ ᱫᱚᱦᱚ ᱞᱟᱹᱠᱛᱤ?',
    'Do you need GST registration?':
        'ᱟᱢ GST ᱨᱮᱡᱤᱥᱴᱨᱮᱥᱚᱱ ᱡᱚᱨᱩᱨᱤ?',
    'Presumptive tax':
        'ᱟᱱᱫᱟ ᱴᱮᱠᱥ',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'ᱟᱢ ᱛᱟᱦᱮᱸᱱᱤᱡ ᱦᱚᱲ ᱥᱮ HUF, ᱮᱞ ᱠᱚ ᱵᱮᱯᱟᱨ ᱥᱮ ᱯᱮᱥᱟ ᱜᱮ ᱨᱮᱭᱟᱜ, ᱟᱨ ᱢᱩᱞ ᱪᱷᱩᱴ ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱟ ᱞᱮᱠᱷᱟ ᱟᱠᱟᱱᱟ᱾',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'ᱱᱚᱶᱟ ᱥᱮᱨᱢᱟ ᱱᱤᱛᱚᱜ ᱦᱟᱵᱤᱪ ᱧᱟᱢ ᱴᱟᱠᱟ ᱟᱨ ᱵᱟᱠᱤ ᱥᱮᱨᱢᱟ ᱨᱮ ᱟᱥᱟ ᱧᱟᱢ ᱴᱟᱠᱟ ᱚᱞ ᱢᱮ᱾',
    'Within':
        'ᱥᱤᱢᱟ ᱵᱷᱤᱛᱤᱨ',
    'Close: within 10%':
        'ᱥᱮᱴᱮᱨ: 10% ᱵᱷᱤᱛᱤᱨ',
    'Crossed already: out of the scheme':
        'ᱞᱟᱦᱟ ᱜᱮ ᱯᱟᱨ ᱮᱱᱟ: ᱭᱳᱡᱚᱱᱟ ᱵᱟᱦᱨᱮ',
    'Expected to cross: out of the scheme':
        'ᱯᱟᱨ ᱦᱩᱭᱩᱜ ᱨᱮᱭᱟᱜ ᱟᱥᱟ: ᱭᱳᱡᱚᱱᱟ ᱵᱟᱦᱨᱮ',
    'Audit needed':
        'ᱚᱰᱤᱴ ᱡᱚᱨᱩᱨᱤ',
    'Audit probably needed':
        'ᱚᱰᱤᱴ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜ ᱡᱚᱨᱩᱨᱤ',
    'Over, but excused while you declare the presumptive profit':
        'ᱯᱟᱨ ᱮᱱᱟ, ᱢᱮᱱᱠᱷᱟᱱ ᱟᱱᱫᱟ ᱞᱟᱵᱷ ᱜᱷᱳᱥᱚᱱᱟ ᱦᱟᱵᱤᱪ ᱪᱷᱩᱴ',
    'Always needed for a profession on the section 62(4) list':
        'ᱫᱷᱟᱨᱟ 62(4) ᱞᱤᱥᱴ ᱨᱮᱭᱟᱜ ᱯᱮᱥᱟ ᱞᱟᱹᱜᱤᱫ ᱥᱟᱵᱚᱫᱤᱱ ᱡᱚᱨᱩᱨᱤ',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜ ᱡᱚᱨᱩᱨᱤ: ᱟᱹᱭᱤᱱ ᱟᱱᱫᱟ ᱴᱮᱠᱥ ᱭᱳᱡᱚᱱᱟ ᱵᱟᱝ ᱯᱩᱥᱴᱟᱹᱣ ᱪᱷᱩᱴ ᱮᱢᱟ',
    'Crossed: books from 2027-28':
        'ᱯᱟᱨ ᱮᱱᱟ: 2027-28 ᱠᱷᱚᱱ ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ',
    'Crossed: books probably needed from 2027-28':
        'ᱯᱟᱨ ᱮᱱᱟ: 2027-28 ᱠᱷᱚᱱ ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜ ᱡᱚᱨᱩᱨᱤ',
    'Enter your profit to check':
        'ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱟᱢᱟᱜ ᱞᱟᱵᱷ ᱚᱞ ᱢᱮ',
    'Needed: you declare less than the presumptive profit':
        'ᱡᱚᱨᱩᱨᱤ: ᱟᱢ ᱟᱱᱫᱟ ᱞᱟᱵᱷ ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱜᱷᱳᱥᱚᱱᱟ ᱮᱢ ᱠᱟᱱᱟ',
    'Crossed already: register within 30 days':
        'ᱞᱟᱦᱟ ᱜᱮ ᱯᱟᱨ ᱮᱱᱟ: 30 ᱫᱤᱱ ᱵᱷᱤᱛᱤᱨ ᱨᱮᱡᱤᱥᱴᱨᱮᱥᱚᱱ ᱢᱮ',
    'Expected to cross: register within 30 days of crossing':
        'ᱯᱟᱨ ᱦᱩᱭᱩᱜ ᱨᱮᱭᱟᱜ ᱟᱥᱟ: ᱯᱟᱨ ᱛᱟᱭᱚᱢ 30 ᱫᱤᱱ ᱵᱷᱤᱛᱤᱨ ᱨᱮᱡᱤᱥᱴᱨᱮᱥᱚᱱ ᱢᱮ',
    'Not open to this work':
        'ᱱᱚᱶᱟ ᱠᱟᱹᱢᱤ ᱞᱟᱹᱜᱤᱫ ᱵᱟᱝ ᱧᱟᱢᱚᱜᱼᱟ',
    'Presumptive scheme (section 58)':
        'ᱟᱱᱫᱟ ᱴᱮᱠᱥ ᱭᱳᱡᱚᱱᱟ (ᱫᱷᱟᱨᱟ 58)',
    'Tax audit (section 63)':
        'ᱴᱮᱠᱥ ᱚᱰᱤᱴ (ᱫᱷᱟᱨᱟ 63)',
    'Books of account (section 62)':
        'ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ (ᱫᱷᱟᱨᱟ 62)',
    'Books: turnover (section 62)':
        'ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ: ᱴᱟᱨᱱᱳᱵᱷᱟᱨ (ᱫᱷᱟᱨᱟ 62)',
    'Books: income (section 62)':
        'ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ: ᱟᱨᱡᱟᱣ (ᱫᱷᱟᱨᱟ 62)',
    'Books this year (section 62(2)(c))':
        'ᱱᱚᱶᱟ ᱥᱮᱨᱢᱟ ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ (ᱫᱷᱟᱨᱟ 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST ᱨᱮᱡᱤᱥᱴᱨᱮᱥᱚᱱ (CGST ᱟᱹᱭᱤᱱ ᱫᱷᱟᱨᱟ 22)',
    '<em>No</em> limit crossed':
        '<em>ᱡᱟᱦᱟᱱ</em> ᱥᱤᱢᱟ ᱦᱚ ᱵᱟᱝ ᱯᱟᱨ ᱟᱠᱟᱱᱟ',
    'Receipts for the year':
        'ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱧᱟᱢ ᱴᱟᱠᱟ',
    'Next limit':
        'ᱛᱟᱭᱚᱢ ᱥᱤᱢᱟ',
    'Room left before it':
        'ᱚᱱᱟ ᱞᱟᱦᱟ ᱵᱟᱠᱤ ᱥᱤᱢᱟ',
    'Limit':
        'ᱥᱤᱢᱟ',
    'Limit amount':
        'ᱥᱤᱢᱟ ᱴᱟᱠᱟ',
    'Room left':
        'ᱵᱟᱠᱤ ᱥᱤᱢᱟ',
    'Your figure':
        'ᱟᱢᱟᱜ ᱮᱞ',
    'Status':
        'ᱦᱟᱞᱚᱛ',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>ᱵᱟᱨ ᱞᱮᱠᱟᱛᱮ ᱯᱟᱲᱦᱟᱣᱚᱜᱼᱟ᱾</b> ᱢᱩᱞ ᱪᱷᱩᱴ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱟᱨᱡᱟᱣ ᱥᱟᱶ ᱟᱱᱫᱟ ᱞᱟᱵᱷ ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱜᱷᱳᱥᱚᱱᱟ ᱠᱷᱟᱱ, ᱥᱚᱡᱮ ᱯᱟᱲᱦᱟᱣ ᱠᱷᱟᱱ ᱫᱷᱟᱨᱟ 58(3) ᱞᱮᱠᱟᱛᱮ ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ ᱟᱨ ᱚᱰᱤᱴ ᱡᱚᱨᱩᱨᱤ; ᱛᱤᱱᱟᱹᱜ ᱦᱚᱲ ᱫᱚ ᱱᱚᱶᱟ ᱯᱟᱧᱪ ᱥᱮᱨᱢᱟ ᱞᱟᱦᱟ ᱨᱮ ᱭᱳᱡᱚᱱᱟ ᱦᱟᱛᱟᱣᱤᱭᱟᱹ ᱠᱚ ᱞᱟᱹᱜᱤᱫ ᱜᱮ ᱢᱮᱱᱟᱜ ᱠᱚ ᱵᱩᱡᱷᱟᱹᱣ ᱮᱫᱟ᱾ CA ᱛᱮ ᱠᱩᱞᱤ ᱢᱮ᱾',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>ᱟᱢᱟᱜ ᱨᱟᱡ ᱨᱮ GST ᱥᱤᱢᱟ ᱠᱟᱹᱢ᱾</b> ᱱᱚᱸᱰᱮ ᱠᱟᱹᱢ ᱴᱟᱠᱟ ᱦᱟᱛᱟᱣ ᱟᱠᱟᱱᱟ; ᱟᱢᱟᱜ ᱨᱟᱡ ᱨᱮᱭᱟᱜ GST ᱚᱯᱷᱤᱥ ᱠᱷᱚᱱ ᱯᱩᱥᱴᱟᱹᱣ ᱢᱮ᱾',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>ᱟᱢᱟᱜ ᱨᱟᱡ ᱵᱟᱪᱷᱟᱣ ᱢᱮ᱾</b> ᱛᱤᱱᱟᱹᱜ ᱨᱟᱡ ᱨᱮ GST ᱥᱤᱢᱟ ᱠᱟᱹᱢ; ᱚᱱ ᱦᱟᱵᱤᱪ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱥᱤᱢᱟ ᱦᱟᱛᱟᱣ ᱟᱠᱟᱱᱟ᱾',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'ᱵᱟᱠᱤ ᱥᱤᱢᱟ = ᱥᱤᱢᱟ ᱠᱷᱚᱱ ᱱᱚᱶᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱮᱞ ᱠᱟᱴᱟᱣ (ᱱᱤᱛᱚᱜ ᱦᱟᱵᱤᱪ ᱟᱨ ᱟᱥᱟ ᱧᱟᱢ ᱴᱟᱠᱟ); ᱢᱟᱤᱱᱮᱥ ᱮᱞ ᱨᱮᱭᱟᱜ ᱢᱟᱱᱮ ᱟᱢ ᱥᱤᱢᱟ ᱯᱟᱨ ᱮᱢ ᱠᱮᱫᱟ᱾',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'ᱱᱚᱶᱟ ᱥᱮᱨᱢᱟ ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ ᱨᱮᱭᱟᱜ ᱡᱟᱦᱟᱱ ᱥᱤᱢᱟ ᱯᱟᱨ ᱠᱷᱟᱱ ᱛᱟᱭᱚᱢ ᱯᱮ ᱥᱮᱨᱢᱟ ᱦᱤᱥᱟᱵ ᱠᱷᱟᱛᱟ ᱫᱚᱦᱚ ᱞᱟᱹᱠᱛᱤ (ᱫᱷᱟᱨᱟ 62(2)(a)); ᱟᱱᱫᱟ ᱞᱟᱵᱷ ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱜᱷᱳᱥᱚᱱᱟ ᱠᱷᱟᱱ ᱱᱚᱶᱟ ᱥᱮᱨᱢᱟ ᱜᱮ (ᱫᱷᱟᱨᱟ 62(2)(c))᱾',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST ᱴᱟᱨᱱᱳᱵᱷᱟᱨ ᱨᱮ ᱟᱢᱟᱜ PAN ᱞᱟᱛᱟᱨ ᱡᱚᱛᱚ ᱵᱷᱟᱨᱚᱛ ᱨᱮᱭᱟᱜ ᱥᱟᱱᱟᱢ ᱡᱚᱜᱟᱫ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ, ᱪᱷᱩᱴ ᱢᱮᱱᱟᱜ ᱟᱨ ᱵᱤᱫᱮᱥ ᱠᱩᱞ ᱦᱚ; ᱛᱤᱱᱟᱹᱜ ᱦᱟᱹᱞᱤ ᱨᱮ ᱯᱩᱭᱞᱩ ᱴᱟᱠᱟ ᱠᱷᱚᱱ ᱜᱮ ᱨᱮᱡᱤᱥᱴᱨᱮᱥᱚᱱ ᱡᱚᱨᱩᱨᱤ, ᱡᱮᱢᱚᱱ ᱮᱴᱟᱜ ᱨᱟᱡ ᱨᱮ ᱡᱤᱱᱤᱥ ᱟᱠᱤᱨᱤᱧ᱾',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'ᱮᱠᱟᱩᱱᱴ-ᱯᱮ ᱵᱟᱝ ᱪᱮᱠ ᱥᱮ ᱰᱨᱟᱯᱴ ᱱᱟᱜᱟᱫ ᱞᱮᱠᱟ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 58(9) ᱟᱨ 63(5)(b))᱾',
    'So far plus expected':
        'ᱱᱤᱛᱚᱜ ᱦᱟᱵᱤᱪ ᱟᱨ ᱟᱥᱟ',
    'Received in cash':
        'ᱱᱟᱜᱟᱫ ᱧᱟᱢᱟᱠᱟᱱ',
    'Presumptive profit':
        'ᱟᱱᱫᱟ ᱞᱟᱵᱷ',
    '6% of receipts by bank or UPI, 8% of cash':
        'ᱵᱮᱝᱠ ᱥᱮ UPI ᱦᱚᱛᱮᱛᱮ ᱧᱟᱢᱟᱠᱟᱱ ᱴᱟᱠᱟ ᱨᱮᱭᱟᱜ 6%, ᱱᱟᱜᱟᱫ ᱨᱮᱭᱟᱜ 8%',
    'Profit for the year':
        'ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱞᱟᱵᱷ',
    'As you entered':
        'ᱟᱢ ᱚᱞᱟᱠᱟᱫ ᱞᱮᱠᱟ',
    'Taken as the presumptive profit':
        'ᱟᱱᱫᱟ ᱞᱟᱵᱷ ᱦᱟᱛᱟᱣ ᱟᱠᱟᱱᱟ',
    'Total income':
        'ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ',
    'Profit plus other income':
        'ᱞᱟᱵᱷ ᱟᱨ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ',
    'Basic exemption':
        'ᱢᱩᱞ ᱪᱷᱩᱴ',
    'New regime':
        'ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ',
    'Result':
        'ᱚᱨᱡᱚ',
    'No limit crossed':
        'ᱡᱟᱦᱟᱱ ᱥᱤᱢᱟ ᱦᱚ ᱵᱟᱝ ᱯᱟᱨ ᱟᱠᱟᱱᱟ',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 ᱠᱷᱚᱱ $1$2$4 ᱥᱤᱢᱟ ᱯᱟᱨ ᱮᱱᱟ'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 ᱨᱮᱭᱟᱜ ᱧᱟᱢ ᱴᱟᱠᱟ: $1 (ᱱᱤᱛᱚᱜ ᱦᱟᱵᱤᱪ $2 ᱟᱨ ᱟᱥᱟ $3), $4 ᱱᱟᱜᱟᱫ ᱨᱮ᱾'),
    (r"^" + RATE + r" of receipts$",
     'ᱧᱟᱢ ᱴᱟᱠᱟ ᱨᱮᱭᱟᱜ $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 ᱨᱮ ᱵᱮᱯᱟᱨ ᱥᱤᱢᱟ: $2 ᱠᱷᱚᱱ $1 ᱯᱟᱨ ᱮᱱᱟ᱾'),
]
