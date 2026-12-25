"""Kannada page kn/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='ವ್ಯಾಪಾರ ಮಿತಿಗಳ ಮೀಟರ್',
    title=f'ವ್ಯಾಪಾರ ಮಿತಿಗಳ ಮೀಟರ್: ಆಡಿಟ್, ಲೆಕ್ಕಪುಸ್ತಕ, GST, ಅಂದಾಜು ತೆರಿಗೆ, ಕನ್ನಡದಲ್ಲಿ, {Y}' + f" | {C.SITE_NAME}",
    desc='ಇಲ್ಲಿಯವರೆಗಿನ ಮತ್ತು ನಿರೀಕ್ಷಿತ ಸ್ವೀಕೃತಿಗಳನ್ನು ನಮೂದಿಸಿ: ಅಂದಾಜು ತೆರಿಗೆ ಯೋಜನೆ, ತೆರಿಗೆ ಆಡಿಟ್, ಲೆಕ್ಕಪುಸ್ತಕ ಮತ್ತು GST ನೋಂದಣಿ ಮಿತಿಗಳ ಮೊದಲು ಎಷ್ಟು ಅವಕಾಶ ಉಳಿದಿದೆ.',
    blurb='ಈ ವರ್ಷ ನಿಮ್ಮ ವ್ಯಾಪಾರ ಯಾವ ಮಿತಿಗಳನ್ನು ದಾಟಿದೆ, ಮತ್ತು ಎಷ್ಟು ಅವಕಾಶ ಉಳಿದಿದೆ.',
    h1='ವ್ಯಾಪಾರ ಮಿತಿಗಳ ಮೀಟರ್',
    lede='ಈ ವರ್ಷ ಇಲ್ಲಿಯವರೆಗಿನ ಸ್ವೀಕೃತಿಗಳು ಮತ್ತು ವರ್ಷದ ಉಳಿದ ಅವಧಿಯಲ್ಲಿ ನಿರೀಕ್ಷಿತ ಸ್ವೀಕೃತಿಗಳನ್ನು ನಮೂದಿಸಿ. ಅಂದಾಜು ತೆರಿಗೆ ಯೋಜನೆ, ತೆರಿಗೆ ಆಡಿಟ್, ಲೆಕ್ಕಪುಸ್ತಕ ಮತ್ತು GST ನೋಂದಣಿ ಮಿತಿಗಳ ಮೊದಲು ಎಷ್ಟು ಅವಕಾಶ ಉಳಿದಿದೆ, ಮತ್ತು ಯಾವ ಮಿತಿಗಳನ್ನು ಈಗಾಗಲೇ ದಾಟಿದ್ದೀರಿ ಎಂದು ನೋಡಿ.',
    small=f'ನಿವಾಸಿ ವ್ಯಕ್ತಿ ಅಥವಾ HUFಗಾಗಿ, ತೆರಿಗೆ ವರ್ಷ {Y}, ಹೊಸ ಪದ್ಧತಿಯ ಮೂಲ ವಿನಾಯಿತಿಯೊಂದಿಗೆ. ಅಂಕಿಗಳು ವ್ಯಾಪಾರ ಅಥವಾ ವೃತ್ತಿಯದ್ದು ಮಾತ್ರ.' + " " + SHORT,
    secs=[('ಮಿತಿಗಳು', [
        'ಅಂದಾಜು ತೆರಿಗೆ ಯೋಜನೆ (ಸೆಕ್ಷನ್ 58): ವಹಿವಾಟು ₹2 ಕೋಟಿವರೆಗೆ, ಅಥವಾ ನಗದು ಸ್ವೀಕೃತಿಗಳ 5% ಅಥವಾ ಕಡಿಮೆ ಇದ್ದರೆ ₹3 ಕೋಟಿ; ಸೆಕ್ಷನ್ 62(4)ರ ಪಟ್ಟಿಯ ವೃತ್ತಿಗೆ ₹50 ಲಕ್ಷ ಅಥವಾ ₹75 ಲಕ್ಷ.',
        'ತೆರಿಗೆ ಆಡಿಟ್ (ಸೆಕ್ಷನ್ 63): ವಹಿವಾಟು ₹1 ಕೋಟಿಗಿಂತ ಹೆಚ್ಚು, ಅಥವಾ ನಗದು ಸ್ವೀಕೃತಿ ಮತ್ತು ನಗದು ಪಾವತಿ ಎರಡೂ 5% ಅಥವಾ ಕಡಿಮೆ ಇದ್ದರೆ ₹10 ಕೋಟಿ; ವೃತ್ತಿಯಲ್ಲಿ ₹50 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚು. ಯೋಜನೆಯ ಮಿತಿಯೊಳಗೆ ಪರಿಗಣಿಸಿದ ಲಾಭ ಘೋಷಿಸಿದರೆ ಆಡಿಟ್ ಇಲ್ಲ.',
        'ಲೆಕ್ಕಪುಸ್ತಕ (ಸೆಕ್ಷನ್ 62): ಹಿಂದಿನ ಮೂರು ವರ್ಷಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ವರ್ಷ ಆದಾಯ ₹2,50,000 ಅಥವಾ ವಹಿವಾಟು ₹25 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚಿದ್ದರೆ; ಸೆಕ್ಷನ್ 62(4)ರ ಪಟ್ಟಿಯ ವೃತ್ತಿಗೆ ಯಾವಾಗಲೂ.',
        'GST ನೋಂದಣಿ: ಸರಕಿಗೆ ₹40 ಲಕ್ಷ, ಸೇವೆಗೆ ₹20 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚು ವಹಿವಾಟು, ಕೆಲವು ರಾಜ್ಯಗಳಲ್ಲಿ ಕಡಿಮೆ. ದಾಟಿದ 30 ದಿನಗಳಲ್ಲಿ ನೋಂದಾಯಿಸಿ.',
    ]), ('ಮೀಟರ್ ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ', [
        'ವರ್ಷದ ನಿಮ್ಮ ಅಂಕಿ = ಇಲ್ಲಿಯವರೆಗೆ ಬಂದ ಮೊತ್ತ ಮತ್ತು 31 ಮಾರ್ಚ್ 2027ರವರೆಗೆ ನಿರೀಕ್ಷಿತ ಮೊತ್ತ; ಉಳಿದ ಅವಕಾಶ ಎಂದರೆ ಪ್ರತಿ ಮಿತಿಯವರೆಗಿನ ಅಂತರ.',
        'ಮೂಲ ವಿನಾಯಿತಿಗಿಂತ ಹೆಚ್ಚಿನ ಆದಾಯದೊಂದಿಗೆ ಪರಿಗಣಿಸಿದ ಲಾಭಕ್ಕಿಂತ ಕಡಿಮೆ ಘೋಷಿಸಿದರೆ ಇದೇ ವರ್ಷ ಲೆಕ್ಕಪುಸ್ತಕ ಮತ್ತು ಆಡಿಟ್ ಬೇಕು (ಸೆಕ್ಷನ್ 58(3) ಮತ್ತು 62(2)(c)).',
        'ಇದು ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ. ನಿಯಮಗಳು ತೆರಿಗೆ ಆಡಿಟ್, ಲೆಕ್ಕಪುಸ್ತಕ ಮತ್ತು GST ನೋಂದಣಿ ಪರಿಶೀಲಕಗಳಲ್ಲಿರುವಂತೆಯೇ.',
    ])])

W = {}

E = {
    'Your business':
        'ನಿಮ್ಮ ವ್ಯಾಪಾರ',
    'Your work':
        'ನಿಮ್ಮ ಕೆಲಸ',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'ಸೆಕ್ಷನ್ 62(4)ರ ಪಟ್ಟಿ: ಕಾನೂನು, ವೈದ್ಯಕೀಯ, ಎಂಜಿನಿಯರಿಂಗ್, ವಾಸ್ತುಶಿಲ್ಪ, ಅಕೌಂಟೆನ್ಸಿ, ತಾಂತ್ರಿಕ ಸಲಹೆ, ಒಳಾಂಗಣ ಅಲಂಕಾರ, ಮಾಹಿತಿ ತಂತ್ರಜ್ಞಾನ (IT), ಕಂಪನಿ ಸೆಕ್ರೆಟರಿ',
    'A business selling goods':
        'ಸರಕು ಮಾರುವ ವ್ಯಾಪಾರ',
    'A business selling services':
        'ಸೇವೆ ನೀಡುವ ವ್ಯಾಪಾರ',
    'A business selling goods and services':
        'ಸರಕು ಮತ್ತು ಸೇವೆ, ಎರಡೂ ಇರುವ ವ್ಯಾಪಾರ',
    'A profession on the section 62(4) list':
        'ಸೆಕ್ಷನ್ 62(4)ರ ಪಟ್ಟಿಯಲ್ಲಿರುವ ವೃತ್ತಿ',
    'Another profession or freelancing':
        'ಬೇರೆ ವೃತ್ತಿ ಅಥವಾ ಫ್ರೀಲಾನ್ಸಿಂಗ್',
    'Pick your state':
        'ನಿಮ್ಮ ರಾಜ್ಯ ಆಯ್ಕೆಮಾಡಿ',
    'Your state or union territory':
        'ನಿಮ್ಮ ರಾಜ್ಯ ಅಥವಾ ಕೇಂದ್ರಾಡಳಿತ ಪ್ರದೇಶ',
    'For the GST limit, which is lower in some states':
        'GST ಮಿತಿಗಾಗಿ; ಇದು ಕೆಲವು ರಾಜ್ಯಗಳಲ್ಲಿ ಕಡಿಮೆ',
    'Receipts for 2026-27':
        '2026-27ರ ಸ್ವೀಕೃತಿಗಳು',
    'Receipts so far':
        'ಇಲ್ಲಿಯವರೆಗಿನ ಸ್ವೀಕೃತಿಗಳು',
    'Sales or fees since 1 April 2026':
        '1 ಏಪ್ರಿಲ್ 2026ರಿಂದ ಮಾರಾಟ ಅಥವಾ ಶುಲ್ಕ',
    'Expected for the rest of the year':
        'ವರ್ಷದ ಉಳಿದ ಅವಧಿಯಲ್ಲಿ ನಿರೀಕ್ಷಿತ',
    'Up to 31 March 2027':
        '31 ಮಾರ್ಚ್ 2027ರವರೆಗೆ',
    'Share received in cash (%)':
        'ನಗದಾಗಿ ಬಂದ ಪಾಲು (%)',
    'Cash, and cheques or drafts that are not account payee':
        'ನಗದು, ಮತ್ತು ಅಕೌಂಟ್-ಪೇಯೀ ಅಲ್ಲದ ಚೆಕ್ ಅಥವಾ ಡ್ರಾಫ್ಟ್\u200cಗಳು',
    'More than 5% of my payments are in cash':
        'ನನ್ನ ಪಾವತಿಗಳಲ್ಲಿ 5%ಕ್ಕಿಂತ ಹೆಚ್ಚು ನಗದಿನಲ್ಲಿ ಆಗುತ್ತವೆ',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'ಆಗ ಆಡಿಟ್ ಮಿತಿ ₹10 ಕೋಟಿ ಅಲ್ಲ, ₹1 ಕೋಟಿ',
    'Profit and other income':
        'ಲಾಭ ಮತ್ತು ಇತರ ಆದಾಯ',
    'Profit you will declare for the year':
        'ವರ್ಷಕ್ಕೆ ನೀವು ಘೋಷಿಸುವ ಲಾಭ',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'ಖಾಲಿ: ಪರಿಗಣಿಸಿದ ಲಾಭ (6% ಅಥವಾ 8%, ಅಥವಾ 50%)',
    'Other income':
        'ಇತರ ಆದಾಯ',
    'Salary after the standard deduction, interest, rent and the rest':
        'ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್ ನಂತರದ ಸಂಬಳ, ಬಡ್ಡಿ, ಬಾಡಿಗೆ ಇತ್ಯಾದಿ',
    'I used the presumptive scheme in any of the last five years':
        'ಕಳೆದ ಐದು ವರ್ಷಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ವರ್ಷ ನಾನು ಅಂದಾಜು ತೆರಿಗೆ ಯೋಜನೆ ಬಳಸಿದ್ದೆ',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'ಈಗ ಕಡಿಮೆ ಘೋಷಿಸಿದರೆ ಲೆಕ್ಕಪುಸ್ತಕ ಮತ್ತು ಆಡಿಟ್ ಬೇಕು (ಸೆಕ್ಷನ್ 58(7) ಮತ್ತು (8))',
    'Do you need a tax audit?':
        'ನಿಮಗೆ ತೆರಿಗೆ ಆಡಿಟ್ ಬೇಕೇ?',
    'Do you need books of account?':
        'ನೀವು ಲೆಕ್ಕಪುಸ್ತಕ ಇಡಬೇಕೇ?',
    'Do you need GST registration?':
        'ನಿಮಗೆ GST ನೋಂದಣಿ ಬೇಕೇ?',
    'Presumptive tax':
        'ಅಂದಾಜು ತೆರಿಗೆ',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'ನೀವು ನಿವಾಸಿ ವ್ಯಕ್ತಿ ಅಥವಾ HUF, ಅಂಕಿಗಳು ವ್ಯಾಪಾರ ಅಥವಾ ವೃತ್ತಿಯದ್ದು ಮಾತ್ರ, ಮತ್ತು ಮೂಲ ವಿನಾಯಿತಿ ಹೊಸ ಪದ್ಧತಿಯದ್ದು ಎಂದು ಪರಿಗಣಿಸಲಾಗಿದೆ.',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'ಈ ವರ್ಷ ಇಲ್ಲಿಯವರೆಗಿನ ಸ್ವೀಕೃತಿಗಳು ಮತ್ತು ವರ್ಷದ ಉಳಿದ ಅವಧಿಯಲ್ಲಿ ನಿರೀಕ್ಷಿತ ಸ್ವೀಕೃತಿಗಳನ್ನು ನಮೂದಿಸಿ.',
    'Within':
        'ಮಿತಿಯೊಳಗೆ',
    'Close: within 10%':
        'ಹತ್ತಿರ: 10%ರೊಳಗೆ',
    'Crossed already: out of the scheme':
        'ಈಗಾಗಲೇ ದಾಟಿದೆ: ಯೋಜನೆಯಿಂದ ಹೊರಗೆ',
    'Expected to cross: out of the scheme':
        'ದಾಟುವ ಸಾಧ್ಯತೆ: ಯೋಜನೆಯಿಂದ ಹೊರಗೆ',
    'Audit needed':
        'ಆಡಿಟ್ ಬೇಕು',
    'Audit probably needed':
        'ಆಡಿಟ್ ಬಹುಶಃ ಬೇಕು',
    'Over, but excused while you declare the presumptive profit':
        'ದಾಟಿದೆ, ಆದರೆ ಪರಿಗಣಿಸಿದ ಲಾಭ ಘೋಷಿಸುವವರೆಗೆ ವಿನಾಯಿತಿ',
    'Always needed for a profession on the section 62(4) list':
        'ಸೆಕ್ಷನ್ 62(4)ರ ಪಟ್ಟಿಯ ವೃತ್ತಿಗೆ ಯಾವಾಗಲೂ ಬೇಕು',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'ಬಹುಶಃ ಬೇಕು: ಕಾಯ್ದೆ ಅಂದಾಜು ತೆರಿಗೆ ಯೋಜನೆಗೆ ಸ್ಪಷ್ಟ ವಿನಾಯಿತಿ ನೀಡುವುದಿಲ್ಲ',
    'Crossed: books from 2027-28':
        'ದಾಟಿದೆ: 2027-28ರಿಂದ ಲೆಕ್ಕಪುಸ್ತಕ',
    'Crossed: books probably needed from 2027-28':
        'ದಾಟಿದೆ: 2027-28ರಿಂದ ಲೆಕ್ಕಪುಸ್ತಕ ಬಹುಶಃ ಬೇಕು',
    'Enter your profit to check':
        'ಪರಿಶೀಲಿಸಲು ನಿಮ್ಮ ಲಾಭ ನಮೂದಿಸಿ',
    'Needed: you declare less than the presumptive profit':
        'ಬೇಕು: ನೀವು ಪರಿಗಣಿಸಿದ ಲಾಭಕ್ಕಿಂತ ಕಡಿಮೆ ಘೋಷಿಸುತ್ತೀರಿ',
    'Crossed already: register within 30 days':
        'ಈಗಾಗಲೇ ದಾಟಿದೆ: 30 ದಿನಗಳಲ್ಲಿ ನೋಂದಾಯಿಸಿ',
    'Expected to cross: register within 30 days of crossing':
        'ದಾಟುವ ಸಾಧ್ಯತೆ: ದಾಟಿದ 30 ದಿನಗಳಲ್ಲಿ ನೋಂದಾಯಿಸಿ',
    'Not open to this work':
        'ಈ ಕೆಲಸಕ್ಕೆ ಲಭ್ಯವಿಲ್ಲ',
    'Presumptive scheme (section 58)':
        'ಅಂದಾಜು ತೆರಿಗೆ ಯೋಜನೆ (ಸೆಕ್ಷನ್ 58)',
    'Tax audit (section 63)':
        'ತೆರಿಗೆ ಆಡಿಟ್ (ಸೆಕ್ಷನ್ 63)',
    'Books of account (section 62)':
        'ಲೆಕ್ಕಪುಸ್ತಕ (ಸೆಕ್ಷನ್ 62)',
    'Books: turnover (section 62)':
        'ಲೆಕ್ಕಪುಸ್ತಕ: ವಹಿವಾಟು (ಸೆಕ್ಷನ್ 62)',
    'Books: income (section 62)':
        'ಲೆಕ್ಕಪುಸ್ತಕ: ಆದಾಯ (ಸೆಕ್ಷನ್ 62)',
    'Books this year (section 62(2)(c))':
        'ಈ ವರ್ಷ ಲೆಕ್ಕಪುಸ್ತಕ (ಸೆಕ್ಷನ್ 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST ನೋಂದಣಿ (CGST ಕಾಯ್ದೆ ಸೆಕ್ಷನ್ 22)',
    '<em>No</em> limit crossed':
        '<em>ಯಾವುದೇ</em> ಮಿತಿ ದಾಟಿಲ್ಲ',
    'Receipts for the year':
        'ವರ್ಷದ ಸ್ವೀಕೃತಿಗಳು',
    'Next limit':
        'ಮುಂದಿನ ಮಿತಿ',
    'Room left before it':
        'ಅದಕ್ಕೂ ಮೊದಲು ಉಳಿದ ಅವಕಾಶ',
    'Limit':
        'ಮಿತಿ',
    'Limit amount':
        'ಮಿತಿಯ ಮೊತ್ತ',
    'Room left':
        'ಉಳಿದ ಅವಕಾಶ',
    'Your figure':
        'ನಿಮ್ಮ ಅಂಕಿ',
    'Status':
        'ಸ್ಥಿತಿ',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>ಎರಡು ರೀತಿಯಲ್ಲಿ ಓದಲಾಗುತ್ತದೆ.</b> ಮೂಲ ವಿನಾಯಿತಿಗಿಂತ ಹೆಚ್ಚಿನ ಆದಾಯದೊಂದಿಗೆ ಪರಿಗಣಿಸಿದ ಲಾಭಕ್ಕಿಂತ ಕಡಿಮೆ ಘೋಷಿಸಿದರೆ, ನೇರವಾಗಿ ಓದಿದರೆ ಸೆಕ್ಷನ್ 58(3) ಪ್ರಕಾರ ಲೆಕ್ಕಪುಸ್ತಕ ಮತ್ತು ಆಡಿಟ್ ಬೇಕು; ಕಳೆದ ಐದು ವರ್ಷಗಳಲ್ಲಿ ಯೋಜನೆ ಬಳಸಿದವರಿಗೆ ಮಾತ್ರ ಎಂದು ಕೆಲವರು ಓದುತ್ತಾರೆ. CA ಅವರನ್ನು ಕೇಳಿ.',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>ನಿಮ್ಮ ರಾಜ್ಯದಲ್ಲಿ GST ಮಿತಿ ಕಡಿಮೆ.</b> ಇಲ್ಲಿ ಕಡಿಮೆ ಮೊತ್ತ ತೆಗೆದುಕೊಳ್ಳಲಾಗಿದೆ; ನಿಮ್ಮ ರಾಜ್ಯದ GST ಕಚೇರಿಯಲ್ಲಿ ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>ನಿಮ್ಮ ರಾಜ್ಯ ಆಯ್ಕೆಮಾಡಿ.</b> ಕೆಲವು ರಾಜ್ಯಗಳಲ್ಲಿ GST ಮಿತಿ ಕಡಿಮೆ; ಅಲ್ಲಿಯವರೆಗೆ ಸಾಮಾನ್ಯ ಮಿತಿ ತೆಗೆದುಕೊಳ್ಳಲಾಗಿದೆ.',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'ಉಳಿದ ಅವಕಾಶ = ಮಿತಿ ಕಳೆ ಈ ವರ್ಷದ ಅಂಕಿ (ಇಲ್ಲಿಯವರೆಗಿನ ಮತ್ತು ನಿರೀಕ್ಷಿತ ಸ್ವೀಕೃತಿಗಳು); ಮೈನಸ್ ಅಂಕಿ ಎಂದರೆ ನೀವು ಮಿತಿ ದಾಟಿದ್ದೀರಿ.',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'ಈ ವರ್ಷ ಲೆಕ್ಕಪುಸ್ತಕದ ಯಾವುದೇ ಮಿತಿ ದಾಟಿದರೆ ಮುಂದಿನ ಮೂರು ವರ್ಷ ಲೆಕ್ಕಪುಸ್ತಕ ಇಡಬೇಕು (ಸೆಕ್ಷನ್ 62(2)(a)); ಪರಿಗಣಿಸಿದ ಲಾಭಕ್ಕಿಂತ ಕಡಿಮೆ ಘೋಷಿಸಿದರೆ ಇದೇ ವರ್ಷ (ಸೆಕ್ಷನ್ 62(2)(c)).',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST ವಹಿವಾಟಿನಲ್ಲಿ ನಿಮ್ಮ PAN ಅಡಿಯಲ್ಲಿ ಭಾರತದಾದ್ಯಂತದ ಪ್ರತಿಯೊಂದು ಪೂರೈಕೆ ಎಣಿಕೆಯಾಗುತ್ತದೆ, ವಿನಾಯಿತಿ ಇರುವವು ಮತ್ತು ರಫ್ತು ಕೂಡ; ಕೆಲವು ಸಂದರ್ಭಗಳಲ್ಲಿ ಮೊದಲ ರೂಪಾಯಿಯಿಂದಲೇ ನೋಂದಣಿ ಬೇಕು, ಉದಾ. ಬೇರೆ ರಾಜ್ಯಕ್ಕೆ ಸರಕು ಮಾರುವುದು.',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'ಅಕೌಂಟ್-ಪೇಯೀ ಅಲ್ಲದ ಚೆಕ್ ಅಥವಾ ಡ್ರಾಫ್ಟ್ ನಗದು ಎಂದು ಎಣಿಕೆಯಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 58(9) ಮತ್ತು 63(5)(b)).',
    'So far plus expected':
        'ಇಲ್ಲಿಯವರೆಗಿನ ಮತ್ತು ನಿರೀಕ್ಷಿತ',
    'Received in cash':
        'ನಗದಾಗಿ ಬಂದದ್ದು',
    'Presumptive profit':
        'ಪರಿಗಣಿಸಿದ ಲಾಭ',
    '6% of receipts by bank or UPI, 8% of cash':
        'ಬ್ಯಾಂಕ್ ಅಥವಾ UPI ಮೂಲಕ ಬಂದ ಸ್ವೀಕೃತಿಗಳ 6%, ನಗದಿನ 8%',
    'Profit for the year':
        'ವರ್ಷದ ಲಾಭ',
    'As you entered':
        'ನೀವು ನಮೂದಿಸಿದಂತೆ',
    'Taken as the presumptive profit':
        'ಪರಿಗಣಿಸಿದ ಲಾಭ ತೆಗೆದುಕೊಳ್ಳಲಾಗಿದೆ',
    'Total income':
        'ಒಟ್ಟು ಆದಾಯ',
    'Profit plus other income':
        'ಲಾಭ ಮತ್ತು ಇತರ ಆದಾಯ',
    'Basic exemption':
        'ಮೂಲ ವಿನಾಯಿತಿ',
    'New regime':
        'ಹೊಸ ಪದ್ಧತಿ',
    'Result':
        'ಫಲಿತಾಂಶ',
    'No limit crossed':
        'ಯಾವುದೇ ಮಿತಿ ದಾಟಿಲ್ಲ',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3ರಲ್ಲಿ $1$2$4 ಮಿತಿಗಳು ದಾಟಿವೆ'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27ರ ಸ್ವೀಕೃತಿಗಳು: $1 (ಇಲ್ಲಿಯವರೆಗೆ $2 ಮತ್ತು ನಿರೀಕ್ಷಿತ $3), $4 ನಗದಿನಲ್ಲಿ.'),
    (r"^" + RATE + r" of receipts$",
     'ಸ್ವೀಕೃತಿಗಳ $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27ರಲ್ಲಿ ವ್ಯಾಪಾರದ ಮಿತಿಗಳು: $2ರಲ್ಲಿ $1 ದಾಟಿವೆ.'),
]
