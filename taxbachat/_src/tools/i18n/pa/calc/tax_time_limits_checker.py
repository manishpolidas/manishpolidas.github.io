"""pa page pa/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='ਟੈਕਸ ਨੋਟਿਸ ਦੀ ਸਮਾਂ ਸੀਮਾ ਜਾਂਚ',
    title='ਕੀ ਆਮਦਨ ਕਰ ਨੋਟਿਸ ਸਮੇਂ ਸਿਰ ਆਇਆ? 2025 ਦੇ ਐਕਟ ਦੀਆਂ ਸਮਾਂ ਸੀਮਾਵਾਂ' + " | " + C.SITE_NAME,
    desc='ਜਾਂਚੋ ਕਿ ਸੂਚਨਾ, ਪੜਤਾਲ (scrutiny) ਦਾ ਨੋਟਿਸ, ਮੁੜ-ਨਿਰਧਾਰਨ ਦਾ ਨੋਟਿਸ ਜਾਂ ਸੋਧ ਸਮੇਂ ਸਿਰ ਆਈ ਜਾਂ ਨਹੀਂ: ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 270, 282 ਅਤੇ 287।',
    blurb='ਕੀ ਨੋਟਿਸ ਸਮੇਂ ਸਿਰ ਹੈ? ਸੂਚਨਾ, ਪੜਤਾਲ ਦੇ ਨੋਟਿਸ, ਮੁੜ-ਨਿਰਧਾਰਨ ਦੇ ਨੋਟਿਸ ਅਤੇ ਸੋਧ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼।',
    h1='ਟੈਕਸ ਨੋਟਿਸ ਦੀ ਸਮਾਂ ਸੀਮਾ ਜਾਂਚ',
    lede='ਸੂਚਨਾ (intimation), ਪੜਤਾਲ (scrutiny) ਦਾ ਨੋਟਿਸ, ਛੁੱਟੀ ਆਮਦਨ (escaped income) ਦਾ ਨੋਟਿਸ ਜਾਂ ਸੋਧ ਦਾ ਹੁਕਮ ਮਿਲਿਆ ਹੈ? ਟੈਕਸ ਸਾਲ, ਰਿਟਰਨ ਭਰਨ ਦੀ ਤਾਰੀਖ਼ ਅਤੇ ਨੋਟਿਸ ਦੀ ਤਾਰੀਖ਼ ਪਾਓ। ਹਰ ਕਦਮ ਲਈ ਐਕਟ ਵੱਲੋਂ ਦਿੱਤੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਦਿਸੇਗੀ, ਅਤੇ ਇਹ ਕਿ ਤੁਹਾਡਾ ਨੋਟਿਸ ਉਸ ਦੇ ਅੰਦਰ ਆਇਆ ਜਾਂ ਨਹੀਂ।',
    small='ਟੈਕਸ ਸਾਲ 2026-27 ਤੋਂ ਅੱਗੇ ਲਈ ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਦੀਆਂ ਸਮਾਂ ਸੀਮਾਵਾਂ ਕੱਢਦਾ ਹੈ। ਕਿਸੇ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ ਚਾਰ ਸਾਲ 31 ਮਾਰਚ ਨੂੰ, ਅਤੇ ਚਾਰ ਸਾਲ ਤਿੰਨ ਮਹੀਨੇ 30 ਜੂਨ ਨੂੰ ਪੂਰੇ ਮੰਨੇ ਗਏ ਹਨ। ਇਹ ਐਕਟ ਦੀ ਸਾਡੀ ਸਮਝ ਹੈ, ਤੁਹਾਡੇ ਮਾਮਲੇ ਦਾ ਫ਼ੈਸਲਾ ਨਹੀਂ। ' + SHORT,
    secs=[
        ('ਸਮਾਂ ਸੀਮਾਵਾਂ', [
            'ਪ੍ਰੋਸੈਸਿੰਗ ਤੋਂ ਬਾਅਦ ਸੂਚਨਾ: ਜਿਸ ਵਿੱਤੀ ਸਾਲ ਵਿੱਚ ਰਿਟਰਨ ਭਰੀ, ਉਸ ਦੇ ਅੰਤ ਤੋਂ ਨੌਂ ਮਹੀਨੇ (ਧਾਰਾ 270(4); ਪੁਰਾਣੀ 143(1))। ਪੜਤਾਲ (scrutiny) ਦਾ ਨੋਟਿਸ: ਉਸੇ ਵਿੱਤੀ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ ਤਿੰਨ ਮਹੀਨੇ (ਧਾਰਾ 270(9); ਪੁਰਾਣੀ 143(2))।',
            'ਕਾਰਨ ਦੱਸੋ ਨੋਟਿਸ: ਟੈਕਸ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ ਚਾਰ ਸਾਲ; ਛੁੱਟੀ ਆਮਦਨ ₹50 ਲੱਖ ਜਾਂ ਵੱਧ ਹੋਵੇ ਤਾਂ ਛੇ ਸਾਲ (ਧਾਰਾ 282(2); ਪੁਰਾਣੀ 148A)। ਛੁੱਟੀ ਆਮਦਨ ਦਾ ਨੋਟਿਸ: ਚਾਰ ਸਾਲ ਤਿੰਨ ਮਹੀਨੇ, ਜਾਂ ₹50 ਲੱਖ ਜਾਂ ਵੱਧ ਉੱਤੇ ਛੇ ਸਾਲ ਤਿੰਨ ਮਹੀਨੇ (ਧਾਰਾ 282(1); ਪੁਰਾਣੀ 148)। ਟੈਕਸ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ ਇੱਕ ਸਾਲ ਦੇ ਅੰਦਰ ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਨੋਟਿਸ ਨਹੀਂ (ਧਾਰਾ 282(3))।',
            'ਸੋਧ (rectification): ਜਿਸ ਵਿੱਤੀ ਸਾਲ ਵਿੱਚ ਹੁਕਮ ਜਾਂ ਸੂਚਨਾ ਪਾਸ ਹੋਈ, ਉਸ ਦੇ ਅੰਤ ਤੋਂ ਚਾਰ ਸਾਲ (ਧਾਰਾ 287(8); ਪੁਰਾਣੀ 154)।',
        ]),
        ('ਭਰੋਸਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ', [
            'ਇਹ ਪੰਨਾ ਟੈਕਸ ਸਾਲ 2026-27 ਤੋਂ ਅੱਗੇ ਲਈ ਹੈ। ਪਹਿਲੇ ਸਾਲਾਂ ਲਈ ਆਮਦਨ ਕਰ ਐਕਟ, 1961 ਅਤੇ 2025 ਦੇ ਐਕਟ ਦੇ ਤਬਦੀਲੀ ਵਾਲੇ ਨਿਯਮ (ਧਾਰਾ 536) ਤੈਅ ਕਰਦੇ ਹਨ: ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਤੋਂ ਜਾਂਚ ਕਰਵਾਓ।',
            'ਅਪੀਲ ਜਾਂ ਅਦਾਲਤ ਦੇ ਹੁਕਮ, ਜਾਂ ਮਨਜ਼ੂਰੀ ਪੈਨਲ (Approving Panel) ਦੀਆਂ ਹਦਾਇਤਾਂ ਲਾਗੂ ਕਰਨ ਲਈ ਨੋਟਿਸ ਕਦੇ ਵੀ ਆ ਸਕਦਾ ਹੈ (ਧਾਰਾ 283, ਵਿੱਤ ਐਕਟ, 2026 ਨੇ ਬਦਲੀ)।',
            'ਆਖ਼ਰੀ ਦਿਨ ਕਿਵੇਂ ਗਿਣਿਆ ਜਾਵੇ, ਨੋਟਿਸ ਦੀ ਕਿਹੜੀ ਤਾਰੀਖ਼ ਮੰਨੀ ਜਾਵੇ, ਅਤੇ ਦੇਰ ਨਾਲ ਆਇਆ ਨੋਟਿਸ ਨਾਜਾਇਜ਼ ਹੈ ਜਾਂ ਨਹੀਂ, ਇਹ ਅਦਾਲਤਾਂ ਤੈਅ ਕਰਦੀਆਂ ਹਨ। ਤਾਰੀਖ਼ ਨੇੜੇ ਹੋਵੇ ਤਾਂ ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਨੂੰ ਮਿਲੋ, ਅਤੇ ਜਵਾਬ ਫਿਰ ਵੀ ਸਮੇਂ ਸਿਰ ਦਿਓ।',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'ਟੈਕਸ ਸਾਲ ਅਤੇ ਤੁਹਾਡੀ ਰਿਟਰਨ',
    'Before 2026-27':
        '2026-27 ਤੋਂ ਪਹਿਲਾਂ',
    'The year the income was earned':
        'ਉਹ ਸਾਲ ਜਿਸ ਵਿੱਚ ਆਮਦਨ ਹੋਈ',
    'Date you filed the return':
        'ਰਿਟਰਨ ਭਰਨ ਦੀ ਤਾਰੀਖ਼',
    'Blank if you have not filed':
        'ਨਹੀਂ ਭਰੀ ਤਾਂ ਖ਼ਾਲੀ ਛੱਡੋ',
    'The notice or order':
        'ਨੋਟਿਸ ਜਾਂ ਹੁਕਮ',
    'What did you get?':
        'ਤੁਹਾਨੂੰ ਕੀ ਮਿਲਿਆ?',
    'Nothing yet: show the dates':
        'ਅਜੇ ਕੁਝ ਨਹੀਂ: ਤਾਰੀਖ਼ਾਂ ਦਿਖਾਓ',
    'Intimation after processing (section 270(1))':
        'ਪ੍ਰੋਸੈਸਿੰਗ ਤੋਂ ਬਾਅਦ ਸੂਚਨਾ (ਧਾਰਾ 270(1))',
    'Scrutiny notice (section 270(8))':
        'ਪੜਤਾਲ (scrutiny) ਦਾ ਨੋਟਿਸ (ਧਾਰਾ 270(8))',
    'Notice to show cause (section 281)':
        'ਕਾਰਨ ਦੱਸੋ ਨੋਟਿਸ (ਧਾਰਾ 281)',
    'Notice about escaped income (section 280)':
        'ਛੁੱਟੀ ਆਮਦਨ ਦਾ ਨੋਟਿਸ (ਧਾਰਾ 280)',
    'Rectification order (section 287)':
        'ਸੋਧ (rectification) ਦਾ ਹੁਕਮ (ਧਾਰਾ 287)',
    'Date on the notice or order':
        'ਨੋਟਿਸ ਜਾਂ ਹੁਕਮ ਦੀ ਤਾਰੀਖ਼',
    'For a scrutiny notice, the date it was served on you':
        'ਪੜਤਾਲ ਦੇ ਨੋਟਿਸ ਲਈ, ਉਹ ਤਾਰੀਖ਼ ਜਦੋਂ ਇਹ ਤੁਹਾਨੂੰ ਮਿਲਿਆ',
    'Escaped income named in the notice':
        'ਨੋਟਿਸ ਵਿੱਚ ਦੱਸੀ ਛੁੱਟੀ ਆਮਦਨ',
    'Blank if the notice does not say':
        'ਨੋਟਿਸ ਵਿੱਚ ਨਾ ਲਿਖੀ ਹੋਵੇ ਤਾਂ ਖ਼ਾਲੀ ਛੱਡੋ',
    'Rectification':
        'ਸੋਧ (rectification)',
    'Date of the order or intimation being corrected':
        'ਜਿਸ ਹੁਕਮ ਜਾਂ ਸੂਚਨਾ ਨੂੰ ਸੋਧਿਆ ਜਾ ਰਿਹਾ ਹੈ, ਉਸ ਦੀ ਤਾਰੀਖ਼',
    'Only for a rectification order':
        'ਸਿਰਫ਼ ਸੋਧ ਦੇ ਹੁਕਮ ਲਈ',
    'Time limits':
        'ਸਮਾਂ ਸੀਮਾਵਾਂ',
    'Pick the tax year to see the time limits.':
        'ਸਮਾਂ ਸੀਮਾਵਾਂ ਦੇਖਣ ਲਈ ਟੈਕਸ ਸਾਲ ਚੁਣੋ।',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'ਇਹ ਪੰਨਾ ਟੈਕਸ ਸਾਲ 2026-27 ਤੋਂ ਅੱਗੇ ਲਈ ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਦੀਆਂ ਸਮਾਂ ਸੀਮਾਵਾਂ ਕੱਢਦਾ ਹੈ। ਪਹਿਲੇ ਸਾਲ ਲਈ ਪੁਰਾਣੇ ਐਕਟ ਦੀਆਂ ਸੀਮਾਵਾਂ ਅਤੇ 2025 ਦੇ ਐਕਟ ਦੇ ਤਬਦੀਲੀ ਵਾਲੇ ਨਿਯਮ (ਧਾਰਾ 536) ਤੈਅ ਕਰਦੇ ਹਨ: ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਤੋਂ ਜਾਂਚ ਕਰਵਾਓ।',
    'Pick the tax year.':
        'ਟੈਕਸ ਸਾਲ ਚੁਣੋ।',
    'Check the dates.':
        'ਤਾਰੀਖ਼ਾਂ ਜਾਂਚੋ।',
    'Amounts can’t be below zero.':
        'ਰਕਮਾਂ ਸਿਫ਼ਰ ਤੋਂ ਘੱਟ ਨਹੀਂ ਹੋ ਸਕਦੀਆਂ।',
    'Check the filing date: a return is filed after its tax year ends.':
        'ਰਿਟਰਨ ਭਰਨ ਦੀ ਤਾਰੀਖ਼ ਜਾਂਚੋ: ਰਿਟਰਨ ਟੈਕਸ ਸਾਲ ਖ਼ਤਮ ਹੋਣ ਤੋਂ ਬਾਅਦ ਭਰੀ ਜਾਂਦੀ ਹੈ।',
    'Enter the date on the notice or order.':
        'ਨੋਟਿਸ ਜਾਂ ਹੁਕਮ ਦੀ ਤਾਰੀਖ਼ ਪਾਓ।',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'ਰਿਟਰਨ ਭਰਨ ਦੀ ਤਾਰੀਖ਼ ਪਾਓ: ਸੂਚਨਾ ਅਤੇ ਪੜਤਾਲ ਦੇ ਨੋਟਿਸ ਦੀ ਸਮਾਂ ਸੀਮਾ ਉੱਥੋਂ ਹੀ ਗਿਣੀ ਜਾਂਦੀ ਹੈ।',
    'Enter the date of the order or intimation being corrected.':
        'ਜਿਸ ਹੁਕਮ ਜਾਂ ਸੂਚਨਾ ਨੂੰ ਸੋਧਿਆ ਜਾ ਰਿਹਾ ਹੈ, ਉਸ ਦੀ ਤਾਰੀਖ਼ ਪਾਓ।',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'ਤਾਰੀਖ਼ਾਂ ਜਾਂਚੋ: ਨੋਟਿਸ ਰਿਟਰਨ ਤੋਂ ਬਾਅਦ ਆਉਂਦਾ ਹੈ, ਅਤੇ ਸੋਧ ਉਸ ਹੁਕਮ ਤੋਂ ਬਾਅਦ ਜਿਸ ਨੂੰ ਉਹ ਸੋਧਦੀ ਹੈ।',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'ਧਾਰਾ 270(4): ਜਿਸ ਵਿੱਤੀ ਸਾਲ ਵਿੱਚ ਰਿਟਰਨ ਭਰੀ ਗਈ, ਉਸ ਦੇ ਅੰਤ ਤੋਂ ਨੌਂ ਮਹੀਨਿਆਂ ਬਾਅਦ ਕੋਈ ਸੂਚਨਾ ਨਹੀਂ।',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'ਧਾਰਾ 270(9): ਜਿਸ ਵਿੱਤੀ ਸਾਲ ਵਿੱਚ ਰਿਟਰਨ ਭਰੀ ਗਈ, ਉਸ ਦੇ ਅੰਤ ਤੋਂ ਤਿੰਨ ਮਹੀਨਿਆਂ ਬਾਅਦ ਪੜਤਾਲ ਦਾ ਕੋਈ ਨੋਟਿਸ ਨਹੀਂ।',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'ਧਾਰਾ 287(8): ਸੋਧੇ ਜਾ ਰਹੇ ਹੁਕਮ ਜਾਂ ਸੂਚਨਾ ਦੇ ਵਿੱਤੀ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ ਚਾਰ ਸਾਲ ਬਾਅਦ ਕੋਈ ਸੋਧ ਨਹੀਂ।',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'ਹਰ ਕਦਮ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼, ਜਿਵੇਂ ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਤੈਅ ਕਰਦਾ ਹੈ।',
    'Days to spare':
        'ਬਾਕੀ ਦਿਨ',
    'Days after the last date':
        'ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੋਂ ਬਾਅਦ ਦੇ ਦਿਨ',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'ਨੋਟਿਸ ਤੁਹਾਡੀ ਰਿਟਰਨ ਲਈ ਸਭ ਤੋਂ ਪਹਿਲੀ ਜੋ ਤਾਰੀਖ਼ ਦੇ ਸਕਦਾ ਹੈ (ਧਾਰਾ 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'ਨੋਟਿਸ ਤੁਹਾਡੀ ਰਿਟਰਨ ਲਈ ਸਭ ਤੋਂ ਆਖ਼ਰੀ ਜੋ ਤਾਰੀਖ਼ ਦੇ ਸਕਦਾ ਹੈ (ਧਾਰਾ 280(1)(c))',
    'Needs the filing date':
        'ਰਿਟਰਨ ਭਰਨ ਦੀ ਤਾਰੀਖ਼ ਚਾਹੀਦੀ ਹੈ',
    'Intimation after processing, last date (section 270(4))':
        'ਪ੍ਰੋਸੈਸਿੰਗ ਤੋਂ ਬਾਅਦ ਸੂਚਨਾ, ਆਖ਼ਰੀ ਤਾਰੀਖ਼ (ਧਾਰਾ 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'ਪੜਤਾਲ ਦਾ ਨੋਟਿਸ, ਆਖ਼ਰੀ ਤਾਰੀਖ਼ (ਧਾਰਾ 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'ਕਾਰਨ ਦੱਸੋ ਜਾਂ ਛੁੱਟੀ ਆਮਦਨ ਦਾ ਨੋਟਿਸ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਨਹੀਂ (ਧਾਰਾ 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'ਕਾਰਨ ਦੱਸੋ ਨੋਟਿਸ, ਆਖ਼ਰੀ ਤਾਰੀਖ਼ (ਧਾਰਾ 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'ਕਾਰਨ ਦੱਸੋ ਨੋਟਿਸ, ਵੱਡੀ ਛੁੱਟੀ ਆਮਦਨ (ਧਾਰਾ 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'ਛੁੱਟੀ ਆਮਦਨ ਦਾ ਨੋਟਿਸ, ਆਖ਼ਰੀ ਤਾਰੀਖ਼ (ਧਾਰਾ 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'ਛੁੱਟੀ ਆਮਦਨ ਦਾ ਨੋਟਿਸ, ਵੱਡੀ ਛੁੱਟੀ ਆਮਦਨ (ਧਾਰਾ 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'ਸੋਧ, ਆਖ਼ਰੀ ਤਾਰੀਖ਼ (ਧਾਰਾ 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'ਰਿਟਰਨ ਭਰਨ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਬਿਨਾਂ ਸੂਚਨਾ ਅਤੇ ਪੜਤਾਲ ਦੇ ਨੋਟਿਸ ਦੀ ਸਮਾਂ ਸੀਮਾ ਨਹੀਂ ਕੱਢੀ ਜਾ ਸਕਦੀ।',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'ਅਪੀਲ ਜਾਂ ਅਦਾਲਤ ਦੇ ਹੁਕਮ, ਜਾਂ ਮਨਜ਼ੂਰੀ ਪੈਨਲ (Approving Panel) ਦੀਆਂ ਹਦਾਇਤਾਂ ਲਾਗੂ ਕਰਨ ਲਈ ਨੋਟਿਸ ਬਾਅਦ ਵਿੱਚ ਵੀ ਆ ਸਕਦਾ ਹੈ (ਧਾਰਾ 283, ਵਿੱਤ ਐਕਟ, 2026 ਨੇ ਬਦਲੀ)।',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'ਜੇ ਨੋਟਿਸ ਜਾਂ ਹੁਕਮ ਸਮਾਂ ਸੀਮਾ ਤੋਂ ਬਾਹਰ ਆਇਆ ਹੈ, ਤਾਂ ਜਵਾਬ ਵਿੱਚ ਇਹ ਲਿਖੋ, ਅਤੇ ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਨੂੰ ਦਿਖਾਓ: ਇਹ ਪੰਨਾ ਐਕਟ ਦੀ ਸਮਝ ਹੈ, ਤੁਹਾਡੇ ਮਾਮਲੇ ਦਾ ਫ਼ੈਸਲਾ ਨਹੀਂ।',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'ਐਕਟ ਦੀ ਸਾਡੀ ਸਮਝ ਮੁਤਾਬਕ ਗਿਣਿਆ: ਟੈਕਸ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ ਚਾਰ ਸਾਲ 31 ਮਾਰਚ ਨੂੰ, ਚਾਰ ਸਾਲ ਤਿੰਨ ਮਹੀਨੇ 30 ਜੂਨ ਨੂੰ ਪੂਰੇ ਹੁੰਦੇ ਹਨ। ਪੜਤਾਲ ਦੇ ਨੋਟਿਸ ਵਿੱਚ ਐਕਟ ਉਹ ਦਿਨ ਗਿਣਦਾ ਹੈ ਜਦੋਂ ਨੋਟਿਸ ਤੁਹਾਨੂੰ ਮਿਲਿਆ; ਬਾਕੀਆਂ ਵਿੱਚ ਉਹ ਦਿਨ ਜਦੋਂ ਇਹ ਜਾਰੀ ਜਾਂ ਪਾਸ ਹੋਇਆ।',
    'Value':
        'ਮੁੱਲ',
    'Notice explainer':
        'ਨੋਟਿਸ ਸਮਝੋ',
    'Appeal deadline and fee calculator':
        'ਅਪੀਲ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਅਤੇ ਫ਼ੀਸ',
    'Intimation checker':
        'ਸੂਚਨਾ (intimation) ਜਾਂਚ',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'ਟੈਕਸ ਸਾਲ $1$2$3 ਦੀਆਂ ਸਮਾਂ ਸੀਮਾਵਾਂ'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'ਸਮਾਂ ਸੀਮਾ ਦੇ ਅੰਦਰ, ਜੋ $1$2$3 ਤੱਕ ਹੈ'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'ਸਮਾਂ ਸੀਮਾ ਤੋਂ ਬਾਅਦ, ਜੋ $1$2$3 ਨੂੰ ਖ਼ਤਮ ਹੋਈ'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'ਸਮੇਂ ਸਿਰ, ਸਿਰਫ਼ ਜੇ ਛੁੱਟੀ ਆਮਦਨ $1$2$3 ਜਾਂ ਵੱਧ ਹੋਵੇ'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'ਐਕਟ ਦੀ ਇਜਾਜ਼ਤ ਤੋਂ ਪਹਿਲਾਂ: $1$2$3 ਤੋਂ ਪਹਿਲਾਂ ਨਹੀਂ'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'ਧਾਰਾ 282(2): ਟੈਕਸ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ ਚਾਰ ਸਾਲ, ਜਾਂ ਛੇ ਸਾਲ ਜਿੱਥੇ ਛੁੱਟੀ ਆਮਦਨ $1 ਜਾਂ ਵੱਧ ਹੋਵੇ।'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'ਧਾਰਾ 282(1): ਟੈਕਸ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ ਚਾਰ ਸਾਲ ਤਿੰਨ ਮਹੀਨੇ, ਜਾਂ ਛੇ ਸਾਲ ਤਿੰਨ ਮਹੀਨੇ ਜਿੱਥੇ ਛੁੱਟੀ ਆਮਦਨ $1 ਜਾਂ ਵੱਧ ਹੋਵੇ।'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'ਵੱਡੀ ਛੁੱਟੀ ਆਮਦਨ ਦਾ ਮਤਲਬ $1 ਜਾਂ ਵੱਧ (ਧਾਰਾ 282(1)(b) ਅਤੇ (2)(b))। ਧਾਰਾ 280 ਦੇ ਨੋਟਿਸ ਲਈ ਅਧਿਕਾਰੀ ਕੋਲ ਇਸ ਨੂੰ ਦਿਖਾਉਣ ਵਾਲੇ ਖਾਤੇ, ਦਸਤਾਵੇਜ਼ ਜਾਂ ਸਬੂਤ ਵੀ ਹੋਣੇ ਚਾਹੀਦੇ ਹਨ।'),
    ('^(\\d+) days?$',
     '$1 ਦਿਨ'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
