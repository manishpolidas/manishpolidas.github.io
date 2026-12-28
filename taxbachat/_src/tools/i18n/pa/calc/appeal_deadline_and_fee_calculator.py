"""pa page pa/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ਅਪੀਲ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਅਤੇ ਫ਼ੀਸ',
    title='ਇਨਕਮ ਟੈਕਸ ਅਪੀਲ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਅਤੇ ਫ਼ੀਸ: ਕਮਿਸ਼ਨਰ (ਅਪੀਲ) ਅਤੇ ਟ੍ਰਿਬਿਊਨਲ' + " | " + C.SITE_NAME,
    desc='ਇਨਕਮ ਟੈਕਸ ਹੁਕਮ ਵਿਰੁੱਧ ਅਪੀਲ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼, ਫ਼ੀਸ, ਫ਼ਾਰਮ (Form 35 / 99 ਜਾਂ Form 36 / 115) ਅਤੇ ਪਹਿਲਾਂ ਭਰਨ ਵਾਲਾ ਟੈਕਸ, ਧਾਰਾ 358 ਅਤੇ 362 ਅਨੁਸਾਰ।',
    blurb='ਇਨਕਮ ਟੈਕਸ ਹੁਕਮ ਵਿਰੁੱਧ ਅਪੀਲ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼, ਫ਼ੀਸ, ਫ਼ਾਰਮ, ਅਤੇ ਅਪੀਲ ਤੋਂ ਪਹਿਲਾਂ ਭਰਨ ਵਾਲਾ ਟੈਕਸ।',
    h1='ਅਪੀਲ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਅਤੇ ਫ਼ੀਸ',
    lede='ਟੈਕਸ ਨਿਰਧਾਰਨ, ਜੁਰਮਾਨੇ ਜਾਂ ਕਿਸੇ ਹੋਰ ਹੁਕਮ ਨੂੰ ਗ਼ਲਤ ਮੰਨਦੇ ਹੋ? ਉਹ ਤੁਹਾਨੂੰ ਕਿਸ ਤਾਰੀਖ਼ ਨੂੰ ਮਿਲਿਆ, ਪਾਓ। ਤੁਹਾਨੂੰ ਅਪੀਲ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼, ਫ਼ੀਸ, ਫ਼ਾਰਮ, ਪਹਿਲੀ ਅਪੀਲ ਤੋਂ ਪਹਿਲਾਂ ਭਰਨ ਵਾਲਾ ਟੈਕਸ, ਅਤੇ ਇਹ ਦਿਸੇਗਾ ਕਿ ਕੀ ਸੋਧ (rectification) ਸੌਖੀ ਰਹੇਗੀ।',
    small='ਤੀਹ ਦਿਨ ਹੁਕਮ ਮਿਲਣ ਦੇ ਅਗਲੇ ਦਿਨ ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ, ਜਿਵੇਂ ਆਮ ਤੌਰ ’ਤੇ ਹੁੰਦਾ ਹੈ; ਛੁੱਟੀ ਵਾਲਾ ਆਖ਼ਰੀ ਦਿਨ ਅੱਗੇ ਨਹੀਂ ਕੀਤਾ ਜਾਂਦਾ। ਇਹ ਸਮਾਂ ਸੀਮਾ ਦੀ ਗਾਈਡ ਹੈ, ਤੁਹਾਡੇ ਕੇਸ ’ਤੇ ਫ਼ੈਸਲਾ ਨਹੀਂ। ' + SHORT,
    secs=[
        ('ਸਮਾਂ ਸੀਮਾ, ਫ਼ੀਸ ਅਤੇ ਫ਼ਾਰਮ', [
            'ਪਹਿਲੀ ਅਪੀਲ: ਕਮਿਸ਼ਨਰ (ਅਪੀਲ) ਜਾਂ ਜੁਆਇੰਟ ਕਮਿਸ਼ਨਰ (ਅਪੀਲ) ਕੋਲ Form 35 / 99 ’ਤੇ (ਨਿਯਮ 167), ਈ-ਫਾਈਲਿੰਗ ਪੋਰਟਲ ’ਤੇ, ਮੰਗ ਨੋਟਿਸ ਜਾਂ ਹੁਕਮ ਮਿਲਣ ਤੋਂ 30 ਦਿਨਾਂ ਵਿੱਚ (ਇਨਕਮ-ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 358(3); ਪੁਰਾਣੀ 249)। ਫ਼ੀਸ (ਧਾਰਾ 358(2)): ਕੁੱਲ ਆਮਦਨ ₹1,00,000 ਤੱਕ ₹250, ₹2,00,000 ਤੱਕ ₹500, ਉਸ ਤੋਂ ਵੱਧ ₹1,000; ਕੁੱਲ ਆਮਦਨ ਬਾਰੇ ਨਾ ਹੋਵੇ ਤਾਂ ₹250।',
            'ਅਪੀਲੀ ਟ੍ਰਿਬਿਊਨਲ: Form 36 / 115 (ਨਿਯਮ 193), ਹੁਕਮ ਮਿਲਣ ਵਾਲੇ ਮਹੀਨੇ ਦੇ ਅੰਤ ਤੋਂ ਦੋ ਮਹੀਨਿਆਂ ਵਿੱਚ (ਧਾਰਾ 362(3); ਪੁਰਾਣੀ 253)। ਫ਼ੀਸ (ਧਾਰਾ 362(6)): ₹500, ₹1,500, ਜਾਂ ਨਿਰਧਾਰਤ ਆਮਦਨ ਦਾ 1%, ਵੱਧ ਤੋਂ ਵੱਧ ₹10,000; ਹੋਰ ਮਾਮਲਿਆਂ ਵਿੱਚ ₹500। ਦੇਰ ਨਾਲ ਅਪੀਲ ਸਿਰਫ਼ ਠੋਸ ਕਾਰਨ ਨਾਲ ਮੰਨੀ ਜਾਂਦੀ ਹੈ (ਧਾਰਾ 358(5), 362(5))।',
        ]),
        ('ਪਹਿਲਾਂ ਟੈਕਸ ਭਰੋ, ਅਤੇ ਮੁਆਫ਼ੀ ਦੀ ਅਰਜ਼ੀ', [
            'ਪਹਿਲੀ ਅਪੀਲ ਤਾਂ ਹੀ ਮੰਨੀ ਜਾਂਦੀ ਹੈ ਜੇ ਆਪਣੀ ਰਿਟਰਨ ਦੀ ਆਮਦਨ ’ਤੇ ਬਣਦਾ ਟੈਕਸ ਭਰ ਦਿੱਤਾ ਹੋਵੇ (ਧਾਰਾ 358(6)(a)); ਰਿਟਰਨ ਨਾ ਹੋਵੇ ਤਾਂ ਬਕਾਇਆ ਅਗਾਊਂ ਟੈਕਸ ਜਿੰਨੀ ਰਕਮ, ਜਿਸ ਤੋਂ ਕਮਿਸ਼ਨਰ (ਅਪੀਲ) ਛੋਟ ਦੇ ਸਕਦੇ ਹਨ (ਧਾਰਾ 358(7))।',
            'ਧਾਰਾ 440 ਅਧੀਨ ਅਪੀਲ ਦੀ ਥਾਂ ਜੁਰਮਾਨੇ ਦੀ ਮੁਆਫ਼ੀ ਮੰਗੀ ਜਾ ਸਕਦੀ ਹੈ (ਵਿੱਤ ਐਕਟ, 2026 ਨੇ ਧਾਰਾ 440 ਬਦਲੀ ਹੈ)। ਅਰਜ਼ੀ ਨਾਮਨਜ਼ੂਰ ਹੋਵੇ ਤਾਂ ਅਰਜ਼ੀ ਤੋਂ ਨਾਮਨਜ਼ੂਰੀ ਤੱਕ ਦੇ ਦਿਨ ਤੀਹ ਦਿਨਾਂ ਵਿੱਚ ਨਹੀਂ ਗਿਣੇ ਜਾਂਦੇ (ਧਾਰਾ 358(4)); ਮਨਜ਼ੂਰ ਹੋਵੇ ਤਾਂ ਅਪੀਲ ਨਹੀਂ ਹੋ ਸਕਦੀ। ਇਹ ਫ਼ੈਸਲਾ ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਨਾਲ ਕਰੋ।',
        ]),
        ('ਸੋਧ ਜਾਂ ਅਪੀਲ?', [
            'ਸੋਧ (rectification) (ਧਾਰਾ 287, ਪੁਰਾਣੀ 154) ਰਿਕਾਰਡ ’ਤੇ ਸਾਫ਼ ਦਿਸਦੀ ਗ਼ਲਤੀ ਠੀਕ ਕਰਦੀ ਹੈ, ਜਿਵੇਂ ਛੁੱਟਿਆ TDS ਕ੍ਰੈਡਿਟ। ਕੋਈ ਫ਼ੀਸ ਨਹੀਂ, ਅਤੇ ਹੁਕਮ ਵਾਲੇ ਵਿੱਤੀ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ ਚਾਰ ਸਾਲ ਤੱਕ ਮੰਗੀ ਜਾ ਸਕਦੀ ਹੈ (ਧਾਰਾ 287(8))।',
            'ਅਪੀਲ ਅਸਹਿਮਤੀ ਲਈ ਹੈ। ਸਾਡੀ ਸਮਝ ਵਿੱਚ ਸੋਧ ਮੰਗਣ ਨਾਲ ਅਪੀਲ ਦਾ ਸਮਾਂ ਨਹੀਂ ਰੁਕਦਾ, ਇਸ ਲਈ ਲੋੜ ਹੋਵੇ ਤਾਂ ਸਮੇਂ ਸਿਰ ਅਪੀਲ ਵੀ ਕਰੋ।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ਹੁਕਮ',
    'Where does the appeal go?':
        'ਅਪੀਲ ਕਿੱਥੇ ਜਾਵੇਗੀ?',
    'Commissioner (Appeals)':
        'ਕਮਿਸ਼ਨਰ (ਅਪੀਲ)',
    'Appellate Tribunal':
        'ਅਪੀਲੀ ਟ੍ਰਿਬਿਊਨਲ',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'ਅਸੈੱਸਿੰਗ ਅਫ਼ਸਰ ਦੇ ਹੁਕਮ ਵਿਰੁੱਧ ਪਹਿਲੀ ਅਪੀਲ ਕਮਿਸ਼ਨਰ (ਅਪੀਲ) ਜਾਂ ਜੁਆਇੰਟ ਕਮਿਸ਼ਨਰ (ਅਪੀਲ) ਕੋਲ ਜਾਂਦੀ ਹੈ। ਉਨ੍ਹਾਂ ਦੇ ਹੁਕਮ ਵਿਰੁੱਧ ਅਪੀਲ ਅਪੀਲੀ ਟ੍ਰਿਬਿਊਨਲ ਕੋਲ ਜਾਂਦੀ ਹੈ।',
    'What is the order?':
        'ਹੁਕਮ ਕਿਸ ਕਿਸਮ ਦਾ ਹੈ?',
    'Assessment or reassessment':
        'ਟੈਕਸ ਨਿਰਧਾਰਨ ਜਾਂ ਮੁੜ-ਨਿਰਧਾਰਨ',
    'Penalty order':
        'ਜੁਰਮਾਨੇ ਦਾ ਹੁਕਮ',
    'Intimation that changed your return':
        'ਸੂਚਨਾ ਜਿਸ ਨੇ ਤੁਹਾਡੀ ਰਿਟਰਨ ਬਦਲੀ',
    'Rectification order':
        'ਸੋਧ (rectification) ਦਾ ਹੁਕਮ',
    'TDS or TCS order':
        'TDS ਜਾਂ TCS ਦਾ ਹੁਕਮ',
    'Other order':
        'ਕੋਈ ਹੋਰ ਹੁਕਮ',
    'Used for an appeal to the Commissioner (Appeals)':
        'ਕਮਿਸ਼ਨਰ (ਅਪੀਲ) ਕੋਲ ਅਪੀਲ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ',
    'Date you received it':
        'ਤੁਹਾਨੂੰ ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'ਨਿਰਧਾਰਨ ਜਾਂ ਜੁਰਮਾਨੇ ਲਈ, ਮੰਗ ਨੋਟਿਸ (notice of demand) ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼; ਕਿਸੇ ਹੋਰ ਹੁਕਮ ਲਈ, ਹੁਕਮ ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼',
    'Check as on':
        'ਇਸ ਤਾਰੀਖ਼ ਨੂੰ ਜਾਂਚੋ',
    'Blank is today':
        'ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਅੱਜ ਦੀ ਤਾਰੀਖ਼',
    'Fee':
        'ਫ਼ੀਸ',
    'Total income in the order':
        'ਹੁਕਮ ਵਿੱਚ ਕੁੱਲ ਆਮਦਨ',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'ਜਿਵੇਂ ਅਸੈੱਸਿੰਗ ਅਫ਼ਸਰ ਨੇ ਕੱਢੀ। ਅਪੀਲ ਕੁੱਲ ਆਮਦਨ ਬਾਰੇ ਨਾ ਹੋਵੇ ਤਾਂ ਖਾਲੀ ਛੱਡੋ',
    'Tax to pay before a first appeal':
        'ਪਹਿਲੀ ਅਪੀਲ ਤੋਂ ਪਹਿਲਾਂ ਭਰਨ ਵਾਲਾ ਟੈਕਸ',
    'Did you file a return for that year?':
        'ਕੀ ਤੁਸੀਂ ਉਸ ਸਾਲ ਦੀ ਰਿਟਰਨ ਭਰੀ ਸੀ?',
    'Tax due on the income in your return':
        'ਤੁਹਾਡੀ ਰਿਟਰਨ ਦੀ ਆਮਦਨ ’ਤੇ ਬਣਦਾ ਟੈਕਸ',
    'Tax on the income you returned, before TDS and other payments':
        'ਤੁਹਾਡੀ ਦੱਸੀ ਆਮਦਨ ’ਤੇ ਟੈਕਸ, TDS ਅਤੇ ਹੋਰ ਭੁਗਤਾਨਾਂ ਤੋਂ ਪਹਿਲਾਂ',
    'Tax already paid for that year':
        'ਉਸ ਸਾਲ ਦਾ ਪਹਿਲਾਂ ਭਰਿਆ ਟੈਕਸ',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, ਅਗਾਊਂ ਟੈਕਸ ਅਤੇ ਸਵੈ-ਨਿਰਧਾਰਨ ਟੈਕਸ',
    'Waiver application (section 440)':
        'ਮੁਆਫ਼ੀ ਦੀ ਅਰਜ਼ੀ (ਧਾਰਾ 440)',
    'Date you applied for the waiver':
        'ਮੁਆਫ਼ੀ ਲਈ ਅਰਜ਼ੀ ਦੀ ਤਾਰੀਖ਼',
    'Date the rejection reached you':
        'ਨਾਮਨਜ਼ੂਰੀ ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼',
    'Blank if there is no decision yet':
        'ਅਜੇ ਫ਼ੈਸਲਾ ਨਾ ਹੋਇਆ ਹੋਵੇ ਤਾਂ ਖਾਲੀ ਛੱਡੋ',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'ਸਿਰਫ਼ ਤਾਂ, ਜੇ ਤੁਸੀਂ ਅਸੈੱਸਿੰਗ ਅਫ਼ਸਰ ਤੋਂ ਜੁਰਮਾਨੇ ਦੀ ਮੁਆਫ਼ੀ ਮੰਗੀ ਹੋਵੇ',
    'Your appeal':
        'ਤੁਹਾਡੀ ਅਪੀਲ',
    'Enter the date you received the order.':
        'ਹੁਕਮ ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼ ਪਾਓ।',
    'Check the dates.':
        'ਤਾਰੀਖ਼ਾਂ ਜਾਂਚੋ।',
    'Enter the date you applied for the waiver as well.':
        'ਮੁਆਫ਼ੀ ਦੀ ਅਰਜ਼ੀ ਦੀ ਤਾਰੀਖ਼ ਵੀ ਪਾਓ।',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'ਤਾਰੀਖ਼ਾਂ ਜਾਂਚੋ: ਮੁਆਫ਼ੀ ਦੀ ਅਰਜ਼ੀ ਹੁਕਮ ਤੋਂ ਬਾਅਦ ਆਉਂਦੀ ਹੈ, ਅਤੇ ਨਾਮਨਜ਼ੂਰੀ ਅਰਜ਼ੀ ਤੋਂ ਬਾਅਦ।',
    'Amounts can’t be below zero.':
        'ਰਕਮਾਂ ਸਿਫ਼ਰ ਤੋਂ ਘੱਟ ਨਹੀਂ ਹੋ ਸਕਦੀਆਂ।',
    'Appeal not about total income':
        'ਅਪੀਲ ਕੁੱਲ ਆਮਦਨ ਬਾਰੇ ਨਹੀਂ',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'ਤੁਹਾਡੀ ਮੁਆਫ਼ੀ ਦੀ ਅਰਜ਼ੀ ਤੀਹ ਦਿਨ ਪੂਰੇ ਹੋਣ ਤੋਂ ਬਾਅਦ ਦਿੱਤੀ ਗਈ, ਇਸ ਲਈ ਕੋਈ ਸਮਾਂ ਨਹੀਂ ਛੱਡਿਆ ਜਾਂਦਾ।',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'ਧਾਰਾ 440 ਦੀ ਮੁਆਫ਼ੀ ਦੀ ਅਰਜ਼ੀ ਸਿਰਫ਼ ਨਿਰਧਾਰਨ ਜਾਂ ਜੁਰਮਾਨੇ ਦੇ ਹੁਕਮ ’ਤੇ ਸਮਾਂ ਰੋਕਦੀ ਹੈ, ਇਸ ਲਈ ਉਸ ਦੀਆਂ ਤਾਰੀਖ਼ਾਂ ਇੱਥੇ ਨਹੀਂ ਲਈਆਂ ਗਈਆਂ।',
    'Time paused while your waiver application is pending':
        'ਮੁਆਫ਼ੀ ਦੀ ਅਰਜ਼ੀ ਬਕਾਇਆ ਹੈ, ਤਦ ਤੱਕ ਸਮਾਂ ਰੁਕਿਆ ਹੈ',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'ਜੇ ਅਰਜ਼ੀ ਨਾਮਨਜ਼ੂਰ ਹੋਈ, ਤਾਂ ਬਾਕੀ ਦਿਨ ਨਾਮਨਜ਼ੂਰੀ ਮਿਲਣ ਦੇ ਅਗਲੇ ਦਿਨ ਤੋਂ ਮੁੜ ਗਿਣੇ ਜਾਣਗੇ (ਧਾਰਾ 358(4))।',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ਈ-ਫਾਈਲਿੰਗ ਪੋਰਟਲ ’ਤੇ ਕਮਿਸ਼ਨਰ (ਅਪੀਲ) ਕੋਲ Form 35 / 99 ਭਰੋ।',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'ਅਪੀਲੀ ਟ੍ਰਿਬਿਊਨਲ ਕੋਲ Form 36 / 115 ਭਰੋ।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'ਦੇਰੀ ਮੁਆਫ਼ ਕਰਨ ਦੀ ਬੇਨਤੀ ਨਾਲ ਤੁਸੀਂ ਅਜੇ ਵੀ ਅਪੀਲ ਕਰ ਸਕਦੇ ਹੋ। ਇਹ ਸਿਰਫ਼ ਠੋਸ ਕਾਰਨ ਹੋਣ ’ਤੇ ਮੰਨੀ ਜਾਂਦੀ ਹੈ (ਧਾਰਾ 358(5))।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'ਦੇਰੀ ਮੁਆਫ਼ ਕਰਨ ਦੀ ਬੇਨਤੀ ਨਾਲ ਤੁਸੀਂ ਅਜੇ ਵੀ ਅਪੀਲ ਕਰ ਸਕਦੇ ਹੋ। ਇਹ ਸਿਰਫ਼ ਠੋਸ ਕਾਰਨ ਹੋਣ ’ਤੇ ਮੰਨੀ ਜਾਂਦੀ ਹੈ (ਧਾਰਾ 362(5))।',
    'Appeal to':
        'ਅਪੀਲ ਕਿਸ ਕੋਲ',
    'Form':
        'ਫ਼ਾਰਮ',
    'Time limit':
        'ਸਮਾਂ ਸੀਮਾ',
    '30 days, section 358(3)':
        '30 ਦਿਨ, ਧਾਰਾ 358(3)',
    'Two months, section 362(3)':
        'ਦੋ ਮਹੀਨੇ, ਧਾਰਾ 362(3)',
    'Days left once the rejection reaches you':
        'ਨਾਮਨਜ਼ੂਰੀ ਮਿਲਣ ਤੋਂ ਬਾਅਦ ਬਾਕੀ ਦਿਨ',
    'Last date':
        'ਆਖ਼ਰੀ ਤਾਰੀਖ਼',
    'Days left':
        'ਬਾਕੀ ਦਿਨ',
    'Days late':
        'ਦੇਰੀ ਦੇ ਦਿਨ',
    'Waiver application days left out (section 358(4))':
        'ਮੁਆਫ਼ੀ ਦੀ ਅਰਜ਼ੀ ਦੇ ਛੱਡੇ ਦਿਨ (ਧਾਰਾ 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'ਮੁਆਫ਼ੀ ਦੀ ਅਰਜ਼ੀ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ (ਧਾਰਾ 440(2))',
    'Appeal fee':
        'ਅਪੀਲ ਫ਼ੀਸ',
    'Pay before filing (section 358(6))':
        'ਅਪੀਲ ਤੋਂ ਪਹਿਲਾਂ ਭਰੋ (ਧਾਰਾ 358(6))',
    'Advance tax due':
        'ਬਕਾਇਆ ਅਗਾਊਂ ਟੈਕਸ',
    'Rectification open until (section 287(8))':
        'ਸੋਧ ਇਸ ਤਾਰੀਖ਼ ਤੱਕ ਖੁੱਲ੍ਹੀ (ਧਾਰਾ 287(8))',
    'Form 35 / 99':
        'ਫ਼ਾਰਮ 35 / 99',
    'Form 36 / 115':
        'ਫ਼ਾਰਮ 36 / 115',
    'As you entered':
        'ਜਿਵੇਂ ਤੁਸੀਂ ਪਾਇਆ',
    'Less tax already paid':
        'ਘਟਾਓ: ਪਹਿਲਾਂ ਭਰਿਆ ਟੈਕਸ',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, ਅਗਾਊਂ ਅਤੇ ਸਵੈ-ਨਿਰਧਾਰਨ ਟੈਕਸ',
    'Pay before filing':
        'ਅਪੀਲ ਤੋਂ ਪਹਿਲਾਂ ਭਰੋ',
    'Not less than zero':
        'ਸਿਫ਼ਰ ਤੋਂ ਘੱਟ ਨਹੀਂ',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'ਤੁਸੀਂ ਰਿਟਰਨ ਨਹੀਂ ਭਰੀ, ਇਸ ਲਈ ਅਪੀਲ ਤੋਂ ਪਹਿਲਾਂ ਉਸ ਸਾਲ ਦੇ ਬਕਾਇਆ ਅਗਾਊਂ ਟੈਕਸ ਜਿੰਨੀ ਰਕਮ ਭਰੋ, ਜਾਂ ਕਮਿਸ਼ਨਰ (ਅਪੀਲ) ਤੋਂ ਛੋਟ ਮੰਗੋ (ਧਾਰਾ 358(7))।',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'ਸੋਧ ਰਿਕਾਰਡ ’ਤੇ ਸਾਫ਼ ਦਿਸਦੀ ਗ਼ਲਤੀ ਲਈ ਹੈ, ਅਤੇ ਚਾਰ ਸਾਲ ਉਸ ਵਿੱਤੀ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ ਜਿਸ ਵਿੱਚ ਹੁਕਮ ਹੋਇਆ: ਉੱਪਰਲੀ ਤਾਰੀਖ਼ ਉਸ ਨੂੰ ਹੁਕਮ ਮਿਲਣ ਵਾਲਾ ਸਾਲ ਮੰਨਦੀ ਹੈ।',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'ਤੀਹ ਦਿਨ ਜਾਂ ਦੋ ਮਹੀਨੇ ਹੁਕਮ ਮਿਲਣ ਦੇ ਅਗਲੇ ਦਿਨ ਤੋਂ ਗਿਣੇ ਗਏ ਹਨ। ਆਖ਼ਰੀ ਦਿਨ ਐਤਵਾਰ ਜਾਂ ਛੁੱਟੀ ਹੋਵੇ ਤਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਅਪੀਲ ਕਰੋ।',
    'Before you file':
        'ਅਪੀਲ ਤੋਂ ਪਹਿਲਾਂ',
    'Keep the order, the notice of demand and the date each reached you.':
        'ਹੁਕਮ, ਮੰਗ ਨੋਟਿਸ ਅਤੇ ਹਰ ਇੱਕ ਦੇ ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼ ਸੰਭਾਲ ਕੇ ਰੱਖੋ।',
    'Pay the tax on your own return first, and keep the challan.':
        'ਪਹਿਲਾਂ ਆਪਣੀ ਰਿਟਰਨ ਦਾ ਟੈਕਸ ਭਰੋ, ਅਤੇ ਚਲਾਨ ਰੱਖੋ।',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'ਕਮਿਸ਼ਨਰ (ਅਪੀਲ) ਦਾ ਹੁਕਮ ਅਤੇ ਆਪਣੀ Form 35 / 99 ਵਾਲੀ ਅਪੀਲ ਰੱਖੋ।',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'ਅਪੀਲ ਦੇ ਆਧਾਰ (grounds of appeal) ਲਿਖੋ: ਜਿਸ ਗੱਲ ਨਾਲ ਅਸਹਿਮਤ ਹੋ, ਹਰ ਇੱਕ ਵੱਖਰੀ ਲਾਈਨ ਵਿੱਚ।',
    'Value':
        'ਮੁੱਲ',
    'Notice explainer':
        'ਨੋਟਿਸ ਸਮਝੋ',
    'Revised return checker':
        'ਸੋਧੀ ਰਿਟਰਨ ਜਾਂਚ',
    'Intimation checker':
        'ਸੂਚਨਾ (intimation) ਜਾਂਚ',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ਅਪੀਲ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ਅਪੀਲ ਦਾ ਸਮਾਂ $1$2$3 ਨੂੰ ਖ਼ਤਮ ਹੋ ਗਿਆ'),
    ('^(\\d+) days?$',
     '$1 ਦਿਨ'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'ਕੁੱਲ ਆਮਦਨ $1 ਤੱਕ'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'ਕੁੱਲ ਆਮਦਨ $1 ਤੋਂ ਵੱਧ'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'ਕੁੱਲ ਆਮਦਨ ਦਾ $1, ਵੱਧ ਤੋਂ ਵੱਧ $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'ਕੁੱਲ ਆਮਦਨ ਦਾ $1, ਅਗਲੇ ਪੂਰੇ ਰੁਪਏ ਤੱਕ'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ਟ੍ਰਿਬਿਊਨਲ ਤੋਂ ਮੰਗ ’ਤੇ ਰੋਕ (stay of demand) ਮੰਗਣ ਦੀ ਫ਼ੀਸ $1 ਹੋਰ ਹੈ (ਧਾਰਾ 362(8))। ਧਾਰਾ 358(6) ਅਨੁਸਾਰ ਅਪੀਲ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੀ ਰਿਟਰਨ ਦਾ ਟੈਕਸ ਭਰਨਾ ਪੈਂਦਾ ਹੈ: ਇਹ ਪਹਿਲੀ ਅਪੀਲ ਵੇਲੇ ਹੋ ਗਿਆ ਸੀ।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 ਫ਼ੀਸ ਭਰੋ ਅਤੇ ਈ-ਫਾਈਲਿੰਗ ਪੋਰਟਲ ’ਤੇ Form 35 / 99 ਭਰੋ।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 ਫ਼ੀਸ ਭਰੋ ਅਤੇ ਟ੍ਰਿਬਿਊਨਲ ਕੋਲ Form 36 / 115 ਭਰੋ।'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'ਕੀ ਨੋਟਿਸ ਸਮੇਂ ਸਿਰ ਆਇਆ?'})
# ---- END round-64 tax-time-limits-checker
