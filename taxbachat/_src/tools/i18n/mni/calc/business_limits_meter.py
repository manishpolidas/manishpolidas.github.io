"""Manipuri page mni/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='ꯕꯤꯖꯤꯅꯦꯁ ꯉꯝꯈꯩ ꯃꯤꯇꯔ',
    title=f'ꯕꯤꯖꯤꯅꯦꯁ ꯉꯝꯈꯩ ꯃꯤꯇꯔ: ꯑꯣꯗꯤꯠ, ꯂꯥꯏꯔꯤꯛ, GST, ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ, ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y}' + f" | {C.SITE_NAME}",
    desc='ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯑꯃꯁꯨꯡ ꯊꯥꯖꯕ ꯐꯡꯕ ꯁꯦꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ ꯁ꯭ꯀꯤꯝ, ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ, ꯂꯥꯏꯔꯤꯛ ꯑꯃꯁꯨꯡ GST ꯔꯦꯖꯤꯁꯇ꯭ꯔꯦꯁꯅꯒꯤ ꯉꯝꯈꯩꯒꯤ ꯃꯃꯥꯡꯗ ꯀꯌꯥ ꯂꯦꯝꯂꯤꯕꯒꯦ꯫',
    blurb='ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯀꯤ ꯕꯤꯖꯤꯅꯦꯁꯅ ꯀꯔꯤ ꯉꯝꯈꯩꯁꯤꯡ ꯍꯦꯟꯊꯣꯛꯂꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯀꯌꯥ ꯂꯦꯝꯂꯤꯕꯒꯦ꯫',
    h1='ꯕꯤꯖꯤꯅꯦꯁ ꯉꯝꯈꯩ ꯃꯤꯇꯔ',
    lede='ꯆꯍꯤ ꯑꯁꯤꯗ ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯐꯡꯕ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯆꯍꯤꯒꯤ ꯂꯦꯝꯂꯤꯕ ꯃꯇꯝꯗ ꯊꯥꯖꯕ ꯁꯦꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ ꯁ꯭ꯀꯤꯝ, ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ, ꯂꯥꯏꯔꯤꯛ ꯑꯃꯁꯨꯡ GST ꯔꯦꯖꯤꯁꯇ꯭ꯔꯦꯁꯅꯒꯤ ꯉꯝꯈꯩꯒꯤ ꯃꯃꯥꯡꯗ ꯀꯌꯥ ꯂꯦꯝꯂꯤꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯀꯔꯤ ꯉꯝꯈꯩꯁꯤꯡ ꯍꯧꯈꯔꯒ ꯍꯦꯟꯊꯣꯛꯂꯕꯒꯦ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    small=f'ꯔꯦꯁꯤꯗꯦꯟꯇ ꯃꯤꯑꯣꯏ ꯅꯠꯇ꯭ꯔꯒ HUFꯒꯤꯗꯃꯛ, ꯇꯦꯛꯁ ꯆꯍꯤ {Y}, ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟꯒ ꯂꯣꯌꯅꯅ꯫ ꯃꯁꯤꯡꯁꯤꯡ ꯕꯤꯖꯤꯅꯦꯁ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯔꯣꯐꯦꯁꯟꯒꯤ ꯈꯛ꯫' + " " + SHORT,
    secs=[('ꯉꯝꯈꯩꯁꯤꯡ', [
        'ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ ꯁ꯭ꯀꯤꯝ (ꯁꯦꯛꯁꯟ 58): ꯇꯔꯅꯣꯚꯔ ₹2 ꯀ꯭ꯔꯣꯔ ꯐꯥꯎꯕ, ꯅꯠꯇ꯭ꯔꯒ ꯀ꯭ꯌꯥꯁ ꯐꯡꯕ ꯁꯦꯜꯒꯤ 5% ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯕꯗꯤ ₹3 ꯀ꯭ꯔꯣꯔ; ꯁꯦꯛꯁꯟ 62(4)ꯒꯤ ꯂꯤꯁ꯭ꯠꯇ ꯌꯥꯎꯕ ꯄ꯭ꯔꯣꯐꯦꯁꯅꯒꯤꯗꯃꯛ ₹50 ꯂꯥꯈ ꯅꯠꯇ꯭ꯔꯒ ₹75 ꯂꯥꯈ꯫',
        'ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ (ꯁꯦꯛꯁꯟ 63): ꯇꯔꯅꯣꯚꯔ ₹1 ꯀ꯭ꯔꯣꯔꯗꯒꯤ ꯍꯦꯟꯕ, ꯅꯠꯇ꯭ꯔꯒ ꯀ꯭ꯌꯥꯁ ꯐꯡꯕ ꯑꯃꯁꯨꯡ ꯀ꯭ꯌꯥꯁ ꯄꯦꯃꯦꯟꯠ ꯑꯅꯤꯃꯛ 5% ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯕꯗꯤ ₹10 ꯀ꯭ꯔꯣꯔ; ꯄ꯭ꯔꯣꯐꯦꯁꯅꯗ ₹50 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯕ꯫ ꯁ꯭ꯀꯤꯃꯒꯤ ꯉꯝꯈꯩꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠ ꯂꯥꯎꯊꯣꯛꯂꯕꯗꯤ ꯑꯣꯗꯤꯠ ꯃꯊꯧ ꯇꯥꯗꯦ꯫',
        'ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ (ꯁꯦꯛꯁꯟ 62): ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤ ꯍꯨꯝꯅꯤꯒꯤ ꯃꯅꯨꯡꯗ ꯆꯍꯤ ꯑꯃꯗ ꯏꯟꯀꯝ ₹2,50,000ꯗꯒꯤ ꯅꯠꯇ꯭ꯔꯒ ꯇꯔꯅꯣꯚꯔ ₹25 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ; ꯁꯦꯛꯁꯟ 62(4)ꯒꯤ ꯂꯤꯁ꯭ꯠꯇ ꯌꯥꯎꯕ ꯄ꯭ꯔꯣꯐꯦꯁꯅꯒꯤꯗꯃꯛ ꯃꯇꯝ ꯄꯨꯝꯕꯗ꯫',
        'GST ꯔꯦꯖꯤꯁꯇ꯭ꯔꯦꯁꯟ: ꯄꯣꯠꯂꯃꯒꯤꯗꯃꯛ ₹40 ꯂꯥꯈ, ꯁꯦꯕꯥꯒꯤꯗꯃꯛ ₹20 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯕ ꯇꯔꯅꯣꯚꯔ, ꯁ꯭ꯇꯦꯠ ꯈꯔꯗ ꯍꯟꯊꯩ꯫ ꯍꯦꯟꯊꯣꯛꯂꯕ ꯃꯇꯨꯡꯗ ꯅꯨꯃꯤꯠ 30ꯒꯤ ꯃꯅꯨꯡꯗ ꯔꯦꯖꯤꯁꯇꯔ ꯇꯧꯕꯤꯌꯨ꯫',
    ]), ('ꯃꯤꯇꯔ ꯑꯁꯤ ꯀꯔꯝꯅ ꯊꯕꯛ ꯇꯧꯕꯒꯦ', [
        'ꯆꯍꯤꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯃꯁꯤꯡ = ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯐꯡꯕ ꯁꯦꯜ ꯑꯃꯁꯨꯡ 31 ꯃꯥꯔꯆ 2027 ꯐꯥꯎꯕ ꯊꯥꯖꯕ ꯁꯦꯜ; ꯂꯦꯝꯂꯤꯕ ꯍꯥꯌꯕꯁꯤ ꯉꯝꯈꯩ ꯈꯨꯗꯤꯡꯃꯛ ꯐꯥꯎꯕꯒꯤ ꯈꯦꯟꯅꯕꯅꯤ꯫',
        'ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟꯗꯒꯤ ꯍꯦꯟꯕ ꯏꯟꯀꯝꯒ ꯂꯣꯌꯅꯅ ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠꯇꯒꯤ ꯍꯟꯊꯅ ꯂꯥꯎꯊꯣꯛꯂꯕꯗꯤ ꯆꯍꯤ ꯑꯁꯤꯗꯃꯛ ꯂꯥꯏꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯑꯣꯗꯤꯠ ꯃꯊꯧ ꯇꯥꯏ (ꯁꯦꯛꯁꯟ 58(3) ꯑꯃꯁꯨꯡ 62(2)(c))꯫',
        'ꯃꯁꯤ ꯏꯟꯐꯣꯔꯃꯦꯁꯟꯅꯤ, ꯄꯥꯎꯇꯥꯛ ꯅꯠꯇꯦ꯫ ꯅꯤꯌꯃꯁꯤꯡ ꯑꯁꯤ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ, ꯂꯥꯏꯔꯤꯛ ꯑꯃꯁꯨꯡ GST ꯔꯦꯖꯤꯁꯇ꯭ꯔꯦꯁꯟ ꯆꯦꯀꯔꯗ ꯂꯩꯕꯒꯨꯝꯕꯅꯤ꯫',
    ])])

W = {}

E = {
    'Your business':
        'ꯅꯍꯥꯛꯀꯤ ꯕꯤꯖꯤꯅꯦꯁ',
    'Your work':
        'ꯅꯍꯥꯛꯀꯤ ꯊꯕꯛ',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'ꯁꯦꯛꯁꯟ 62(4)ꯒꯤ ꯂꯤꯁ꯭ꯠ: ꯂꯤꯒꯦꯜ, ꯃꯦꯗꯤꯀꯦꯜ, ꯏꯟꯖꯤꯅꯤꯌꯔꯤꯡ, ꯑꯥꯔꯀꯤꯇꯦꯛꯆꯔ, ꯑꯀꯥꯎꯟꯇꯦꯟꯁꯤ, ꯇꯦꯛꯅꯤꯀꯦꯜ ꯀꯟꯁꯂꯇꯦꯟꯁꯤ, ꯏꯟꯇꯤꯔꯤꯌꯔ ꯗꯦꯀꯣꯔꯦꯁꯟ, ꯏꯅꯐꯣꯔꯃꯦꯁꯟ ꯇꯦꯛꯅꯣꯂꯣꯖꯤ (IT), ꯀꯝꯄꯅꯤ ꯁꯦꯛꯔꯦꯇꯔꯤ',
    'A business selling goods':
        'ꯄꯣꯠꯂꯝ ꯌꯣꯟꯕ ꯕꯤꯖꯤꯅꯦꯁ',
    'A business selling services':
        'ꯁꯦꯕꯥ ꯄꯤꯕ ꯕꯤꯖꯤꯅꯦꯁ',
    'A business selling goods and services':
        'ꯄꯣꯠꯂꯝ ꯑꯃꯁꯨꯡ ꯁꯦꯕꯥ ꯑꯅꯤꯃꯛ ꯂꯩꯕ ꯕꯤꯖꯤꯅꯦꯁ',
    'A profession on the section 62(4) list':
        'ꯁꯦꯛꯁꯟ 62(4)ꯒꯤ ꯂꯤꯁ꯭ꯠꯇ ꯌꯥꯎꯕ ꯄ꯭ꯔꯣꯐꯦꯁꯟ',
    'Another profession or freelancing':
        'ꯑꯇꯣꯞꯄ ꯄ꯭ꯔꯣꯐꯦꯁꯟ ꯅꯠꯇ꯭ꯔꯒ ꯐ꯭ꯔꯤꯂꯥꯟꯁꯤꯡ',
    'Pick your state':
        'ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯇꯦꯠ ꯈꯅꯕꯤꯌꯨ',
    'Your state or union territory':
        'ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯇꯦꯠ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯅꯤꯌꯟ ꯇꯦꯔꯤꯇꯣꯔꯤ',
    'For the GST limit, which is lower in some states':
        'GSTꯒꯤ ꯉꯝꯈꯩꯒꯤꯗꯃꯛ, ꯃꯁꯤ ꯁ꯭ꯇꯦꯠ ꯈꯔꯗ ꯍꯟꯊꯩ',
    'Receipts for 2026-27':
        '2026-27ꯒꯤ ꯐꯡꯕ ꯁꯦꯜ',
    'Receipts so far':
        'ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯐꯡꯕ ꯁꯦꯜ',
    'Sales or fees since 1 April 2026':
        '1 ꯑꯦꯞꯔꯤꯜ 2026ꯗꯒꯤ ꯌꯣꯟꯕ ꯅꯠꯇ꯭ꯔꯒ ꯐꯤ',
    'Expected for the rest of the year':
        'ꯆꯍꯤꯒꯤ ꯂꯦꯝꯂꯤꯕ ꯃꯇꯝꯗ ꯊꯥꯖꯕ',
    'Up to 31 March 2027':
        '31 ꯃꯥꯔꯆ 2027 ꯐꯥꯎꯕ',
    'Share received in cash (%)':
        'ꯀ꯭ꯌꯥꯁꯇ ꯐꯡꯕ ꯁꯔꯨꯛ (%)',
    'Cash, and cheques or drafts that are not account payee':
        'ꯀ꯭ꯌꯥꯁ, ꯑꯃꯁꯨꯡ ꯑꯀꯥꯎꯟꯠ ꯄꯦꯌꯤ ꯅꯠꯇꯕ ꯆꯦꯛ ꯅꯠꯇ꯭ꯔꯒ ꯗ꯭ꯔꯥꯐꯠꯁꯤꯡ',
    'More than 5% of my payments are in cash':
        'ꯑꯩꯒꯤ ꯄꯦꯃꯦꯟꯇꯀꯤ 5%ꯗꯒꯤ ꯍꯦꯟꯅ ꯀ꯭ꯌꯥꯁꯇ ꯇꯧꯏ',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'ꯑꯗꯨꯗꯤ ꯑꯣꯗꯤꯠꯀꯤ ꯉꯝꯈꯩ ₹10 ꯀ꯭ꯔꯣꯔ ꯅꯠꯇꯦ, ₹1 ꯀ꯭ꯔꯣꯔꯅꯤ',
    'Profit and other income':
        'ꯄ꯭ꯔꯐꯤꯠ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ',
    'Profit you will declare for the year':
        'ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯅꯍꯥꯛꯅ ꯂꯥꯎꯊꯣꯛꯀꯗꯕ ꯄ꯭ꯔꯐꯤꯠ',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'ꯑꯍꯥꯡꯕ: ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠ (6% ꯅꯠꯇ꯭ꯔꯒ 8%, ꯅꯠꯇ꯭ꯔꯒ 50%)',
    'Other income':
        'ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ',
    'Salary after the standard deduction, interest, rent and the rest':
        'ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯒꯤ ꯁꯦꯂꯥꯔꯤ, ꯏꯟꯇꯔꯦꯁꯠ, ꯚꯥꯔꯥ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ',
    'I used the presumptive scheme in any of the last five years':
        'ꯍꯧꯈꯤꯕ ꯆꯍꯤ ꯃꯉꯥꯒꯤ ꯃꯅꯨꯡꯗ ꯆꯍꯤ ꯑꯃꯗ ꯑꯩꯅ ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ ꯁ꯭ꯀꯤꯝ ꯁꯤꯖꯤꯟꯅꯈꯤ',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'ꯍꯧꯖꯤꯛ ꯍꯟꯊꯅ ꯂꯥꯎꯊꯣꯛꯂꯕꯗꯤ ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯑꯣꯗꯤꯠ ꯃꯊꯧ ꯇꯥꯏ (ꯁꯦꯛꯁꯟ 58(7) ꯑꯃꯁꯨꯡ (8))',
    'Do you need a tax audit?':
        'ꯅꯍꯥꯛꯇ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ (tax audit) ꯃꯊꯧ ꯇꯥꯕꯔ?',
    'Do you need books of account?':
        'ꯅꯍꯥꯛꯅ ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯊꯝꯒꯗ꯭ꯔꯥ?',
    'Do you need GST registration?':
        'ꯅꯍꯥꯛꯇ GST ꯔꯦꯖꯤꯁꯇ꯭ꯔꯦꯁꯟ ꯃꯊꯧ ꯇꯥꯕꯔ?',
    'Presumptive tax':
        'ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'ꯅꯍꯥꯛ ꯔꯦꯁꯤꯗꯦꯟꯇ ꯃꯤꯑꯣꯏ ꯅꯠꯇ꯭ꯔꯒ HUF ꯑꯣꯏꯔꯦ, ꯃꯁꯤꯡꯁꯤꯡ ꯑꯁꯤ ꯕꯤꯖꯤꯅꯦꯁ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯔꯣꯐꯦꯁꯟꯒꯤ ꯈꯛꯅꯤ, ꯑꯃꯁꯨꯡ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯒꯤꯅꯤ ꯍꯥꯌꯅ ꯂꯧꯔꯤ꯫',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'ꯆꯍꯤ ꯑꯁꯤꯗ ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯐꯡꯕ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯆꯍꯤꯒꯤ ꯂꯦꯝꯂꯤꯕ ꯃꯇꯝꯗ ꯊꯥꯖꯕ ꯁꯦꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'Within':
        'ꯉꯝꯈꯩꯒꯤ ꯃꯅꯨꯡꯗ',
    'Close: within 10%':
        'ꯅꯛꯅꯔꯦ: 10%ꯒꯤ ꯃꯅꯨꯡꯗ',
    'Crossed already: out of the scheme':
        'ꯍꯧꯈꯔꯒ ꯍꯦꯟꯊꯣꯛꯂꯦ: ꯁ꯭ꯀꯤꯃꯒꯤ ꯃꯄꯥꯟꯗ',
    'Expected to cross: out of the scheme':
        'ꯍꯦꯟꯊꯣꯛꯀꯅꯤ ꯍꯥꯌꯅ ꯊꯥꯖꯩ: ꯁ꯭ꯀꯤꯃꯒꯤ ꯃꯄꯥꯟꯗ',
    'Audit needed':
        'ꯑꯣꯗꯤꯠ ꯃꯊꯧ ꯇꯥꯏ',
    'Audit probably needed':
        'ꯑꯣꯗꯤꯠ ꯃꯊꯧ ꯇꯥꯕ ꯌꯥꯏ',
    'Over, but excused while you declare the presumptive profit':
        'ꯍꯦꯟꯊꯣꯛꯂꯦ, ꯑꯗꯨꯕꯨ ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠ ꯂꯥꯎꯊꯣꯛꯂꯤꯕ ꯐꯥꯎꯕ ꯊꯥꯗꯣꯛꯂꯤ',
    'Always needed for a profession on the section 62(4) list':
        'ꯁꯦꯛꯁꯟ 62(4)ꯒꯤ ꯂꯤꯁ꯭ꯠꯇ ꯌꯥꯎꯕ ꯄ꯭ꯔꯣꯐꯦꯁꯅꯒꯤꯗꯃꯛ ꯃꯇꯝ ꯄꯨꯝꯕꯗ ꯃꯊꯧ ꯇꯥꯏ',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'ꯃꯊꯧ ꯇꯥꯕ ꯌꯥꯏ: ꯑꯦꯛꯇꯅ ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ ꯁ꯭ꯀꯤꯃꯗ ꯃꯌꯦꯛ ꯁꯦꯡꯅ ꯊꯥꯗꯣꯛꯄ ꯄꯤꯗꯦ',
    'Crossed: books from 2027-28':
        'ꯍꯦꯟꯊꯣꯛꯂꯦ: 2027-28ꯗꯒꯤ ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ',
    'Crossed: books probably needed from 2027-28':
        'ꯍꯦꯟꯊꯣꯛꯂꯦ: 2027-28ꯗꯒꯤ ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯃꯊꯧ ꯇꯥꯕ ꯌꯥꯏ',
    'Enter your profit to check':
        'ꯌꯦꯡꯁꯤꯟꯅꯕꯒꯤꯗꯃꯛ ꯅꯍꯥꯛꯀꯤ ꯄ꯭ꯔꯐꯤꯠ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ',
    'Needed: you declare less than the presumptive profit':
        'ꯃꯊꯧ ꯇꯥꯏ: ꯅꯍꯥꯛꯅ ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠꯇꯒꯤ ꯍꯟꯊꯅ ꯂꯥꯎꯊꯣꯛꯂꯤ',
    'Crossed already: register within 30 days':
        'ꯍꯧꯈꯔꯒ ꯍꯦꯟꯊꯣꯛꯂꯦ: ꯅꯨꯃꯤꯠ 30ꯒꯤ ꯃꯅꯨꯡꯗ ꯔꯦꯖꯤꯁꯇꯔ ꯇꯧꯕꯤꯌꯨ',
    'Expected to cross: register within 30 days of crossing':
        'ꯍꯦꯟꯊꯣꯛꯀꯅꯤ ꯍꯥꯌꯅ ꯊꯥꯖꯩ: ꯍꯦꯟꯊꯣꯛꯂꯕ ꯃꯇꯨꯡꯗ ꯅꯨꯃꯤꯠ 30ꯒꯤ ꯃꯅꯨꯡꯗ ꯔꯦꯖꯤꯁꯇꯔ ꯇꯧꯕꯤꯌꯨ',
    'Not open to this work':
        'ꯊꯕꯛ ꯑꯁꯤꯒꯤꯗꯃꯛ ꯐꯡꯗꯦ',
    'Presumptive scheme (section 58)':
        'ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ ꯁ꯭ꯀꯤꯝ (ꯁꯦꯛꯁꯟ 58)',
    'Tax audit (section 63)':
        'ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ (ꯁꯦꯛꯁꯟ 63)',
    'Books of account (section 62)':
        'ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ (ꯁꯦꯛꯁꯟ 62)',
    'Books: turnover (section 62)':
        'ꯂꯥꯏꯔꯤꯛ: ꯇꯔꯅꯣꯚꯔ (ꯁꯦꯛꯁꯟ 62)',
    'Books: income (section 62)':
        'ꯂꯥꯏꯔꯤꯛ: ꯏꯟꯀꯝ (ꯁꯦꯛꯁꯟ 62)',
    'Books this year (section 62(2)(c))':
        'ꯆꯍꯤ ꯑꯁꯤꯗ ꯂꯥꯏꯔꯤꯛ (ꯁꯦꯛꯁꯟ 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST ꯔꯦꯖꯤꯁꯇ꯭ꯔꯦꯁꯟ (CGST ꯑꯦꯛꯇꯀꯤ ꯁꯦꯛꯁꯟ 22)',
    '<em>No</em> limit crossed':
        '<em>ꯀꯔꯤꯒꯨꯝꯕ</em> ꯉꯝꯈꯩ ꯑꯃꯠꯇ ꯍꯦꯟꯊꯣꯛꯂꯃꯗꯦ',
    'Receipts for the year':
        'ꯆꯍꯤꯒꯤ ꯐꯡꯕ ꯁꯦꯜ',
    'Next limit':
        'ꯃꯊꯪꯒꯤ ꯉꯝꯈꯩ',
    'Room left before it':
        'ꯃꯗꯨꯒꯤ ꯃꯃꯥꯡꯗ ꯂꯦꯝꯂꯤꯕ',
    'Limit':
        'ꯉꯝꯈꯩ',
    'Limit amount':
        'ꯉꯝꯈꯩꯒꯤ ꯁꯦꯜ',
    'Room left':
        'ꯂꯦꯝꯂꯤꯕ',
    'Your figure':
        'ꯅꯍꯥꯛꯀꯤ ꯃꯁꯤꯡ',
    'Status':
        'ꯐꯤꯚꯝ',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>ꯃꯑꯣꯡ ꯑꯅꯤꯅ ꯄꯥꯔꯤ꯫</b> ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟꯗꯒꯤ ꯍꯦꯟꯕ ꯏꯟꯀꯝꯒ ꯂꯣꯌꯅꯅ ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠꯇꯒꯤ ꯍꯟꯊꯅ ꯂꯥꯎꯊꯣꯛꯂꯕꯗꯤ, ꯆꯨꯃꯊꯣꯛꯅ ꯄꯥꯔꯕꯗꯤ ꯁꯦꯛꯁꯟ 58(3) ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯥꯏꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯑꯣꯗꯤꯠ ꯃꯊꯧ ꯇꯥꯏ; ꯈꯔꯅ ꯃꯁꯤ ꯍꯧꯈꯤꯕ ꯆꯍꯤ ꯃꯉꯥꯗ ꯁ꯭ꯀꯤꯝ ꯁꯤꯖꯤꯟꯅꯈꯤꯕꯁꯤꯡꯒꯤꯗꯃꯛ ꯈꯛꯅꯤ ꯍꯥꯌꯅ ꯂꯧꯏ꯫ CA ꯑꯃꯗ ꯍꯪꯕꯤꯌꯨ꯫',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯇꯦꯠꯇ GSTꯒꯤ ꯉꯝꯈꯩ ꯍꯟꯊꯩ꯫</b> ꯃꯐꯝ ꯑꯁꯤꯗ ꯍꯟꯊꯕ ꯁꯦꯜ ꯂꯧꯔꯦ; ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯇꯦꯠꯀꯤ GST ꯑꯣꯐꯤꯁꯇꯒꯤ ꯁꯣꯏꯗꯅ ꯈꯉꯕꯤꯌꯨ꯫',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯇꯦꯠ ꯈꯅꯕꯤꯌꯨ꯫</b> ꯁ꯭ꯇꯦꯠ ꯈꯔꯗ GSTꯒꯤ ꯉꯝꯈꯩ ꯍꯟꯊꯩ; ꯃꯗꯨ ꯐꯥꯎꯕ ꯃꯍꯧꯁꯥꯒꯤ ꯉꯝꯈꯩ ꯂꯧꯔꯦ꯫',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'ꯂꯦꯝꯂꯤꯕ = ꯉꯝꯈꯩꯗꯒꯤ ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯃꯁꯤꯡ ꯀꯛꯊꯣꯛꯄ (ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯑꯃꯁꯨꯡ ꯊꯥꯖꯕ ꯐꯡꯕ ꯁꯦꯜ); ꯃꯥꯏꯅꯁ ꯃꯁꯤꯡ ꯍꯥꯌꯕꯁꯤ ꯅꯍꯥꯛꯅ ꯉꯝꯈꯩ ꯍꯦꯟꯊꯣꯛꯂꯦ꯫',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'ꯆꯍꯤ ꯑꯁꯤꯗ ꯂꯥꯏꯔꯤꯛꯀꯤ ꯉꯝꯈꯩ ꯑꯃꯃꯛ ꯍꯦꯟꯊꯣꯛꯂꯕꯗꯤ ꯃꯊꯪꯒꯤ ꯆꯍꯤ ꯍꯨꯝꯅꯤ ꯂꯥꯏꯔꯤꯛ ꯊꯝꯒꯗꯕꯅꯤ (ꯁꯦꯛꯁꯟ 62(2)(a)); ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠꯇꯒꯤ ꯍꯟꯊꯅ ꯂꯥꯎꯊꯣꯛꯂꯕꯗꯤ ꯆꯍꯤ ꯑꯁꯤꯗꯃꯛ (ꯁꯦꯛꯁꯟ 62(2)(c))꯫',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST ꯇꯔꯅꯣꯚꯔꯗ ꯅꯍꯥꯛꯀꯤ PANꯒꯤ ꯃꯈꯥꯗ ꯏꯟꯗꯤꯌꯥ ꯄꯨꯝꯕꯒꯤ ꯁꯞꯂꯥꯏ ꯈꯨꯗꯤꯡꯃꯛ ꯃꯁꯤꯡ ꯊꯤꯏ, ꯊꯥꯗꯣꯛꯄ ꯐꯪꯕ ꯑꯃꯁꯨꯡ ꯑꯦꯛꯁꯄꯣꯔꯠꯁꯨ; ꯈꯔꯗꯤ ꯑꯍꯥꯅꯕ ꯔꯨꯄꯤꯗꯒꯤ ꯔꯦꯖꯤꯁꯇ꯭ꯔꯦꯁꯟ ꯃꯊꯧ ꯇꯥꯏ, ꯈꯨꯗꯝ ꯑꯣꯏꯅ ꯑꯇꯣꯞꯄ ꯁ꯭ꯇꯦꯠꯇ ꯄꯣꯠꯂꯝ ꯌꯣꯟꯕ꯫',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'ꯑꯀꯥꯎꯟꯠ ꯄꯦꯌꯤ ꯅꯠꯇꯕ ꯆꯦꯛ ꯅꯠꯇ꯭ꯔꯒ ꯗ꯭ꯔꯥꯐꯠ ꯀ꯭ꯌꯥꯁ ꯑꯣꯏꯅ ꯂꯧꯏ (ꯁꯦꯛꯁꯟ 58(9) ꯑꯃꯁꯨꯡ 63(5)(b))꯫',
    'So far plus expected':
        'ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯑꯃꯁꯨꯡ ꯊꯥꯖꯕ',
    'Received in cash':
        'ꯀ꯭ꯌꯥꯁꯇ ꯐꯡꯕ',
    'Presumptive profit':
        'ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠ',
    '6% of receipts by bank or UPI, 8% of cash':
        'ꯕ꯭ꯌꯥꯟꯛ ꯅꯠꯇ꯭ꯔꯒ UPIꯒꯤ ꯃꯍꯨꯠꯇ ꯐꯡꯕ ꯁꯦꯜꯒꯤ 6%, ꯀ꯭ꯌꯥꯁꯀꯤ 8%',
    'Profit for the year':
        'ꯆꯍꯤꯒꯤ ꯄ꯭ꯔꯐꯤꯠ',
    'As you entered':
        'ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯈꯤꯕꯒꯨꯝꯅ',
    'Taken as the presumptive profit':
        'ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠ ꯂꯧꯔꯦ',
    'Total income':
        'ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ',
    'Profit plus other income':
        'ꯄ꯭ꯔꯐꯤꯠ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ',
    'Basic exemption':
        'ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ',
    'New regime':
        'ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ',
    'Result':
        'ꯐꯂ',
    'No limit crossed':
        'ꯀꯔꯤꯒꯨꯝꯕ ꯉꯝꯈꯩ ꯑꯃꯠꯇ ꯍꯦꯟꯊꯣꯛꯂꯃꯗꯦ',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3ꯗꯒꯤ $1$2$4 ꯉꯝꯈꯩ ꯍꯦꯟꯊꯣꯛꯂꯦ'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27ꯒꯤ ꯐꯡꯕ ꯁꯦꯜ: $1 (ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ $2 ꯑꯃꯁꯨꯡ ꯊꯥꯖꯕ $3), $4 ꯀ꯭ꯌꯥꯁꯇ꯫'),
    (r"^" + RATE + r" of receipts$",
     'ꯐꯡꯕ ꯁꯦꯜꯒꯤ $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27ꯗ ꯕꯤꯖꯤꯅꯦꯁꯀꯤ ꯉꯝꯈꯩꯁꯤꯡ: $2ꯗꯒꯤ $1 ꯍꯦꯟꯊꯣꯛꯂꯦ꯫'),
]
