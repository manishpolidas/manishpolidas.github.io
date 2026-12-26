"""pa page pa/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ਜਾਇਦਾਦ ਖ਼ਰੀਦਦਾਰ ਦੀ ਟੈਕਸ ਚੈੱਕਲਿਸਟ',
    title='ਘਰ ਖ਼ਰੀਦਣ ਵੇਲੇ ਟੈਕਸ ਚੈੱਕਲਿਸਟ: TDS, ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਅਤੇ ਨਕਦੀ' + " | " + C.SITE_NAME,
    desc='ਘਰ, ਫ਼ਲੈਟ ਜਾਂ ਪਲਾਟ ਖ਼ਰੀਦ ਰਹੇ ਹੋ? ਕੱਟਣ ਵਾਲਾ TDS ਅਤੇ ਜਮ੍ਹਾਂ ਕਰਨ ਦੀ ਤਾਰੀਖ਼, ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਦਾ ਫ਼ਰਕ, ਨਕਦੀ ਦੀ ਹੱਦ ਅਤੇ NRI ਵੇਚਣ ਵਾਲੇ ਦਾ ਨਿਯਮ।',
    blurb='ਘਰ ਜਾਂ ਪਲਾਟ ਖ਼ਰੀਦ ਰਹੇ ਹੋ: ਕੱਟਣ ਵਾਲਾ TDS ਅਤੇ ਜਮ੍ਹਾਂ ਕਰਨ ਦੀ ਤਾਰੀਖ਼, ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਦਾ ਫ਼ਰਕ, ਨਕਦੀ ਦੀ ਹੱਦ ਅਤੇ NRI ਵੇਚਣ ਵਾਲੇ ਦਾ ਨਿਯਮ।',
    h1='ਜਾਇਦਾਦ ਖ਼ਰੀਦਦਾਰ ਦੀ ਟੈਕਸ ਚੈੱਕਲਿਸਟ',
    lede='ਘਰ, ਫ਼ਲੈਟ ਜਾਂ ਪਲਾਟ ਖ਼ਰੀਦ ਰਹੇ ਹੋ? ਕੀਮਤ, ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਅਤੇ ਭੁਗਤਾਨ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ। ਕਿੰਨਾ TDS ਕੱਟਣਾ ਹੈ ਅਤੇ ਕਦੋਂ ਤੱਕ ਜਮ੍ਹਾਂ ਕਰਨਾ ਹੈ, ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਦਾ ਫ਼ਰਕ ਤੁਹਾਡੀ ਆਮਦਨ ਹੈ ਜਾਂ ਨਹੀਂ, ਨਕਦੀ ਚੱਲ ਸਕਦੀ ਹੈ ਜਾਂ ਨਹੀਂ, ਅਤੇ ਵੇਚਣ ਵਾਲਾ ਗ਼ੈਰ-ਨਿਵਾਸੀ ਹੋਵੇ ਤਾਂ ਕੀ ਬਦਲਦਾ ਹੈ, ਦਿਖੇਗਾ।',
    small='1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ ਕਿਸੇ ਹੋਰ ਵਿਅਕਤੀ ਤੋਂ ਜ਼ਮੀਨ ਜਾਂ ਇਮਾਰਤ (ਖੇਤੀ ਵਾਲੀ ਜ਼ਮੀਨ ਨਹੀਂ) ਖ਼ਰੀਦਣ ਵਾਲੇ ਵਿਅਕਤੀ ਲਈ। TDS, ਫ਼ਰਕ ਅਤੇ ਨਕਦੀ ਦਾ ਨਿਯਮ ਇਸ ਸਾਈਟ ਦੇ ਜਾਇਦਾਦ TDS, NRI ਜਾਇਦਾਦ TDS, ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਫ਼ਰਕ ਅਤੇ ਨਕਦੀ ਨਿਯਮ ਕੈਲਕੁਲੇਟਰਾਂ ਨਾਲ ਕੱਢੇ ਜਾਂਦੇ ਹਨ।' + ' ' + SHORT,
    secs=[
        ('ਚੈੱਕਲਿਸਟ ਕਿਵੇਂ ਬਣਦੀ ਹੈ', [
            'ਪਹਿਲਾਂ ਵੇਚਣ ਵਾਲੇ ਦਾ PAN ਲਓ। PAN ਨਾ ਹੋਵੇ ਤਾਂ TDS ਘੱਟੋ-ਘੱਟ 20% (ਧਾਰਾ 397(2))। ਨਿਵਾਸੀ ਵੇਚਣ ਵਾਲਾ: ਕੀਮਤ ਜਾਂ ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਵਿੱਚੋਂ ਜੋ ਵੱਧ ਹੋਵੇ ਉਸ ਦਾ 1%, ਜਦੋਂ ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ₹50 ਲੱਖ ਜਾਂ ਵੱਧ ਹੋਵੇ (ਧਾਰਾ 393(1), ਸਾਰਣੀ ਲੜੀ 3(i), ਪੁਰਾਣੀ 194-IA; Note 3, ਵਿੱਤ ਐਕਟ, 2026 ਅਨੁਸਾਰ ਬਦਲਿਆ)।',
            'ਕਟੌਤੀ ਵਾਲਾ ਮਹੀਨਾ ਖ਼ਤਮ ਹੋਣ ਤੋਂ ਤੀਹ ਦਿਨਾਂ ਵਿੱਚ ਈ-ਫ਼ਾਈਲਿੰਗ ਪੋਰਟਲ ’ਤੇ Form 141 ਨਾਲ TDS ਜਮ੍ਹਾਂ ਕਰੋ (ਨਿਯਮ 218(3)), ਅਤੇ ਉਸ ਤੋਂ ਪੰਦਰਾਂ ਦਿਨਾਂ ਵਿੱਚ ਵੇਚਣ ਵਾਲੇ ਨੂੰ Form 132 ਦਿਓ। TAN ਦੀ ਲੋੜ ਨਹੀਂ। ਗ਼ੈਰ-ਨਿਵਾਸੀ ਵੇਚਣ ਵਾਲਾ: ਪੂਰੀ ਕੀਮਤ ’ਤੇ ਪੂੰਜੀ ਲਾਭ ਦੀ ਦਰ, ਸਰਚਾਰਜ ਅਤੇ ਸੈੱਸ ਸਮੇਤ, ₹50 ਲੱਖ ਦੀ ਕੋਈ ਹੱਦ ਨਹੀਂ (ਧਾਰਾ 393(2), ਪੁਰਾਣੀ 195)।',
        ]),
        ('ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਦਾ ਫ਼ਰਕ ਅਤੇ ਨਕਦੀ', [
            'ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਕੀਮਤ ਤੋਂ, ₹50,000 ਅਤੇ ਕੀਮਤ ਦੇ 10% ਵਿੱਚੋਂ ਜੋ ਵੱਧ ਹੋਵੇ ਉਸ ਤੋਂ ਵੀ ਵੱਧ ਹੋਵੇ, ਤਾਂ ਸਾਰਾ ਫ਼ਰਕ ਤੁਹਾਡੀ ਹੋਰ ਸਰੋਤਾਂ ਤੋਂ ਆਮਦਨ ਹੈ (ਧਾਰਾ 92(2)(m), ਪੁਰਾਣੀ 56(2)(x))। ਰਿਸ਼ਤੇਦਾਰ ਤੋਂ ਖ਼ਰੀਦ ’ਤੇ ਇਹ ਨਿਯਮ ਲਾਗੂ ਨਹੀਂ।',
            'ਵੇਚਣ ਵਾਲਾ ਜਾਇਦਾਦ ਲਈ ₹20,000 ਜਾਂ ਵੱਧ ਨਕਦ ਨਹੀਂ ਲੈ ਸਕਦਾ, ਪੇਸ਼ਗੀ ਵੀ (ਧਾਰਾ 185; ਧਾਰਾ 189(c) ਵਿੱਚ “specified sum”), ਨਹੀਂ ਤਾਂ ਉਸ ’ਤੇ ਓਨਾ ਹੀ ਜੁਰਮਾਨਾ ਲੱਗ ਸਕਦਾ ਹੈ (ਧਾਰਾ 450)। ਅਕਾਊਂਟ ਪੇਈ ਚੈੱਕ, ਡਰਾਫ਼ਟ ਜਾਂ ਬੈਂਕ ਟ੍ਰਾਂਸਫ਼ਰ ਨਾਲ ਦਿਓ।',
        ]),
        ('ਉਦਾਹਰਨ', [
            'ਆਸ਼ਾ ਇੱਕ ਨਿਵਾਸੀ ਤੋਂ ₹80,00,000 ਵਿੱਚ ਫ਼ਲੈਟ ਖ਼ਰੀਦਦੀ ਹੈ ਅਤੇ 20 ਅਗਸਤ 2026 ਨੂੰ ਰਜਿਸਟਰੀ ਕਰਵਾਉਂਦੀ ਹੈ। ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ₹92,00,000 ਹੈ। TDS ਵੱਧ ਰਕਮ ਦਾ 1%: ₹92,000; ਵੇਚਣ ਵਾਲੇ ਨੂੰ ₹79,08,000। Form 141 ਨਾਲ 30 ਸਤੰਬਰ 2026 ਤੱਕ ਜਮ੍ਹਾਂ, Form 132 15 ਅਕਤੂਬਰ 2026 ਤੱਕ। ਫ਼ਰਕ ₹12,00,000, ₹8,00,000 ਤੋਂ ਵੱਧ: ਇਹ 2026-27 ਵਿੱਚ ਉਸ ਦੀ ਆਮਦਨ ਹੈ।',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'ਸੌਦਾ',
    'The seller is':
        'ਵੇਚਣ ਵਾਲਾ ਹੈ',
    'Resident in India':
        'ਭਾਰਤ ਦਾ ਨਿਵਾਸੀ',
    'Non-resident (NRI)':
        'ਗ਼ੈਰ-ਨਿਵਾਸੀ (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'ਟੈਕਸ ਦੇ ਹਿਸਾਬ ਨਾਲ, ਨਾਗਰਿਕਤਾ ਨਹੀਂ। ਵੇਚਣ ਵਾਲਾ ਗ਼ੈਰ-ਨਿਵਾਸੀ ਹੋਵੇ ਤਾਂ TDS ਵੱਖਰਾ',
    'Price you pay':
        'ਤੁਸੀਂ ਜੋ ਕੀਮਤ ਦਿੰਦੇ ਹੋ',
    'All of it: the token, the advances and the rest':
        'ਪੂਰੀ: ਟੋਕਨ, ਪੇਸ਼ਗੀਆਂ ਅਤੇ ਬਾਕੀ',
    'Stamp duty value':
        'ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'ਰਜਿਸਟਰਾਰ ਜੋ ਕੁਲੈਕਟਰ ਰੇਟ ਜਾਂ ਮੁੱਲ ਲੈਂਦਾ ਹੈ। ਕੀਮਤ ਦੇ ਬਰਾਬਰ ਹੋਵੇ ਤਾਂ ਖ਼ਾਲੀ ਛੱਡੋ',
    'Date you pay':
        'ਭੁਗਤਾਨ ਦੀ ਤਾਰੀਖ਼',
    'The registration date, or the day you pay most of the price':
        'ਰਜਿਸਟਰੀ ਦੀ ਤਾਰੀਖ਼, ਜਾਂ ਜਿਸ ਦਿਨ ਕੀਮਤ ਦਾ ਵੱਡਾ ਹਿੱਸਾ ਦਿੰਦੇ ਹੋ',
    'The seller has not given me a PAN':
        'ਵੇਚਣ ਵਾਲੇ ਨੇ ਮੈਨੂੰ PAN ਨਹੀਂ ਦਿੱਤਾ',
    'Paid in cash':
        'ਨਕਦ ਦਿੱਤਾ',
    'Any part of the price, the token or an advance, in cash':
        'ਕੀਮਤ, ਟੋਕਨ ਜਾਂ ਪੇਸ਼ਗੀ ਦਾ ਕੋਈ ਵੀ ਹਿੱਸਾ, ਨਕਦ',
    'Agreement signed before registration':
        'ਰਜਿਸਟਰੀ ਤੋਂ ਪਹਿਲਾਂ ਹੋਇਆ ਇਕਰਾਰਨਾਮਾ',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'ਕੀਮਤ ਤੈਅ ਕਰਨ ਵਾਲਾ ਇਕਰਾਰਨਾਮਾ ਰਜਿਸਟਰੀ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਤਾਰੀਖ਼ ਨੂੰ ਹੋਇਆ ਸੀ',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'ਕੀਮਤ ਦਾ ਕੁਝ ਹਿੱਸਾ ਇਕਰਾਰ ਦੀ ਤਾਰੀਖ਼ ਨੂੰ ਜਾਂ ਪਹਿਲਾਂ ਅਕਾਊਂਟ ਪੇਈ ਚੈੱਕ, ਡਰਾਫ਼ਟ ਜਾਂ ਬੈਂਕ ਟ੍ਰਾਂਸਫ਼ਰ ਨਾਲ ਦਿੱਤਾ ਗਿਆ ਸੀ',
    'Stamp duty value on the agreement date':
        'ਇਕਰਾਰ ਦੀ ਤਾਰੀਖ਼ ’ਤੇ ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ',
    'Used instead of the value above when both boxes are ticked':
        'ਦੋਵੇਂ ਖ਼ਾਨਿਆਂ ’ਤੇ ਟਿੱਕ ਹੋਵੇ ਤਾਂ ਉੱਪਰ ਵਾਲੇ ਮੁੱਲ ਦੀ ਥਾਂ ਇਹ ਲਿਆ ਜਾਂਦਾ ਹੈ',
    'You and the seller':
        'ਤੁਸੀਂ ਅਤੇ ਵੇਚਣ ਵਾਲਾ',
    'I am buying from a relative':
        'ਮੈਂ ਕਿਸੇ ਰਿਸ਼ਤੇਦਾਰ ਤੋਂ ਖ਼ਰੀਦ ਰਿਹਾ/ਰਹੀ ਹਾਂ',
    'Your other taxable income this year':
        'ਇਸ ਸਾਲ ਤੁਹਾਡੀ ਹੋਰ ਟੈਕਸਯੋਗ ਆਮਦਨ',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'ਕਟੌਤੀਆਂ ਤੋਂ ਬਾਅਦ। ਸਿਰਫ਼ ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਦੇ ਫ਼ਰਕ ’ਤੇ ਟੈਕਸ ਦੇ ਅੰਦਾਜ਼ੇ ਲਈ',
    'A non-resident seller has owned it':
        'ਗ਼ੈਰ-ਨਿਵਾਸੀ ਵੇਚਣ ਵਾਲੇ ਕੋਲ ਇਹ ਕਿੰਨੇ ਸਮੇਂ ਤੋਂ ਹੈ',
    'More than 24 months':
        '24 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ',
    '24 months or less':
        '24 ਮਹੀਨੇ ਜਾਂ ਘੱਟ',
    'Your purchase':
        'ਤੁਹਾਡੀ ਖ਼ਰੀਦ',
    'Enter the price you pay to see your checklist.':
        'ਆਪਣੀ ਚੈੱਕਲਿਸਟ ਦੇਖਣ ਲਈ ਤੁਸੀਂ ਜੋ ਕੀਮਤ ਦਿੰਦੇ ਹੋ, ਉਹ ਭਰੋ।',
    'TDS on each payment, with joint buyers or sellers':
        'ਹਰ ਭੁਗਤਾਨ ’ਤੇ TDS, ਸਾਂਝੇ ਖ਼ਰੀਦਦਾਰਾਂ ਜਾਂ ਵੇਚਣ ਵਾਲਿਆਂ ਸਮੇਤ',
    'Check the date you pay.':
        'ਭੁਗਤਾਨ ਦੀ ਤਾਰੀਖ਼ ਜਾਂਚੋ।',
    'Seller':
        'ਵੇਚਣ ਵਾਲਾ',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'ਵੇਚਣ ਵਾਲੇ ਨੇ PAN ਨਹੀਂ ਦਿੱਤਾ: ਨਿਯਮ 217 ਵਾਲੀ ਜਾਣਕਾਰੀ ਨਾ ਦੇਵੇ ਤਾਂ ਵੱਧ ਦਰ ਲੱਗ ਸਕਦੀ ਹੈ। ਇਹ ਲਿਖਤੀ ਮੰਗੋ।',
    'Check the seller’s PAN before the first payment.':
        'ਪਹਿਲੇ ਭੁਗਤਾਨ ਤੋਂ ਪਹਿਲਾਂ ਵੇਚਣ ਵਾਲੇ ਦਾ PAN ਜਾਂਚੋ।',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ’ਤੇ ਹੈ, ਕਿਉਂਕਿ ਇਹ ਕੀਮਤ ਤੋਂ ਵੱਧ ਹੈ।',
    'TDS rate':
        'TDS ਦਰ',
    'TDS to deduct':
        'ਕੱਟਣ ਵਾਲਾ TDS',
    'You pay the seller':
        'ਤੁਸੀਂ ਵੇਚਣ ਵਾਲੇ ਨੂੰ ਦਿੰਦੇ ਹੋ',
    'Deposit the TDS by':
        'TDS ਜਮ੍ਹਾਂ ਕਰਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼',
    'Give the seller Form 132 by':
        'ਵੇਚਣ ਵਾਲੇ ਨੂੰ Form 132 ਦੇਣ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼',
    'File Form 144 by':
        'Form 144 ਭਰਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼',
    'Give the seller Form 131 by':
        'ਵੇਚਣ ਵਾਲੇ ਨੂੰ Form 131 ਦੇਣ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼',
    'Enter the date you pay to see the deposit dates.':
        'ਜਮ੍ਹਾਂ ਕਰਨ ਦੀਆਂ ਤਾਰੀਖ਼ਾਂ ਦੇਖਣ ਲਈ ਭੁਗਤਾਨ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ।',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'ਰਿਸ਼ਤੇਦਾਰ ਤੋਂ ਖ਼ਰੀਦ: ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਦਾ ਫ਼ਰਕ ਤੁਹਾਡੀ ਆਮਦਨ ਨਹੀਂ (ਧਾਰਾ 92(3))।',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'ਰਜਿਸਟਰਾਰ ਤੋਂ ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਪੁੱਛੋ: ਜੇ ਇਹ ਕੀਮਤ ਤੋਂ ਹੱਦ ਨਾਲੋਂ ਵੱਧ ਉੱਪਰ ਹੈ, ਤਾਂ ਫ਼ਰਕ ਤੁਹਾਡੀ ਆਮਦਨ ਹੈ।',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'ਇਕਰਾਰ ਦੀ ਤਾਰੀਖ਼ ਵਾਲਾ ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਲਿਆ ਗਿਆ ਹੈ: ਇਕਰਾਰ ਪਹਿਲਾਂ ਹੋਇਆ ਅਤੇ ਕੁਝ ਭੁਗਤਾਨ ਬੈਂਕ ਰਾਹੀਂ ਹੋਇਆ।',
    'The stamp duty value is not above the price: no income to declare.':
        'ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਕੀਮਤ ਤੋਂ ਵੱਧ ਨਹੀਂ: ਦੱਸਣ ਵਾਲੀ ਕੋਈ ਆਮਦਨ ਨਹੀਂ।',
    'Stamp duty value above the price':
        'ਕੀਮਤ ਤੋਂ ਵੱਧ ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ',
    'Limit for the gap':
        'ਫ਼ਰਕ ਦੀ ਹੱਦ',
    'Income to declare':
        'ਦੱਸਣ ਵਾਲੀ ਆਮਦਨ',
    'Estimated extra tax, with cess':
        'ਅੰਦਾਜ਼ਨ ਵਾਧੂ ਟੈਕਸ, ਸੈੱਸ ਸਮੇਤ',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'ਵਾਧੂ ਟੈਕਸ ਤੁਹਾਡੀ ਭਰੀ ਹੋਰ ਆਮਦਨ ਤੋਂ ਸਲੈਬ ਦਰਾਂ ’ਤੇ ਇੱਕ ਅੰਦਾਜ਼ਾ ਹੈ।',
    'Cash limit (section 185)':
        'ਨਕਦੀ ਦੀ ਹੱਦ (ਧਾਰਾ 185)',
    'The cash is more than the price: check the figures.':
        'ਨਕਦੀ ਕੀਮਤ ਤੋਂ ਵੱਧ ਹੈ: ਅੰਕੜੇ ਜਾਂਚੋ।',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS ਹਰ ਭੁਗਤਾਨ ਵਿੱਚੋਂ ਕੱਟਿਆ ਜਾਂਦਾ ਹੈ। ਉੱਪਰਲੀਆਂ ਤਾਰੀਖ਼ਾਂ ਤੁਹਾਡੀ ਭਰੀ ਤਾਰੀਖ਼ ਦੇ ਭੁਗਤਾਨ ਲਈ ਹਨ; ਕਿਸੇ ਹੋਰ ਮਹੀਨੇ ਦਿੱਤੇ ਟੋਕਨ ਜਾਂ ਕਿਸ਼ਤ ਦੀਆਂ ਆਪਣੀਆਂ ਤਾਰੀਖ਼ਾਂ ਹੁੰਦੀਆਂ ਹਨ।',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'ਵੇਚਣ ਵਾਲਾ ਵਿਕਰੀ ਤੋਂ ਪਹਿਲਾਂ ਘੱਟ ਕਟੌਤੀ ਦਾ ਸਰਟੀਫ਼ਿਕੇਟ (Form 128) ਲੈ ਲਵੇ ਤਾਂ ਇਹ TDS ਘੱਟ ਸਕਦਾ ਹੈ।',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'ਅੰਕੜੇ ਇਸ ਸਾਈਟ ਦੇ TDS, ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਅਤੇ ਨਕਦੀ ਨਿਯਮ ਕੈਲਕੁਲੇਟਰਾਂ ਨਾਲ ਕੱਢੇ ਗਏ ਹਨ। ਇਹ ਜਾਣਕਾਰੀ ਹੈ, ਸਲਾਹ ਨਹੀਂ।',
    'Your checklist':
        'ਤੁਹਾਡੀ ਚੈੱਕਲਿਸਟ',
    'Download calendar file (.ics)':
        'ਕੈਲੰਡਰ ਫ਼ਾਈਲ (.ics) ਡਾਊਨਲੋਡ ਕਰੋ',
    'No TDS to deduct':
        'ਕੋਈ TDS ਨਹੀਂ ਕੱਟਣਾ',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'ਕੱਟਣ ਵਾਲਾ TDS: $1$2$3, $4 ਤੱਕ ਜਮ੍ਹਾਂ ਕਰੋ'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ਕੱਟਣ ਵਾਲਾ TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'ਤੁਸੀਂ ਵੇਚਣ ਵਾਲੇ ਨੂੰ $1 ਦਿੰਦੇ ਹੋ।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'ਤੁਸੀਂ ਵੇਚਣ ਵਾਲੇ ਨੂੰ $1 ਦਿੰਦੇ ਹੋ। ਇੱਕ ਹੋਰ ਗੱਲ ’ਤੇ ਕਦਮ ਚੁੱਕਣਾ ਹੈ: ਚੈੱਕਲਿਸਟ ਦੇਖੋ।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'ਤੁਸੀਂ ਵੇਚਣ ਵਾਲੇ ਨੂੰ $1 ਦਿੰਦੇ ਹੋ। ਦੋ ਹੋਰ ਗੱਲਾਂ ’ਤੇ ਕਦਮ ਚੁੱਕਣਾ ਹੈ: ਚੈੱਕਲਿਸਟ ਦੇਖੋ।'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ਇਹ ਚੈੱਕਲਿਸਟ ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਅਨੁਸਾਰ $1 ਤੋਂ ਹੋਣ ਵਾਲੇ ਭੁਗਤਾਨਾਂ ਲਈ ਹੈ।'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'ਵੇਚਣ ਵਾਲੇ ਨੇ PAN ਨਹੀਂ ਦਿੱਤਾ, ਇਸ ਲਈ TDS $1 ਹੈ (ਧਾਰਾ 397(2))। ਭੁਗਤਾਨ ਤੋਂ ਪਹਿਲਾਂ PAN ਮੰਗੋ।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'ਜੋ ਤੁਸੀਂ ਦਿੰਦੇ ਹੋ ਉਸ ਵਿੱਚੋਂ $1 TDS ਕੱਟੋ, ਟੋਕਨ ਅਤੇ ਪੇਸ਼ਗੀਆਂ ਸਮੇਤ।'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'ਕੋਈ TDS ਨਹੀਂ: ਕੀਮਤ ਅਤੇ ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਦੋਵੇਂ $1 ਤੋਂ ਘੱਟ ਹਨ।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS ਕੱਟੋ (ਪੂਰੀ ਕੀਮਤ ਦਾ $2): ਵੇਚਣ ਵਾਲਾ ਗ਼ੈਰ-ਨਿਵਾਸੀ ਹੈ, ਇਸ ਲਈ $3 ਨਹੀਂ, ਪੂੰਜੀ ਲਾਭ ਦੀ ਦਰ ਲੱਗਦੀ ਹੈ।'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ਈ-ਫ਼ਾਈਲਿੰਗ ਪੋਰਟਲ ’ਤੇ Form 141 (Schedule E) ਨਾਲ $1 ਤੱਕ TDS ਜਮ੍ਹਾਂ ਕਰੋ।'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ਈ-ਫ਼ਾਈਲਿੰਗ ਪੋਰਟਲ ’ਤੇ Form 141 ਨਾਲ $1 ਤੱਕ TDS ਜਮ੍ਹਾਂ ਕਰੋ। TAN ਦੀ ਲੋੜ ਨਹੀਂ।'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ਤੱਕ ਵੇਚਣ ਵਾਲੇ ਨੂੰ Form 132 ਦਿਓ।'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN ਲਓ, $1 ਤੱਕ TDS ਜਮ੍ਹਾਂ ਕਰੋ ਅਤੇ $2 ਤੱਕ Form 144 ਭਰੋ।'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ਤੱਕ ਵੇਚਣ ਵਾਲੇ ਨੂੰ Form 131 ਦਿਓ।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਕੀਮਤ ਤੋਂ $1 ਵੱਧ ਹੈ, $2 ਦੀ ਹੱਦ ਤੋਂ ਵੱਧ: $4 ਦੀ ਰਿਟਰਨ ਵਿੱਚ $3 ਹੋਰ ਸਰੋਤਾਂ ਤੋਂ ਆਮਦਨ ਵਜੋਂ ਦੱਸੋ (ਧਾਰਾ 92(2)(m))।'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'ਵੇਚਣ ਵੇਲੇ ਤੁਹਾਡੀ ਲਾਗਤ ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਹੋਵੇਗੀ, $1।'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'ਰਿਟਰਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ $1: ਫ਼ਰਕ ਨੂੰ ਹੋਰ ਸਰੋਤਾਂ ਤੋਂ ਆਮਦਨ ਵਜੋਂ ਦੱਸੋ।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ ਕੀਮਤ ਤੋਂ $1 ਵੱਧ ਹੈ, $2 ਦੀ ਹੱਦ ਦੇ ਅੰਦਰ: ਦੱਸਣ ਵਾਲੀ ਕੋਈ ਆਮਦਨ ਨਹੀਂ।'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 ਨਕਦ, $2 ਤੋਂ ਘੱਟ ਹੈ (ਧਾਰਾ 185)। ਬਾਕੀ ਅਕਾਊਂਟ ਪੇਈ ਚੈੱਕ, ਡਰਾਫ਼ਟ ਜਾਂ ਬੈਂਕ ਟ੍ਰਾਂਸਫ਼ਰ ਨਾਲ ਦਿਓ।'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 ਨਕਦ ਦੀ ਇਜਾਜ਼ਤ ਨਹੀਂ: ਵੇਚਣ ਵਾਲਾ ਜਾਇਦਾਦ ਲਈ $2 ਜਾਂ ਵੱਧ ਨਕਦ ਨਹੀਂ ਲੈ ਸਕਦਾ, ਪੇਸ਼ਗੀ ਵੀ (ਧਾਰਾ 185)। ਅਕਾਊਂਟ ਪੇਈ ਚੈੱਕ, ਡਰਾਫ਼ਟ ਜਾਂ ਬੈਂਕ ਟ੍ਰਾਂਸਫ਼ਰ ਨਾਲ ਦਿਓ।'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'ਅਕਾਊਂਟ ਪੇਈ ਚੈੱਕ, ਡਰਾਫ਼ਟ ਜਾਂ ਬੈਂਕ ਟ੍ਰਾਂਸਫ਼ਰ ਨਾਲ ਦਿਓ: ਵੇਚਣ ਵਾਲਾ ਜਾਇਦਾਦ ਲਈ $1 ਜਾਂ ਵੱਧ ਨਕਦ ਨਹੀਂ ਲੈ ਸਕਦਾ (ਧਾਰਾ 185)।'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
