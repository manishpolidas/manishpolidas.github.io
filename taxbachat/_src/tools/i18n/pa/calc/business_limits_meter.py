"""Punjabi page pa/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='ਕਾਰੋਬਾਰ ਦੀਆਂ ਹੱਦਾਂ ਦਾ ਮੀਟਰ',
    title=f'ਕਾਰੋਬਾਰ ਦੀਆਂ ਹੱਦਾਂ ਦਾ ਮੀਟਰ: ਆਡਿਟ, ਖਾਤੇ-ਵਹੀ, GST, ਅਨੁਮਾਨਿਤ ਟੈਕਸ, ਪੰਜਾਬੀ ਵਿੱਚ, {Y}' + f" | {C.SITE_NAME}",
    desc='ਹੁਣ ਤੱਕ ਦੀਆਂ ਅਤੇ ਉਮੀਦ ਕੀਤੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਭਰੋ: ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਸਕੀਮ, ਟੈਕਸ ਆਡਿਟ, ਖਾਤੇ-ਵਹੀ ਅਤੇ GST ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਦੀਆਂ ਹੱਦਾਂ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੀ ਗੁੰਜਾਇਸ਼ ਬਾਕੀ ਹੈ।',
    blurb='ਇਸ ਸਾਲ ਤੁਹਾਡੇ ਕਾਰੋਬਾਰ ਨੇ ਕਿਹੜੀਆਂ ਹੱਦਾਂ ਪਾਰ ਕੀਤੀਆਂ, ਅਤੇ ਕਿੰਨੀ ਗੁੰਜਾਇਸ਼ ਬਾਕੀ ਹੈ।',
    h1='ਕਾਰੋਬਾਰ ਦੀਆਂ ਹੱਦਾਂ ਦਾ ਮੀਟਰ',
    lede='ਇਸ ਸਾਲ ਹੁਣ ਤੱਕ ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਅਤੇ ਬਾਕੀ ਸਾਲ ਵਿੱਚ ਉਮੀਦ ਕੀਤੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਭਰੋ। ਵੇਖੋ ਕਿ ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਸਕੀਮ, ਟੈਕਸ ਆਡਿਟ, ਖਾਤੇ-ਵਹੀ ਅਤੇ GST ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਦੀਆਂ ਹੱਦਾਂ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੀ ਗੁੰਜਾਇਸ਼ ਬਾਕੀ ਹੈ, ਅਤੇ ਕਿਹੜੀਆਂ ਹੱਦਾਂ ਤੁਸੀਂ ਪਾਰ ਕਰ ਚੁੱਕੇ ਹੋ।',
    small=f'ਨਿਵਾਸੀ ਵਿਅਕਤੀ ਜਾਂ HUF ਲਈ, ਟੈਕਸ ਸਾਲ {Y}, ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਦੀ ਮੂਲ ਛੋਟ ਨਾਲ। ਅੰਕੜੇ ਸਿਰਫ਼ ਕਾਰੋਬਾਰ ਜਾਂ ਪੇਸ਼ੇ ਦੇ।' + " " + SHORT,
    secs=[('ਹੱਦਾਂ', [
        'ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਸਕੀਮ (ਧਾਰਾ 58): ਟਰਨਓਵਰ ₹2 ਕਰੋੜ ਤੱਕ, ਜਾਂ ₹3 ਕਰੋੜ ਜੇ ਨਕਦ ਪ੍ਰਾਪਤੀਆਂ ਦਾ 5% ਜਾਂ ਘੱਟ ਹੋਵੇ; ਧਾਰਾ 62(4) ਦੀ ਸੂਚੀ ਵਾਲੇ ਪੇਸ਼ੇ ਲਈ ₹50 ਲੱਖ ਜਾਂ ₹75 ਲੱਖ।',
        'ਟੈਕਸ ਆਡਿਟ (ਧਾਰਾ 63): ਟਰਨਓਵਰ ₹1 ਕਰੋੜ ਤੋਂ ਵੱਧ, ਜਾਂ ₹10 ਕਰੋੜ ਜੇ ਨਕਦ ਪ੍ਰਾਪਤੀਆਂ ਅਤੇ ਨਕਦ ਭੁਗਤਾਨ ਦੋਵੇਂ 5% ਜਾਂ ਘੱਟ ਹੋਣ; ਪੇਸ਼ੇ ਵਿੱਚ ₹50 ਲੱਖ ਤੋਂ ਵੱਧ। ਸਕੀਮ ਦੀ ਹੱਦ ਅੰਦਰ ਮੰਨਿਆ ਗਿਆ ਮੁਨਾਫ਼ਾ ਐਲਾਨੋ ਤਾਂ ਆਡਿਟ ਨਹੀਂ।',
        'ਖਾਤੇ-ਵਹੀ (ਧਾਰਾ 62): ਪਿਛਲੇ ਤਿੰਨ ਵਿੱਚੋਂ ਕਿਸੇ ਸਾਲ ਆਮਦਨ ₹2,50,000 ਤੋਂ ਜਾਂ ਟਰਨਓਵਰ ₹25 ਲੱਖ ਤੋਂ ਵੱਧ ਹੋਵੇ; ਧਾਰਾ 62(4) ਦੀ ਸੂਚੀ ਵਾਲੇ ਪੇਸ਼ੇ ਲਈ ਹਮੇਸ਼ਾ।',
        'GST ਰਜਿਸਟ੍ਰੇਸ਼ਨ: ਸਾਮਾਨ ਲਈ ₹40 ਲੱਖ ਤੋਂ, ਸੇਵਾਵਾਂ ਲਈ ₹20 ਲੱਖ ਤੋਂ ਵੱਧ ਟਰਨਓਵਰ, ਕੁਝ ਰਾਜਾਂ ਵਿੱਚ ਘੱਟ। ਪਾਰ ਹੋਣ ਦੇ 30 ਦਿਨਾਂ ਵਿੱਚ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਕਰਵਾਓ।',
    ]), ('ਮੀਟਰ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ', [
        'ਸਾਲ ਦਾ ਤੁਹਾਡਾ ਅੰਕੜਾ = ਹੁਣ ਤੱਕ ਮਿਲੀ ਰਕਮ ਅਤੇ 31 ਮਾਰਚ 2027 ਤੱਕ ਉਮੀਦ ਕੀਤੀ ਰਕਮ; ਬਾਕੀ ਗੁੰਜਾਇਸ਼ ਹਰ ਹੱਦ ਤੱਕ ਦਾ ਫ਼ਾਸਲਾ ਹੈ।',
        "ਮੂਲ ਛੋਟ ਤੋਂ ਵੱਧ ਆਮਦਨ ਨਾਲ ਮੰਨੇ ਗਏ ਮੁਨਾਫ਼ੇ ਤੋਂ ਘੱਟ ਐਲਾਨਣ 'ਤੇ ਇਸੇ ਸਾਲ ਖਾਤੇ-ਵਹੀ ਅਤੇ ਆਡਿਟ ਜ਼ਰੂਰੀ ਹਨ (ਧਾਰਾ 58(3) ਅਤੇ 62(2)(c))।",
        'ਇਹ ਜਾਣਕਾਰੀ ਹੈ, ਸਲਾਹ ਨਹੀਂ। ਨਿਯਮ ਉਹੀ ਹਨ ਜੋ ਟੈਕਸ ਆਡਿਟ, ਖਾਤੇ-ਵਹੀ ਅਤੇ GST ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਚੈਕਰ ਵਿੱਚ ਹਨ।',
    ])])

W = {}

E = {
    'Your business':
        'ਤੁਹਾਡਾ ਕਾਰੋਬਾਰ',
    'Your work':
        'ਤੁਹਾਡਾ ਕੰਮ',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'ਧਾਰਾ 62(4) ਦੀ ਸੂਚੀ: ਕਾਨੂੰਨੀ, ਡਾਕਟਰੀ, ਇੰਜੀਨੀਅਰਿੰਗ, ਆਰਕੀਟੈਕਚਰ, ਅਕਾਊਂਟੈਂਸੀ, ਤਕਨੀਕੀ ਸਲਾਹ, ਇੰਟੀਰੀਅਰ ਡੈਕੋਰੇਸ਼ਨ, ਸੂਚਨਾ ਤਕਨਾਲੋਜੀ (IT), ਕੰਪਨੀ ਸੈਕਟਰੀ',
    'A business selling goods':
        'ਸਾਮਾਨ ਵੇਚਣ ਵਾਲਾ ਕਾਰੋਬਾਰ',
    'A business selling services':
        'ਸੇਵਾਵਾਂ ਦੇਣ ਵਾਲਾ ਕਾਰੋਬਾਰ',
    'A business selling goods and services':
        'ਸਾਮਾਨ ਅਤੇ ਸੇਵਾਵਾਂ, ਦੋਵਾਂ ਵਾਲਾ ਕਾਰੋਬਾਰ',
    'A profession on the section 62(4) list':
        'ਧਾਰਾ 62(4) ਦੀ ਸੂਚੀ ਵਾਲਾ ਪੇਸ਼ਾ',
    'Another profession or freelancing':
        'ਕੋਈ ਹੋਰ ਪੇਸ਼ਾ ਜਾਂ ਫ੍ਰੀਲਾਂਸਿੰਗ',
    'Pick your state':
        'ਆਪਣਾ ਰਾਜ ਚੁਣੋ',
    'Your state or union territory':
        'ਤੁਹਾਡਾ ਰਾਜ ਜਾਂ ਕੇਂਦਰ ਸ਼ਾਸਿਤ ਪ੍ਰਦੇਸ਼',
    'For the GST limit, which is lower in some states':
        'GST ਦੀ ਹੱਦ ਲਈ, ਜੋ ਕੁਝ ਰਾਜਾਂ ਵਿੱਚ ਘੱਟ ਹੈ',
    'Receipts for 2026-27':
        '2026-27 ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ',
    'Receipts so far':
        'ਹੁਣ ਤੱਕ ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ',
    'Sales or fees since 1 April 2026':
        '1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ ਵਿਕਰੀ ਜਾਂ ਫ਼ੀਸ',
    'Expected for the rest of the year':
        'ਬਾਕੀ ਸਾਲ ਵਿੱਚ ਉਮੀਦ',
    'Up to 31 March 2027':
        '31 ਮਾਰਚ 2027 ਤੱਕ',
    'Share received in cash (%)':
        'ਨਕਦ ਮਿਲਿਆ ਹਿੱਸਾ (%)',
    'Cash, and cheques or drafts that are not account payee':
        'ਨਕਦ, ਅਤੇ ਅਜਿਹੇ ਚੈੱਕ ਜਾਂ ਡਰਾਫ਼ਟ ਜੋ ਅਕਾਊਂਟ-ਪੇਯੀ ਨਹੀਂ ਹਨ',
    'More than 5% of my payments are in cash':
        'ਮੇਰੇ 5% ਤੋਂ ਵੱਧ ਭੁਗਤਾਨ ਨਕਦ ਹੁੰਦੇ ਹਨ',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'ਤਦ ਆਡਿਟ ਦੀ ਹੱਦ ₹10 ਕਰੋੜ ਨਹੀਂ, ₹1 ਕਰੋੜ ਹੈ',
    'Profit and other income':
        'ਮੁਨਾਫ਼ਾ ਅਤੇ ਹੋਰ ਆਮਦਨ',
    'Profit you will declare for the year':
        'ਸਾਲ ਦਾ ਮੁਨਾਫ਼ਾ ਜੋ ਤੁਸੀਂ ਐਲਾਨੋਗੇ',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'ਖ਼ਾਲੀ: ਮੰਨਿਆ ਗਿਆ ਮੁਨਾਫ਼ਾ (6% ਜਾਂ 8%, ਜਾਂ 50%)',
    'Other income':
        'ਹੋਰ ਆਮਦਨ',
    'Salary after the standard deduction, interest, rent and the rest':
        'ਸਟੈਂਡਰਡ ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ ਤਨਖਾਹ, ਵਿਆਜ, ਕਿਰਾਇਆ ਆਦਿ',
    'I used the presumptive scheme in any of the last five years':
        'ਪਿਛਲੇ ਪੰਜ ਸਾਲਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਸਾਲ ਮੈਂ ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਸਕੀਮ ਲਈ ਸੀ',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        "ਹੁਣ ਘੱਟ ਐਲਾਨਣ 'ਤੇ ਖਾਤੇ-ਵਹੀ ਅਤੇ ਆਡਿਟ ਜ਼ਰੂਰੀ (ਧਾਰਾ 58(7) ਅਤੇ (8))",
    'Do you need a tax audit?':
        'ਕੀ ਤੁਹਾਨੂੰ ਟੈਕਸ ਆਡਿਟ (tax audit) ਚਾਹੀਦਾ ਹੈ?',
    'Do you need books of account?':
        'ਕੀ ਤੁਹਾਨੂੰ ਖਾਤੇ-ਵਹੀ ਰੱਖਣੇ ਪੈਣਗੇ?',
    'Do you need GST registration?':
        'ਕੀ ਤੁਹਾਨੂੰ GST ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦੀ ਹੈ?',
    'Presumptive tax':
        'ਅਨੁਮਾਨਿਤ ਟੈਕਸ',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'ਮੰਨਿਆ ਗਿਆ ਹੈ ਕਿ ਤੁਸੀਂ ਨਿਵਾਸੀ ਵਿਅਕਤੀ ਜਾਂ HUF ਹੋ, ਅੰਕੜੇ ਸਿਰਫ਼ ਕਾਰੋਬਾਰ ਜਾਂ ਪੇਸ਼ੇ ਦੇ ਹਨ, ਅਤੇ ਮੂਲ ਛੋਟ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਦੀ ਹੈ।',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'ਇਸ ਸਾਲ ਹੁਣ ਤੱਕ ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਅਤੇ ਬਾਕੀ ਸਾਲ ਵਿੱਚ ਉਮੀਦ ਕੀਤੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਭਰੋ।',
    'Within':
        'ਹੱਦ ਦੇ ਅੰਦਰ',
    'Close: within 10%':
        'ਨੇੜੇ: 10% ਦੇ ਅੰਦਰ',
    'Crossed already: out of the scheme':
        'ਪਾਰ ਹੋ ਚੁੱਕੀ: ਸਕੀਮ ਤੋਂ ਬਾਹਰ',
    'Expected to cross: out of the scheme':
        'ਪਾਰ ਹੋਣ ਦੀ ਉਮੀਦ: ਸਕੀਮ ਤੋਂ ਬਾਹਰ',
    'Audit needed':
        'ਆਡਿਟ ਜ਼ਰੂਰੀ',
    'Audit probably needed':
        'ਆਡਿਟ ਸ਼ਾਇਦ ਜ਼ਰੂਰੀ',
    'Over, but excused while you declare the presumptive profit':
        'ਪਾਰ, ਪਰ ਮੰਨਿਆ ਗਿਆ ਮੁਨਾਫ਼ਾ ਐਲਾਨਦੇ ਰਹਿਣ ਤੱਕ ਛੋਟ',
    'Always needed for a profession on the section 62(4) list':
        'ਧਾਰਾ 62(4) ਦੀ ਸੂਚੀ ਵਾਲੇ ਪੇਸ਼ੇ ਲਈ ਹਮੇਸ਼ਾ ਜ਼ਰੂਰੀ',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'ਸ਼ਾਇਦ ਜ਼ਰੂਰੀ: ਐਕਟ ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਸਕੀਮ ਨੂੰ ਸਾਫ਼ ਛੋਟ ਨਹੀਂ ਦਿੰਦਾ',
    'Crossed: books from 2027-28':
        'ਪਾਰ: 2027-28 ਤੋਂ ਖਾਤੇ-ਵਹੀ',
    'Crossed: books probably needed from 2027-28':
        'ਪਾਰ: 2027-28 ਤੋਂ ਖਾਤੇ-ਵਹੀ ਸ਼ਾਇਦ ਜ਼ਰੂਰੀ',
    'Enter your profit to check':
        'ਜਾਂਚਣ ਲਈ ਆਪਣਾ ਮੁਨਾਫ਼ਾ ਭਰੋ',
    'Needed: you declare less than the presumptive profit':
        'ਜ਼ਰੂਰੀ: ਤੁਸੀਂ ਮੰਨੇ ਗਏ ਮੁਨਾਫ਼ੇ ਤੋਂ ਘੱਟ ਐਲਾਨਦੇ ਹੋ',
    'Crossed already: register within 30 days':
        'ਪਾਰ ਹੋ ਚੁੱਕੀ: 30 ਦਿਨਾਂ ਵਿੱਚ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਕਰਵਾਓ',
    'Expected to cross: register within 30 days of crossing':
        'ਪਾਰ ਹੋਣ ਦੀ ਉਮੀਦ: ਪਾਰ ਹੋਣ ਦੇ 30 ਦਿਨਾਂ ਵਿੱਚ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਕਰਵਾਓ',
    'Not open to this work':
        'ਇਸ ਕੰਮ ਲਈ ਉਪਲਬਧ ਨਹੀਂ',
    'Presumptive scheme (section 58)':
        'ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਸਕੀਮ (ਧਾਰਾ 58)',
    'Tax audit (section 63)':
        'ਟੈਕਸ ਆਡਿਟ (ਧਾਰਾ 63)',
    'Books of account (section 62)':
        'ਖਾਤੇ-ਵਹੀ (ਧਾਰਾ 62)',
    'Books: turnover (section 62)':
        'ਖਾਤੇ-ਵਹੀ: ਟਰਨਓਵਰ (ਧਾਰਾ 62)',
    'Books: income (section 62)':
        'ਖਾਤੇ-ਵਹੀ: ਆਮਦਨ (ਧਾਰਾ 62)',
    'Books this year (section 62(2)(c))':
        'ਇਸ ਸਾਲ ਖਾਤੇ-ਵਹੀ (ਧਾਰਾ 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST ਰਜਿਸਟ੍ਰੇਸ਼ਨ (CGST ਐਕਟ ਦੀ ਧਾਰਾ 22)',
    '<em>No</em> limit crossed':
        '<em>ਕੋਈ</em> ਹੱਦ ਪਾਰ ਨਹੀਂ',
    'Receipts for the year':
        'ਸਾਲ ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ',
    'Next limit':
        'ਅਗਲੀ ਹੱਦ',
    'Room left before it':
        'ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਬਾਕੀ ਗੁੰਜਾਇਸ਼',
    'Limit':
        'ਹੱਦ',
    'Limit amount':
        'ਹੱਦ ਦੀ ਰਕਮ',
    'Room left':
        'ਬਾਕੀ ਗੁੰਜਾਇਸ਼',
    'Your figure':
        'ਤੁਹਾਡਾ ਅੰਕੜਾ',
    'Status':
        'ਸਥਿਤੀ',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        "<b>ਦੋ ਤਰ੍ਹਾਂ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ।</b> ਮੂਲ ਛੋਟ ਤੋਂ ਵੱਧ ਆਮਦਨ ਨਾਲ ਮੰਨੇ ਗਏ ਮੁਨਾਫ਼ੇ ਤੋਂ ਘੱਟ ਐਲਾਨਣ 'ਤੇ, ਸਿੱਧਾ ਪੜ੍ਹਨ ਨਾਲ ਧਾਰਾ 58(3) ਵਿੱਚ ਖਾਤੇ-ਵਹੀ ਅਤੇ ਆਡਿਟ ਜ਼ਰੂਰੀ ਹਨ; ਕੁਝ ਲੋਕ ਇਸਨੂੰ ਸਿਰਫ਼ ਉਨ੍ਹਾਂ 'ਤੇ ਲਾਗੂ ਮੰਨਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਨੇ ਪਿਛਲੇ ਪੰਜ ਸਾਲਾਂ ਵਿੱਚ ਸਕੀਮ ਲਈ ਸੀ। ਕਿਸੇ CA ਨੂੰ ਪੁੱਛੋ।",
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>ਤੁਹਾਡੇ ਰਾਜ ਵਿੱਚ GST ਦੀ ਹੱਦ ਘੱਟ ਹੈ।</b> ਇੱਥੇ ਘੱਟ ਰਕਮ ਲਈ ਗਈ ਹੈ; ਆਪਣੇ ਰਾਜ ਦੇ GST ਦਫ਼ਤਰ ਤੋਂ ਪੁਸ਼ਟੀ ਕਰੋ।',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>ਆਪਣਾ ਰਾਜ ਚੁਣੋ।</b> ਕੁਝ ਰਾਜਾਂ ਵਿੱਚ GST ਦੀ ਹੱਦ ਘੱਟ ਹੈ; ਉਦੋਂ ਤੱਕ ਆਮ ਹੱਦ ਲਈ ਗਈ ਹੈ।',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'ਬਾਕੀ ਗੁੰਜਾਇਸ਼ = ਹੱਦ ਘਟਾਓ ਇਸ ਸਾਲ ਦਾ ਅੰਕੜਾ (ਹੁਣ ਤੱਕ ਦੀਆਂ ਅਤੇ ਉਮੀਦ ਕੀਤੀਆਂ ਪ੍ਰਾਪਤੀਆਂ); ਮਾਈਨਸ ਅੰਕੜੇ ਦਾ ਮਤਲਬ ਹੈ ਤੁਸੀਂ ਹੱਦ ਪਾਰ ਕਰ ਚੁੱਕੇ ਹੋ।',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        "ਇਸ ਸਾਲ ਖਾਤੇ-ਵਹੀ ਦੀ ਕੋਈ ਹੱਦ ਪਾਰ ਹੋਵੇ ਤਾਂ ਅਗਲੇ ਤਿੰਨ ਸਾਲ ਖਾਤੇ-ਵਹੀ ਰੱਖਣੇ ਪੈਣਗੇ (ਧਾਰਾ 62(2)(a)); ਮੰਨੇ ਗਏ ਮੁਨਾਫ਼ੇ ਤੋਂ ਘੱਟ ਐਲਾਨਣ 'ਤੇ ਇਸੇ ਸਾਲ (ਧਾਰਾ 62(2)(c))।",
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST ਟਰਨਓਵਰ ਵਿੱਚ ਤੁਹਾਡੇ PAN ਹੇਠ ਪੂਰੇ ਭਾਰਤ ਦੀ ਹਰ ਸਪਲਾਈ ਗਿਣੀ ਜਾਂਦੀ ਹੈ, ਛੋਟ ਵਾਲੀ ਅਤੇ ਨਿਰਯਾਤ ਵੀ; ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ ਪਹਿਲੇ ਰੁਪਏ ਤੋਂ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਜ਼ਰੂਰੀ ਹੈ, ਜਿਵੇਂ ਦੂਜੇ ਰਾਜ ਵਿੱਚ ਸਾਮਾਨ ਵੇਚਣਾ।',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'ਜੋ ਚੈੱਕ ਜਾਂ ਡਰਾਫ਼ਟ ਅਕਾਊਂਟ-ਪੇਯੀ ਨਹੀਂ, ਉਹ ਨਕਦ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ (ਧਾਰਾ 58(9) ਅਤੇ 63(5)(b))।',
    'So far plus expected':
        'ਹੁਣ ਤੱਕ ਦੀਆਂ ਅਤੇ ਉਮੀਦ ਕੀਤੀਆਂ',
    'Received in cash':
        'ਨਕਦ ਮਿਲਿਆ',
    'Presumptive profit':
        'ਮੰਨਿਆ ਗਿਆ ਮੁਨਾਫ਼ਾ',
    '6% of receipts by bank or UPI, 8% of cash':
        'ਬੈਂਕ ਜਾਂ UPI ਨਾਲ ਮਿਲੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਦਾ 6%, ਨਕਦ ਦਾ 8%',
    'Profit for the year':
        'ਸਾਲ ਦਾ ਮੁਨਾਫ਼ਾ',
    'As you entered':
        'ਜਿਵੇਂ ਤੁਸੀਂ ਭਰਿਆ',
    'Taken as the presumptive profit':
        'ਮੰਨਿਆ ਗਿਆ ਮੁਨਾਫ਼ਾ ਲਿਆ',
    'Total income':
        'ਕੁੱਲ ਆਮਦਨ',
    'Profit plus other income':
        'ਮੁਨਾਫ਼ਾ ਅਤੇ ਹੋਰ ਆਮਦਨ',
    'Basic exemption':
        'ਮੂਲ ਛੋਟ',
    'New regime':
        'ਨਵੀਂ ਪ੍ਰਣਾਲੀ',
    'Result':
        'ਨਤੀਜਾ',
    'No limit crossed':
        'ਕੋਈ ਹੱਦ ਪਾਰ ਨਹੀਂ',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 ਵਿੱਚੋਂ $1$2$4 ਹੱਦਾਂ ਪਾਰ'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ: $1 (ਹੁਣ ਤੱਕ $2 ਅਤੇ ਉਮੀਦ $3), $4 ਨਕਦ।'),
    (r"^" + RATE + r" of receipts$",
     'ਪ੍ਰਾਪਤੀਆਂ ਦਾ $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 ਵਿੱਚ ਕਾਰੋਬਾਰ ਦੀਆਂ ਹੱਦਾਂ: $2 ਵਿੱਚੋਂ $1 ਪਾਰ।'),
]
