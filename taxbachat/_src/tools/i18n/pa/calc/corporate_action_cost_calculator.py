"""pa page pa/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ਬੋਨਸ, ਰਾਈਟਸ ਅਤੇ ਡੀਮਰਜਰ ਲਾਗਤ ਕੈਲਕੁਲੇਟਰ',
    title='ਬੋਨਸ ਸ਼ੇਅਰ, ਰਾਈਟਸ ਇਸ਼ੂ ਅਤੇ ਡੀਮਰਜਰ: ਲਾਗਤ ਅਤੇ ਰੱਖਣ ਦੀ ਤਾਰੀਖ਼' + " | " + C.SITE_NAME,
    desc='ਬੋਨਸ ਇਸ਼ੂ, ਰਾਈਟਸ ਇਸ਼ੂ ਜਾਂ ਡੀਮਰਜਰ ਤੋਂ ਬਾਅਦ ਹਰ ਲਾਟ ਦੀ ਲਾਗਤ ਅਤੇ ਰੱਖਣ ਦੀ ਤਾਰੀਖ਼, 2025 ਦੇ ਐਕਟ ਦੀ ਧਾਰਾ 90(6), 73 ਅਤੇ 2(101) ਅਨੁਸਾਰ।',
    blurb='ਬੋਨਸ ਸ਼ੇਅਰ, ਰਾਈਟਸ ਸ਼ੇਅਰ ਜਾਂ ਡੀਮਰਜਰ ਤੋਂ ਸ਼ੇਅਰ ਮਿਲੇ? ਹਰ ਲਾਟ ਦੀ ਲਾਗਤ ਅਤੇ ਰੱਖਣ ਦੀ ਤਾਰੀਖ਼ ਵੇਖੋ।',
    h1='ਬੋਨਸ, ਰਾਈਟਸ ਅਤੇ ਡੀਮਰਜਰ ਲਾਗਤ ਕੈਲਕੁਲੇਟਰ',
    lede='ਬੋਨਸ ਇਸ਼ੂ, ਰਾਈਟਸ ਇਸ਼ੂ ਜਾਂ ਡੀਮਰਜਰ ਤੁਹਾਡੇ ਸ਼ੇਅਰਾਂ ਨੂੰ ਵੱਖ-ਵੱਖ ਲਾਟਾਂ ਵਿੱਚ ਵੰਡਦਾ ਹੈ, ਹਰ ਇੱਕ ਦੀ ਆਪਣੀ ਲਾਗਤ ਅਤੇ ਤਾਰੀਖ਼। ਤੁਹਾਡੇ ਕੋਲ ਜੋ ਸ਼ੇਅਰ ਸਨ ਅਤੇ ਕੰਪਨੀ ਦੀਆਂ ਸ਼ਰਤਾਂ ਭਰੋ। ਹਰ ਲਾਟ ਦੀ ਲਾਗਤ, ਪ੍ਰਤੀ ਸ਼ੇਅਰ ਲਾਗਤ, ਕਿਸ ਤਾਰੀਖ਼ ਤੋਂ ਗਿਣਿਆ ਜਾਵੇਗਾ ਅਤੇ ਕਦੋਂ ਲੰਬੀ ਮਿਆਦ ਦਾ ਬਣੇਗਾ, ਦਿਸੇਗਾ।',
    small='ਸ਼ੇਅਰ ਦੇ ਟੁਕੜੇ ਛੱਡ ਦਿੱਤੇ ਜਾਂਦੇ ਹਨ। ਦਿਖਾਈ ਤਾਰੀਖ਼ ਤੋਂ 12 ਮਹੀਨੇ (ਸੂਚੀਬੱਧ) ਜਾਂ 24 ਮਹੀਨੇ ਪੂਰੇ ਹੋਣ ਦੇ ਅਗਲੇ ਦਿਨ ਤੋਂ ਲਾਟ ਲੰਬੀ ਮਿਆਦ ਦਾ ਬਣਦਾ ਹੈ, ਇਸ ਲਈ ਠੀਕ ਵਰ੍ਹੇਗੰਢ ਵਾਲੇ ਦਿਨ ਵੇਚਣਾ ਅਜੇ ਵੀ ਛੋਟੀ ਮਿਆਦ ਹੈ। ਅਸਲ ਅੰਕੜੇ ਤੁਹਾਡੇ ਕੰਟਰੈਕਟ ਨੋਟ ਅਤੇ ਕੰਪਨੀ ਦੀ ਸੂਚਨਾ ਤੋਂ ਤੈਅ ਹੁੰਦੇ ਹਨ। ' + SHORT,
    secs=[
        ('ਹਰ ਕਾਰਪੋਰੇਟ ਐਕਸ਼ਨ ਦੇ ਨਿਯਮ', [
            'ਬੋਨਸ ਸ਼ੇਅਰਾਂ ਦੀ ਲਾਗਤ ਸਿਫ਼ਰ ਹੈ ਅਤੇ ਉਹ ਅਲਾਟਮੈਂਟ (allotment) ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ (ਧਾਰਾ 90(6)(d), ਪੁਰਾਣੀ 55(2)(aa); ਧਾਰਾ 2(101))। ਮੂਲ ਸ਼ੇਅਰ ਆਪਣੀ ਲਾਗਤ ਅਤੇ ਤਾਰੀਖ਼ ਰੱਖਦੇ ਹਨ। ਲਏ ਗਏ ਰਾਈਟਸ ਸ਼ੇਅਰਾਂ ਦੀ ਲਾਗਤ ਉਹੀ ਹੈ ਜੋ ਤੁਸੀਂ ਚੁਕਾਈ (ਧਾਰਾ 90(6)(c)), ਅਤੇ ਉਹ ਅਲਾਟਮੈਂਟ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ। ਵੇਚਿਆ ਜਾਂ ਛੱਡਿਆ ਰਾਈਟਸ ਦਾ ਹੱਕ ਸਿਫ਼ਰ ਲਾਗਤ ਦਾ ਹੈ ਅਤੇ ਪੇਸ਼ਕਸ਼ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ (ਧਾਰਾ 90(6)(b))।',
            'ਡੀਮਰਜਰ ਵਿੱਚ ਨਵੀਂ ਕੰਪਨੀ ਦੇ ਸ਼ੇਅਰਾਂ ਦੀ ਲਾਗਤ ਤੁਹਾਡੀ ਮੂਲ ਲਾਗਤ ਦਾ A × B ÷ C ਹੈ, ਬਾਕੀ ਮੂਲ ਸ਼ੇਅਰਾਂ ਕੋਲ ਰਹਿੰਦੀ ਹੈ (ਧਾਰਾ 73, ਸਾਰਣੀ: ਲੜੀ ਨੰ. 14 ਅਤੇ 15, ਪੁਰਾਣੀ 49(2C) ਅਤੇ (2D))। B ਡੀਮਰਜਰ ਵਿੱਚ ਗਈਆਂ ਜਾਇਦਾਦਾਂ ਦੀ ਸ਼ੁੱਧ ਬੁੱਕ ਵੈਲਯੂ ਹੈ ਅਤੇ C ਡੀਮਰਜਰ ਤੋਂ ਠੀਕ ਪਹਿਲਾਂ ਕੰਪਨੀ ਦੀ ਨੈੱਟਵਰਥ: ਅਦਾ ਕੀਤੀ ਸ਼ੇਅਰ ਪੂੰਜੀ ਅਤੇ ਆਮ ਰਿਜ਼ਰਵ (ਧਾਰਾ 73(2)(c))। ਨਵੀਂ ਕੰਪਨੀ ਭਾਰਤੀ ਹੋਵੇ ਤਾਂ ਉਸਦੇ ਸ਼ੇਅਰ ਮੂਲ ਸ਼ੇਅਰ ਖ਼ਰੀਦਣ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ (ਧਾਰਾ 2(101))।',
        ]),
        ('ਛੋਟੀ ਮਿਆਦ ਜਾਂ ਲੰਬੀ ਮਿਆਦ', [
            'ਭਾਰਤ ਦੇ ਸਟਾਕ ਐਕਸਚੇਂਜ ਉੱਤੇ ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ 12 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਰੱਖਣ ਉੱਤੇ ਲੰਬੀ ਮਿਆਦ ਦੇ ਹੁੰਦੇ ਹਨ; ਗ਼ੈਰ-ਸੂਚੀਬੱਧ ਜਾਂ ਵਿਦੇਸ਼ੀ ਸ਼ੇਅਰ 24 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਉੱਤੇ (ਧਾਰਾ 2(101), ਪੁਰਾਣੀ 2(42A))। ਬੋਨਸ ਅਤੇ ਰਾਈਟਸ ਸ਼ੇਅਰਾਂ ਦੀ ਗਿਣਤੀ ਅਲਾਟਮੈਂਟ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਵੱਖਰੀ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਮੂਲ ਸ਼ੇਅਰ ਲੰਬੀ ਮਿਆਦ ਦੇ ਹੋਣ ਤਾਂ ਵੀ ਇਹ ਛੋਟੀ ਮਿਆਦ ਦੇ ਹੋ ਸਕਦੇ ਹਨ।',
            'ਸ਼ੇਅਰ ਮਿਲਣਾ ਵਿਕਰੀ ਨਹੀਂ ਹੈ। ਸਾਡੀ ਸਮਝ ਅਨੁਸਾਰ ਟੈਕਸ ਤਾਂ ਹੀ ਬਣਦਾ ਹੈ ਜਦੋਂ ਤੁਸੀਂ ਵੇਚਦੇ ਹੋ, ਅਤੇ ਉਦੋਂ ਇਹੀ ਲਾਗਤ ਅਤੇ ਤਾਰੀਖ਼ ਕੰਮ ਆਉਂਦੀ ਹੈ।',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'ਕਾਰਪੋਰੇਟ ਐਕਸ਼ਨ',
    'What did the company do?':
        'ਕੰਪਨੀ ਨੇ ਕੀ ਕੀਤਾ?',
    'Bonus issue':
        'ਬੋਨਸ ਇਸ਼ੂ',
    'Rights issue':
        'ਰਾਈਟਸ ਇਸ਼ੂ',
    'Demerger':
        'ਡੀਮਰਜਰ',
    'Are the shares listed on a stock exchange in India?':
        'ਕੀ ਸ਼ੇਅਰ ਭਾਰਤ ਦੇ ਕਿਸੇ ਸਟਾਕ ਐਕਸਚੇਂਜ ਉੱਤੇ ਸੂਚੀਬੱਧ ਹਨ?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'ਸੂਚੀਬੱਧ: 12 ਮਹੀਨਿਆਂ ਬਾਅਦ ਲੰਬੀ ਮਿਆਦ। ਨਹੀਂ ਤਾਂ 24 ਮਹੀਨਿਆਂ ਬਾਅਦ (ਧਾਰਾ 2(101))',
    'Your shares before it':
        'ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਤੁਹਾਡੇ ਸ਼ੇਅਰ',
    'Number of shares you held':
        'ਤੁਹਾਡੇ ਕੋਲ ਕਿੰਨੇ ਸ਼ੇਅਰ ਸਨ',
    'Before the bonus, rights or demerger':
        'ਬੋਨਸ, ਰਾਈਟਸ ਜਾਂ ਡੀਮਰਜਰ ਤੋਂ ਪਹਿਲਾਂ',
    'What you paid for them, in all':
        'ਉਨ੍ਹਾਂ ਲਈ ਕੁੱਲ ਕਿੰਨਾ ਚੁਕਾਇਆ',
    '₹, with the charges of buying':
        '₹, ਖ਼ਰੀਦਣ ਦੇ ਖ਼ਰਚਿਆਂ ਸਮੇਤ',
    'Date you bought them':
        'ਤੁਸੀਂ ਉਹ ਕਦੋਂ ਖ਼ਰੀਦੇ',
    'Shares bought on different days: one purchase at a time':
        'ਵੱਖ-ਵੱਖ ਦਿਨ ਖ਼ਰੀਦੇ ਸ਼ੇਅਰ: ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਖ਼ਰੀਦ',
    'The company’s terms':
        'ਕੰਪਨੀ ਦੀਆਂ ਸ਼ਰਤਾਂ',
    'New shares in the ratio':
        'ਅਨੁਪਾਤ ਵਿੱਚ ਨਵੇਂ ਸ਼ੇਅਰ',
    'The first number: 1 in a 1:2 ratio':
        'ਪਹਿਲੀ ਗਿਣਤੀ: 1:2 ਅਨੁਪਾਤ ਵਿੱਚ 1',
    'For every this many shares held':
        'ਹਰ ਇੰਨੇ ਸ਼ੇਅਰਾਂ ਪਿੱਛੇ',
    'The second number: 2 in a 1:2 ratio':
        'ਦੂਜੀ ਗਿਣਤੀ: 1:2 ਅਨੁਪਾਤ ਵਿੱਚ 2',
    'Date of allotment':
        'ਅਲਾਟਮੈਂਟ (allotment) ਦੀ ਤਾਰੀਖ਼',
    'For rights you sold, the date of the offer':
        'ਵੇਚੇ ਰਾਈਟਸ ਲਈ ਪੇਸ਼ਕਸ਼ ਦੀ ਤਾਰੀਖ਼',
    'Did you take the rights shares?':
        'ਕੀ ਤੁਸੀਂ ਰਾਈਟਸ ਸ਼ੇਅਰ ਲਏ?',
    'Yes, I paid for them':
        'ਹਾਂ, ਮੈਂ ਉਨ੍ਹਾਂ ਦੇ ਪੈਸੇ ਦਿੱਤੇ',
    'No, I sold or gave up the right':
        'ਨਹੀਂ, ਮੈਂ ਹੱਕ ਵੇਚ ਦਿੱਤਾ ਜਾਂ ਛੱਡ ਦਿੱਤਾ',
    'Price paid per rights share':
        'ਹਰ ਰਾਈਟਸ ਸ਼ੇਅਰ ਉੱਤੇ ਦਿੱਤਾ ਭਾਅ',
    '₹, as in the offer':
        '₹, ਜਿਵੇਂ ਪੇਸ਼ਕਸ਼ ਵਿੱਚ ਸੀ',
    'What did the company publish?':
        'ਕੰਪਨੀ ਨੇ ਕੀ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ?',
    'Net book value and net worth':
        'ਸ਼ੁੱਧ ਬੁੱਕ ਵੈਲਯੂ ਅਤੇ ਨੈੱਟਵਰਥ',
    'A cost split percentage':
        'ਲਾਗਤ ਵੰਡ ਦੀ ਪ੍ਰਤੀਸ਼ਤ',
    'Net book value of the assets transferred':
        'ਡੀਮਰਜਰ ਵਿੱਚ ਗਈਆਂ ਜਾਇਦਾਦਾਂ ਦੀ ਸ਼ੁੱਧ ਬੁੱਕ ਵੈਲਯੂ (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'ਜਿਵੇਂ ਕੰਪਨੀ ਨੇ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤੀ, ਕਿਸੇ ਵੀ ਇਕਾਈ ਵਿੱਚ, ਜਿਵੇਂ ₹ ਕਰੋੜ',
    'Net worth of the company before the demerger':
        'ਡੀਮਰਜਰ ਤੋਂ ਪਹਿਲਾਂ ਕੰਪਨੀ ਦੀ ਨੈੱਟਵਰਥ',
    'Paid-up capital plus general reserves, in the same unit':
        'ਅਦਾ ਕੀਤੀ ਪੂੰਜੀ ਅਤੇ ਆਮ ਰਿਜ਼ਰਵ, ਉਸੇ ਇਕਾਈ ਵਿੱਚ',
    'Share of the cost for the new company, in %':
        'ਨਵੀਂ ਕੰਪਨੀ ਦੇ ਹਿੱਸੇ ਦੀ ਲਾਗਤ, % ਵਿੱਚ',
    'From the company’s note to shareholders':
        'ਸ਼ੇਅਰਧਾਰਕਾਂ ਲਈ ਕੰਪਨੀ ਦੇ ਨੋਟ ਤੋਂ',
    'Enter your shares and the company’s terms to see each lot.':
        'ਹਰ ਲਾਟ ਵੇਖਣ ਲਈ ਆਪਣੇ ਸ਼ੇਅਰ ਅਤੇ ਕੰਪਨੀ ਦੀਆਂ ਸ਼ਰਤਾਂ ਭਰੋ।',
    'Your lots':
        'ਤੁਹਾਡੇ ਲਾਟ',
    'Short-term or long-term on the sale date':
        'ਵਿਕਰੀ ਦੀ ਤਾਰੀਖ਼ ਉੱਤੇ ਛੋਟੀ ਜਾਂ ਲੰਬੀ ਮਿਆਦ',
    'Tax on the shares you sell':
        'ਵੇਚੇ ਸ਼ੇਅਰਾਂ ਉੱਤੇ ਟੈਕਸ',
    'Check the dates.':
        'ਤਾਰੀਖ਼ਾਂ ਜਾਂਚੋ।',
    'Enter the number of shares you held and the date you bought them.':
        'ਤੁਹਾਡੇ ਕੋਲ ਕਿੰਨੇ ਸ਼ੇਅਰ ਸਨ ਅਤੇ ਉਹ ਕਦੋਂ ਖ਼ਰੀਦੇ, ਭਰੋ।',
    'Enter what you paid for the shares.':
        'ਸ਼ੇਅਰਾਂ ਲਈ ਤੁਸੀਂ ਜੋ ਚੁਕਾਇਆ, ਭਰੋ।',
    'Enter the ratio: new shares for every so many shares held.':
        'ਅਨੁਪਾਤ ਭਰੋ: ਹਰ ਇੰਨੇ ਸ਼ੇਅਰਾਂ ਪਿੱਛੇ ਕਿੰਨੇ ਨਵੇਂ ਸ਼ੇਅਰ।',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'ਇਸ ਅਨੁਪਾਤ ਉੱਤੇ ਤੁਹਾਨੂੰ ਇੱਕ ਵੀ ਨਵਾਂ ਸ਼ੇਅਰ ਨਹੀਂ ਮਿਲਦਾ। ਅਨੁਪਾਤ ਅਤੇ ਸ਼ੇਅਰਾਂ ਦੀ ਗਿਣਤੀ ਜਾਂਚੋ।',
    'Enter the date of the offer.':
        'ਪੇਸ਼ਕਸ਼ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ।',
    'Enter the date of allotment.':
        'ਅਲਾਟਮੈਂਟ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ।',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'ਅਲਾਟਮੈਂਟ ਦੀ ਤਾਰੀਖ਼ ਸ਼ੇਅਰ ਖ਼ਰੀਦਣ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਪਹਿਲਾਂ ਹੈ। ਦੋਵੇਂ ਤਾਰੀਖ਼ਾਂ ਜਾਂਚੋ।',
    'Enter the price you paid per rights share.':
        'ਹਰ ਰਾਈਟਸ ਸ਼ੇਅਰ ਉੱਤੇ ਦਿੱਤਾ ਭਾਅ ਭਰੋ।',
    'Enter the net book value and the net worth the company published.':
        'ਕੰਪਨੀ ਦੀ ਪ੍ਰਕਾਸ਼ਿਤ ਸ਼ੁੱਧ ਬੁੱਕ ਵੈਲਯੂ ਅਤੇ ਨੈੱਟਵਰਥ ਭਰੋ।',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'ਸ਼ੁੱਧ ਬੁੱਕ ਵੈਲਯੂ ਨੈੱਟਵਰਥ ਤੋਂ ਵੱਧ ਹੈ: ਇਸ ਨਾਲ ਨਵੇਂ ਸ਼ੇਅਰਾਂ ਉੱਤੇ ਤੁਹਾਡੀ ਪੂਰੀ ਲਾਗਤ ਤੋਂ ਵੀ ਵੱਧ ਚਲੀ ਜਾਵੇਗੀ। ਕੰਪਨੀ ਦੇ ਅੰਕੜੇ ਜਾਂਚੋ।',
    'Lot':
        'ਲਾਟ',
    'Shares':
        'ਸ਼ੇਅਰ',
    'Cost per share':
        'ਪ੍ਰਤੀ ਸ਼ੇਅਰ ਲਾਗਤ',
    'Held from':
        'ਕਿਸ ਤਾਰੀਖ਼ ਤੋਂ',
    'Long-term if sold from':
        'ਇਸ ਤਾਰੀਖ਼ ਤੋਂ ਵੇਚੋ ਤਾਂ ਲੰਬੀ ਮਿਆਦ',
    'Original shares':
        'ਮੂਲ ਸ਼ੇਅਰ',
    'Original shares, after the demerger':
        'ਮੂਲ ਸ਼ੇਅਰ, ਡੀਮਰਜਰ ਤੋਂ ਬਾਅਦ',
    'Bonus shares':
        'ਬੋਨਸ ਸ਼ੇਅਰ',
    'Rights shares':
        'ਰਾਈਟਸ ਸ਼ੇਅਰ',
    'Rights entitlement sold':
        'ਵੇਚਿਆ ਰਾਈਟਸ ਦਾ ਹੱਕ',
    'New company’s shares':
        'ਨਵੀਂ ਕੰਪਨੀ ਦੇ ਸ਼ੇਅਰ',
    'New shares':
        'ਨਵੇਂ ਸ਼ੇਅਰ',
    'Cost of the bonus shares':
        'ਬੋਨਸ ਸ਼ੇਅਰਾਂ ਦੀ ਲਾਗਤ',
    'Nil (section 90(6)(d))':
        'ਸਿਫ਼ਰ (ਧਾਰਾ 90(6)(d))',
    'Cost of the rights shares':
        'ਰਾਈਟਸ ਸ਼ੇਅਰਾਂ ਦੀ ਲਾਗਤ',
    'Cost of the rights entitlement':
        'ਰਾਈਟਸ ਦੇ ਹੱਕ ਦੀ ਲਾਗਤ',
    'Nil (section 90(6)(b))':
        'ਸਿਫ਼ਰ (ਧਾਰਾ 90(6)(b))',
    'New company’s share of the cost':
        'ਨਵੀਂ ਕੰਪਨੀ ਦੇ ਹਿੱਸੇ ਦੀ ਲਾਗਤ',
    'Left with the original shares':
        'ਮੂਲ ਸ਼ੇਅਰਾਂ ਕੋਲ ਬਚੀ ਲਾਗਤ',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'ਰਾਈਟਸ ਦਾ ਹੱਕ 12 ਮਹੀਨਿਆਂ ਦੇ ਨਿਯਮ ਲਈ ਸੂਚੀਬੱਧ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ ਜਾਂ ਨਹੀਂ, ਇਹ ਇੱਥੇ ਤੈਅ ਨਹੀਂ। ਬਹੁਤੇ ਹੱਕ ਪੇਸ਼ਕਸ਼ ਦੇ ਕੁਝ ਹਫ਼ਤਿਆਂ ਵਿੱਚ ਵਿਕ ਜਾਂਦੇ ਹਨ, ਜੋ ਦੋਵੇਂ ਹਾਲਤਾਂ ਵਿੱਚ ਛੋਟੀ ਮਿਆਦ ਹੈ।',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'ਸਾਡੀ ਸਮਝ ਅਨੁਸਾਰ ਨਵੀਂ ਕੰਪਨੀ ਦੇ ਸ਼ੇਅਰ ਤੁਹਾਡੀ ਖ਼ਰੀਦ ਦੀ ਤਾਰੀਖ਼ ਤਾਂ ਹੀ ਰੱਖਦੇ ਹਨ ਜੇ ਉਹ ਭਾਰਤੀ ਕੰਪਨੀ ਹੋਵੇ (ਧਾਰਾ 2(101))। ਨੈੱਟਵਰਥ ਦਾ ਮਤਲਬ ਹੈ ਡੀਮਰਜਰ ਤੋਂ ਠੀਕ ਪਹਿਲਾਂ ਕੰਪਨੀ ਦੀਆਂ ਕਿਤਾਬਾਂ ਵਿੱਚ ਅਦਾ ਕੀਤੀ ਸ਼ੇਅਰ ਪੂੰਜੀ ਅਤੇ ਆਮ ਰਿਜ਼ਰਵ (ਧਾਰਾ 73(2)(c))। ਕੰਪਨੀ ਦੇ ਪ੍ਰਕਾਸ਼ਿਤ ਅੰਕੜੇ ਹੀ ਵਰਤੋ।',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'ਸ਼ੇਅਰ ਦੇ ਟੁਕੜੇ ਛੱਡ ਦਿੱਤੇ ਹਨ; ਕੰਪਨੀਆਂ ਆਮ ਤੌਰ ਉੱਤੇ ਉਨ੍ਹਾਂ ਬਦਲੇ ਨਕਦ ਦਿੰਦੀਆਂ ਹਨ। ਆਪਣੇ ਡੀਮੈਟ ਖਾਤੇ ਵਿੱਚ ਸ਼ੇਅਰਾਂ ਦੀ ਗਿਣਤੀ ਜਾਂਚੋ।',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 ਫ਼ਰਵਰੀ 2018 ਤੋਂ ਪਹਿਲਾਂ ਖ਼ਰੀਦੇ ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ, ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਅਲਾਟ ਹੋਏ ਬੋਨਸ ਸ਼ੇਅਰ, ਵੱਧ ਲਾਗਤ ਲੈ ਸਕਦੇ ਹਨ: 31 ਜਨਵਰੀ 2018 ਦਾ ਭਾਅ (ਧਾਰਾ 90(7))। ਸ਼ੇਅਰ ਪੂੰਜੀ ਲਾਭ ਕੈਲਕੁਲੇਟਰ ਇਹ ਕੱਢਦਾ ਹੈ।',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 ਅਪ੍ਰੈਲ 2001 ਤੋਂ ਪਹਿਲਾਂ ਤੋਂ ਰੱਖੇ ਸ਼ੇਅਰਾਂ ਲਈ ਤੁਸੀਂ ਲਾਗਤ ਦੀ ਥਾਂ 1 ਅਪ੍ਰੈਲ 2001 ਦਾ ਮੁੱਲ ਲੈ ਸਕਦੇ ਹੋ (ਧਾਰਾ 90(9)(a))।',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'ਜਾਣਕਾਰੀ, ਸਲਾਹ ਨਹੀਂ। ਅਸਲ ਲਾਗਤ ਅਤੇ ਤਾਰੀਖ਼ਾਂ ਕੰਪਨੀ ਦੀ ਸੂਚਨਾ ਅਤੇ ਤੁਹਾਡੇ ਕੰਟਰੈਕਟ ਨੋਟ ਤੋਂ ਤੈਅ ਹੁੰਦੀਆਂ ਹਨ। ਸ਼ੇਅਰ ਮਿਲਣਾ ਵਿਕਰੀ ਨਹੀਂ: ਲਾਗਤ ਅਤੇ ਤਾਰੀਖ਼ ਵੇਚਣ ਵੇਲੇ ਕੰਮ ਆਉਂਦੀਆਂ ਹਨ।',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 ਬੋਨਸ ਸ਼ੇਅਰ, $4ਸਿਫ਼ਰ$5 ਲਾਗਤ ਉੱਤੇ'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 ਰਾਈਟਸ ਸ਼ੇਅਰ, ਲਾਗਤ $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'ਵੇਚਿਆ ਰਾਈਟਸ ਦਾ ਹੱਕ: ਲਾਗਤ $1ਸਿਫ਼ਰ$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'ਤੁਹਾਡੀ ਲਾਗਤ ਵਿੱਚੋਂ $1$2$3 ਨਵੀਂ ਕੰਪਨੀ ਦੇ ਸ਼ੇਅਰਾਂ ਉੱਤੇ ਜਾਂਦੀ ਹੈ'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'ਤੁਹਾਡੇ ਬੋਨਸ ਸ਼ੇਅਰ $1 ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ, ਜੋ ਅਲਾਟਮੈਂਟ ਦੀ ਤਾਰੀਖ਼ ਹੈ (ਧਾਰਾ 2(101))। ਮੂਲ ਸ਼ੇਅਰ ਆਪਣੀ ਲਾਗਤ ਅਤੇ ਤਾਰੀਖ਼ ਰੱਖਦੇ ਹਨ।'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'ਤੁਹਾਡੇ ਰਾਈਟਸ ਸ਼ੇਅਰ $1 ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ, ਜੋ ਅਲਾਟਮੈਂਟ ਦੀ ਤਾਰੀਖ਼ ਹੈ (ਧਾਰਾ 2(101))। ਮੂਲ ਸ਼ੇਅਰ ਆਪਣੀ ਲਾਗਤ ਅਤੇ ਤਾਰੀਖ਼ ਰੱਖਦੇ ਹਨ।'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'ਹੱਕ ਬਦਲੇ ਮਿਲਿਆ ਪੂਰਾ ਭਾਅ, ਵੇਚਣ ਦਾ ਖ਼ਰਚ ਘਟਾ ਕੇ, ਲਾਭ ਹੈ। ਇਹ $1 ਤੋਂ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ, ਜੋ ਪੇਸ਼ਕਸ਼ ਦੀ ਤਾਰੀਖ਼ ਹੈ (ਧਾਰਾ 2(101))।'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'ਦੋਵੇਂ ਲਾਟ $1 ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ, ਜਦੋਂ ਤੁਸੀਂ ਮੂਲ ਸ਼ੇਅਰ ਖ਼ਰੀਦੇ ਸਨ (ਧਾਰਾ 2(101))। ਦੋਹਾਂ ਦੀ ਲਾਗਤ ਮਿਲ ਕੇ ਤੁਹਾਡੇ ਚੁਕਾਏ $2 ਬਣਦੀ ਹੈ।'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, ਸਿਰਫ਼ ਪੂਰੇ ਸ਼ੇਅਰ'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (ਧਾਰਾ 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (ਧਾਰਾ 73, ਸਾਰਣੀ: ਲੜੀ ਨੰ. 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (ਧਾਰਾ 73, ਸਾਰਣੀ: ਲੜੀ ਨੰ. 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (ਲੜੀ ਨੰ. 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'ਕੰਪਨੀ ਦੀ ਦਿੱਤੀ ਪ੍ਰਤੀਸ਼ਤ ਭਰੋ, $1 ਤੋਂ ਵੱਧ ਅਤੇ $2 ਤੱਕ।'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ਸ਼ੇਅਰ, ਲਾਗਤ $2, $3 ਤੋਂ'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
