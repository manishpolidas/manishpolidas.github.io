"""pa page pa/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='ਵਿਕਲਪਿਕ ਘੱਟੋ-ਘੱਟ ਟੈਕਸ (AMT) ਕੈਲਕੁਲੇਟਰ',
    title='ਵਿਕਲਪਿਕ ਘੱਟੋ-ਘੱਟ ਟੈਕਸ (AMT) ਕੈਲਕੁਲੇਟਰ: ਫਰਮ, LLP ਅਤੇ ਹੋਰਾਂ ਲਈ' + " | " + C.SITE_NAME,
    desc='ਧਾਰਾ 206(2) ਅਧੀਨ 2026-27 ਦਾ ਵਿਕਲਪਿਕ ਘੱਟੋ-ਘੱਟ ਟੈਕਸ: ਸਮਾਯੋਜਿਤ ਕੁੱਲ ਆਮਦਨ, ਆਮ ਟੈਕਸ ਨਾਲ ਤੁਲਨਾ, ਅਤੇ ਅੱਗੇ ਲਿਜਾਇਆ ਜਾਣ ਵਾਲਾ ਕ੍ਰੈਡਿਟ।',
    blurb='ਮੁਨਾਫ਼ੇ ਉੱਤੇ ਕਟੌਤੀ ਲੈਣ ਵਾਲੀ ਫਰਮ, LLP, ਸਹਿਕਾਰੀ ਸਭਾ ਜਾਂ ਵਿਅਕਤੀ ਲਈ: ਵਿਕਲਪਿਕ ਘੱਟੋ-ਘੱਟ ਟੈਕਸ, ਕੀ ਇਹ ਆਮ ਟੈਕਸ ਤੋਂ ਵੱਧ ਹੈ, ਅਤੇ ਅੱਗੇ ਜਾਣ ਵਾਲਾ ਕ੍ਰੈਡਿਟ।',
    h1='ਵਿਕਲਪਿਕ ਘੱਟੋ-ਘੱਟ ਟੈਕਸ (AMT) ਕੈਲਕੁਲੇਟਰ',
    lede='ਮੁਨਾਫ਼ੇ ਉੱਤੇ ਕਟੌਤੀ ਲੈਣ ਵਾਲੀ ਫਰਮ, LLP, ਸਹਿਕਾਰੀ ਸਭਾ ਜਾਂ ਵਿਅਕਤੀ ਨੂੰ ਸਮਾਯੋਜਿਤ ਕੁੱਲ ਆਮਦਨ ਦਾ ਘੱਟੋ-ਘੱਟ {rate} ਟੈਕਸ ਦੇਣਾ ਪੈਂਦਾ ਹੈ। ਸਾਲ ਦੇ ਅੰਕੜੇ ਭਰੋ ਅਤੇ ਵੇਖੋ ਕਿ AMT ਤੁਹਾਡੇ ਆਮ ਟੈਕਸ ਤੋਂ ਵੱਧ ਹੈ ਜਾਂ ਨਹੀਂ, ਅਤੇ ਕਿੰਨਾ ਕ੍ਰੈਡਿਟ ਬਚਦਾ ਹੈ।'.format(**R),
    small='ਟੈਕਸ ਸਾਲ 2026-27, ਨਿਵਾਸੀ, ਸਾਰੀ ਆਮਦਨ ਆਮ ਦਰਾਂ ਉੱਤੇ (ਵਿਸ਼ੇਸ਼ ਦਰ ਵਾਲਾ ਪੂੰਜੀ ਲਾਭ ਨਹੀਂ), ਅਤੇ ਕੋਈ ਵਿਦੇਸ਼ੀ ਟੈਕਸ ਕ੍ਰੈਡਿਟ ਨਹੀਂ। ਆਮ ਟੈਕਸ ਅਤੇ AMT ਦੋਵਾਂ ਵਿੱਚ ਸਰਚਾਰਜ (ਸੀਮਾਂਤ ਰਾਹਤ ਸਮੇਤ) ਅਤੇ ਸੈੱਸ ਸ਼ਾਮਲ ਹੈ, ਜਿਵੇਂ ਰਿਟਰਨ ਫਾਰਮਾਂ ਵਿੱਚ ਹੁੰਦਾ ਆਇਆ ਹੈ; ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਤੋਂ ਪੁਸ਼ਟੀ ਕਰੋ।' + ' ' + SHORT,
    secs=[
        ('ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ', [
            'ਸਮਾਯੋਜਿਤ ਕੁੱਲ ਆਮਦਨ: ਕੁੱਲ ਆਮਦਨ, ਉਸ ਵਿੱਚ ਧਾਰਾ 138 ਤੋਂ 152 (149 ਨਹੀਂ) ਦੀਆਂ ਕਟੌਤੀਆਂ ਜੋੜ ਕੇ, ਅਤੇ ਧਾਰਾ 46 ਦੀ ਕਟੌਤੀ ਵਿੱਚੋਂ ਉਹ ਘਿਸਾਈ ਘਟਾ ਕੇ ਜੋ ਉਨ੍ਹਾਂ ਸੰਪਤੀਆਂ ਨੂੰ ਮਿਲਦੀ (ਧਾਰਾ 206(2)(b)(i))।',
            'AMT: ਸਮਾਯੋਜਿਤ ਕੁੱਲ ਆਮਦਨ ਦਾ {rate}; ਸਹਿਕਾਰੀ ਸਭਾ ਲਈ {coop}, ਅਤੇ ਸਿਰਫ਼ ਬਦਲਣਯੋਗ ਵਿਦੇਸ਼ੀ ਮੁਦਰਾ ਵਿੱਚ ਕਮਾਉਣ ਵਾਲੀ IFSC ਇਕਾਈ ਲਈ {ifsc}। ਆਮ ਟੈਕਸ ਵਾਂਗ ਸਰਚਾਰਜ ਅਤੇ ਸੈੱਸ ਜੁੜਦੇ ਹਨ।'.format(**R),
            'ਕਿਹੜਾ ਦਿੰਦੇ ਹੋ: ਜੇ ਆਮ ਟੈਕਸ AMT ਤੋਂ ਘੱਟ ਹੈ, ਤਾਂ ਤੁਸੀਂ AMT ਦਿੰਦੇ ਹੋ (ਧਾਰਾ 206(2)(a))।',
            'ਕ੍ਰੈਡਿਟ: ਆਮ ਟੈਕਸ ਤੋਂ ਵੱਧ ਦਿੱਤਾ AMT ਕ੍ਰੈਡਿਟ ਬਣਦਾ ਹੈ। ਬਾਅਦ ਦੇ ਕਿਸੇ ਸਾਲ ਵਿੱਚ, ਜਦੋਂ ਆਮ ਟੈਕਸ AMT ਤੋਂ ਵੱਧ ਹੋਵੇ, ਉਸ ਫ਼ਰਕ ਤੱਕ ਇਹ ਮੁਜਰਾ ਹੁੰਦਾ ਹੈ, ਵੱਧ ਤੋਂ ਵੱਧ {yrs} ਟੈਕਸ ਸਾਲ। ਇਸ ਉੱਤੇ ਵਿਆਜ ਨਹੀਂ ਮਿਲਦਾ।'.format(**R),
        ]),
        ('ਇਹ ਕਿਸ ਉੱਤੇ ਲਾਗੂ ਨਹੀਂ ਹੁੰਦਾ', [
            'ਜੋ ਧਾਰਾ 138 ਤੋਂ 152 (149 ਤੋਂ ਇਲਾਵਾ) ਜਾਂ ਧਾਰਾ 46 ਅਧੀਨ ਕੋਈ ਕਟੌਤੀ ਨਹੀਂ ਲੈਂਦਾ।',
            'ਨਵੀਂ ਟੈਕਸ ਪ੍ਰਣਾਲੀ (ਧਾਰਾ 202), ਅਤੇ ਧਾਰਾ 203 ਜਾਂ 204 ਦੀ ਦਰ ਚੁਣਨ ਵਾਲੀ ਸਹਿਕਾਰੀ ਸਭਾ (ਇਹ ਕੈਲਕੁਲੇਟਰ ਸਭਾ ਨੂੰ ਆਮ ਦਰਾਂ ਉੱਤੇ ਲੈਂਦਾ ਹੈ)।',
            'ਉਹ ਵਿਅਕਤੀ ਜਾਂ HUF ਜਿਸਦੀ ਸਮਾਯੋਜਿਤ ਕੁੱਲ ਆਮਦਨ {free} ਤੱਕ ਹੈ।'.format(**R),
            'ਕੰਪਨੀਆਂ: ਉਨ੍ਹਾਂ ਉੱਤੇ ਇਸਦੀ ਥਾਂ ਬੁੱਕ ਪ੍ਰਾਫਿਟ ਉੱਤੇ ਘੱਟੋ-ਘੱਟ ਵਿਕਲਪਿਕ ਟੈਕਸ (MAT) ਲੱਗਦਾ ਹੈ (ਧਾਰਾ 206(1))।',
        ]),
        ('ਸਵਾਲ', [
            'LLP AMT ਕਿਉਂ ਦੇਵੇਗੀ? ਸਟਾਰਟਅੱਪ ਕਟੌਤੀ (ਧਾਰਾ 140) ਲੈਣ ਵਾਲੀ LLP ਦਾ ਆਮ ਟੈਕਸ AMT ਤੋਂ ਕਾਫ਼ੀ ਹੇਠਾਂ ਜਾ ਸਕਦਾ ਹੈ। ਤਦ ਉਹ AMT ਦਿੰਦੀ ਹੈ, ਅਤੇ ਵਾਧੂ ਰਕਮ ਬਾਅਦ ਵਿੱਚ ਕ੍ਰੈਡਿਟ ਵਜੋਂ ਵਾਪਸ ਕੰਮ ਆਉਂਦੀ ਹੈ।',
            'ਕੀ ਰਿਪੋਰਟ ਚਾਹੀਦੀ ਹੈ? ਹਾਂ: ਨਿਯਤ ਤਾਰੀਖ਼ ਤੋਂ ਪਹਿਲਾਂ Form No. 67 (ਨਿਯਮ 138) ਵਿੱਚ ਅਕਾਊਂਟੈਂਟ ਦੀ ਰਿਪੋਰਟ (ਧਾਰਾ 206(2)(j))।',
            'ਜਿਸ ਸਾਲ AMT ਲਾਗੂ ਨਾ ਹੋਵੇ, ਕੀ ਪੁਰਾਣਾ ਕ੍ਰੈਡਿਟ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ? ਹਾਂ, ਆਮ ਟੈਕਸ ਵਿੱਚੋਂ AMT ਘਟਾ ਕੇ ਜੋ ਬਚੇ, ਉਸ ਤੱਕ (ਧਾਰਾ 206(2)(i))।',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'ਕੌਣ ਦਿੰਦਾ ਹੈ',
    'You are':
        'ਤੁਸੀਂ ਹੋ',
    'An individual':
        'ਵਿਅਕਤੀ',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'ਫਰਮ ਜਾਂ LLP',
    'A co-operative society':
        'ਸਹਿਕਾਰੀ ਸਭਾ',
    'Tax regime':
        'ਟੈਕਸ ਪ੍ਰਣਾਲੀ',
    'Old regime':
        'ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ',
    'New regime':
        'ਨਵੀਂ ਪ੍ਰਣਾਲੀ',
    'Individuals and HUFs only':
        'ਸਿਰਫ਼ ਵਿਅਕਤੀ ਅਤੇ HUF',
    'Age on 31 March 2027':
        '31 ਮਾਰਚ 2027 ਨੂੰ ਉਮਰ',
    'Individuals only':
        'ਸਿਰਫ਼ ਵਿਅਕਤੀ',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'ਕੀ ਤੁਸੀਂ IFSC ਵਿੱਚ ਅਜਿਹੀ ਇਕਾਈ ਹੋ ਜੋ ਸਿਰਫ਼ ਬਦਲਣਯੋਗ ਵਿਦੇਸ਼ੀ ਮੁਦਰਾ ਵਿੱਚ ਕਮਾਉਂਦੀ ਹੈ?',
    'Tax year 2026-27':
        'ਟੈਕਸ ਸਾਲ 2026-27',
    'Total income':
        'ਕੁੱਲ ਆਮਦਨ',
    'After all deductions':
        'ਸਾਰੀਆਂ ਕਟੌਤੀਆਂ ਤੋਂ ਬਾਅਦ',
    'Deductions under sections 138 to 152':
        'ਧਾਰਾ 138 ਤੋਂ 152 ਅਧੀਨ ਕਟੌਤੀਆਂ',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'ਸਟਾਰਟਅੱਪ, ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਅਤੇ ਮੁਨਾਫ਼ੇ ਉੱਤੇ ਹੋਰ ਕਟੌਤੀਆਂ (ਪੁਰਾਣੀ 80-IA ਤੋਂ 80RRB), ਧਾਰਾ 149 ਨਹੀਂ',
    'Section 46 deduction':
        'ਧਾਰਾ 46 ਦੀ ਕਟੌਤੀ',
    'Capital spending of a specified business (old 35AD)':
        'ਨਿਰਧਾਰਤ ਕਾਰੋਬਾਰ ਦਾ ਪੂੰਜੀ ਖ਼ਰਚ (ਪੁਰਾਣੀ 35AD)',
    'Depreciation those assets would have got':
        'ਉਨ੍ਹਾਂ ਸੰਪਤੀਆਂ ਨੂੰ ਮਿਲਣ ਵਾਲੀ ਘਿਸਾਈ',
    'Under section 33':
        'ਧਾਰਾ 33 ਅਧੀਨ',
    'AMT credit from earlier years':
        'ਪਿਛਲੇ ਸਾਲਾਂ ਦਾ AMT ਕ੍ਰੈਡਿਟ',
    'AMT credit brought forward':
        'ਅੱਗੇ ਲਿਆਂਦਾ AMT ਕ੍ਰੈਡਿਟ',
    'Your alternate minimum tax':
        'ਤੁਹਾਡਾ ਵਿਕਲਪਿਕ ਘੱਟੋ-ਘੱਟ ਟੈਕਸ',
    'Enter your total income and the deductions you claimed.':
        'ਆਪਣੀ ਕੁੱਲ ਆਮਦਨ ਅਤੇ ਲਈਆਂ ਕਟੌਤੀਆਂ ਭਰੋ।',
    'Firm, company or sole proprietor: tax compared':
        'ਫਰਮ, ਕੰਪਨੀ ਜਾਂ ਇਕੱਲਾ ਮਾਲਕ: ਟੈਕਸ ਦੀ ਤੁਲਨਾ',
    'Tax saved by the section 46 write-off':
        'ਧਾਰਾ 46 ਦੀ ਪੂਰੀ ਕਟੌਤੀ ਨਾਲ ਟੈਕਸ ਬੱਚਤ',
    'Work out your advance tax':
        'ਆਪਣਾ ਅਗਾਊਂ ਟੈਕਸ ਕੱਢੋ',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'AMT ਤਾਂ ਹੀ ਲਾਗੂ ਹੁੰਦਾ ਹੈ ਜੇ ਤੁਸੀਂ ਧਾਰਾ 138 ਤੋਂ 152 (149 ਤੋਂ ਇਲਾਵਾ) ਜਾਂ ਧਾਰਾ 46 ਅਧੀਨ ਕਟੌਤੀ ਲੈਂਦੇ ਹੋ (ਧਾਰਾ 206(2)(c))।',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'ਨਵੀਂ ਟੈਕਸ ਪ੍ਰਣਾਲੀ ਵਿੱਚ AMT ਲਾਗੂ ਨਹੀਂ ਹੁੰਦਾ (ਧਾਰਾ 206(2)(d)(ii))।',
    'Adjusted total income':
        'ਸਮਾਯੋਜਿਤ ਕੁੱਲ ਆਮਦਨ',
    'Regular tax':
        'ਆਮ ਟੈਕਸ',
    'Tax payable':
        'ਦੇਣਯੋਗ ਟੈਕਸ',
    'AMT credit made this year':
        'ਇਸ ਸਾਲ ਬਣਿਆ AMT ਕ੍ਰੈਡਿਟ',
    'AMT credit set off this year':
        'ਇਸ ਸਾਲ ਮੁਜਰਾ ਕੀਤਾ AMT ਕ੍ਰੈਡਿਟ',
    'AMT credit carried forward':
        'ਅੱਗੇ ਲਿਜਾਇਆ AMT ਕ੍ਰੈਡਿਟ',
    'As you entered':
        'ਜਿਵੇਂ ਤੁਸੀਂ ਭਰਿਆ',
    'Add: deductions under sections 138 to 152':
        'ਜੋੜੋ: ਧਾਰਾ 138 ਤੋਂ 152 ਦੀਆਂ ਕਟੌਤੀਆਂ',
    'Section 206(2)(b)(i)(I)':
        'ਧਾਰਾ 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'ਜੋੜੋ: ਧਾਰਾ 46 ਦੀ ਕਟੌਤੀ, ਘਿਸਾਈ ਘਟਾ ਕੇ',
    'Section 206(2)(b)(i)':
        'ਧਾਰਾ 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'ਆਮ ਟੈਕਸ, ਸਰਚਾਰਜ ਅਤੇ ਸੈੱਸ ਸਮੇਤ',
    'On total income':
        'ਕੁੱਲ ਆਮਦਨ ਉੱਤੇ',
    'AMT, with surcharge and cess':
        'AMT, ਸਰਚਾਰਜ ਅਤੇ ਸੈੱਸ ਸਮੇਤ',
    'Less: AMT credit set off':
        'ਘਟਾਓ: ਮੁਜਰਾ ਕੀਤਾ AMT ਕ੍ਰੈਡਿਟ',
    'Up to regular tax less AMT, section 206(2)(g)':
        'ਆਮ ਟੈਕਸ ਵਿੱਚੋਂ AMT ਘਟਾ ਕੇ ਜੋ ਬਚੇ, ਉਸ ਤੱਕ, ਧਾਰਾ 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, ਧਾਰਾ 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'ਨਿਯਤ ਤਾਰੀਖ਼ ਤੋਂ ਪਹਿਲਾਂ Form No. 67 (ਨਿਯਮ 138) ਵਿੱਚ ਅਕਾਊਂਟੈਂਟ ਦੀ ਰਿਪੋਰਟ ਚਾਹੀਦੀ ਹੈ (ਧਾਰਾ 206(2)(j))।',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'ਇਸ ਸਾਲ ਕੋਈ ਕ੍ਰੈਡਿਟ ਮੁਜਰਾ ਨਹੀਂ ਹੋ ਸਕਦਾ: ਆਮ ਟੈਕਸ AMT ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੈ।',
    'Regular tax is worked out in the old regime, at slab rates.':
        'ਆਮ ਟੈਕਸ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ, ਸਲੈਬ ਦਰਾਂ ਉੱਤੇ ਕੱਢਿਆ ਗਿਆ ਹੈ।',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT ਕ੍ਰੈਡਿਟ ਉੱਤੇ ਕੋਈ ਵਿਆਜ ਨਹੀਂ ਮਿਲਦਾ (ਧਾਰਾ 206(2)(f))।',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ਤੁਸੀਂ ਵਿਕਲਪਿਕ ਘੱਟੋ-ਘੱਟ ਟੈਕਸ ਦਿੰਦੇ ਹੋ: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ਤੁਸੀਂ ਆਮ ਟੈਕਸ ਦਿੰਦੇ ਹੋ: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'ਇਹ ਤੁਹਾਡੇ $2 ਦੇ ਆਮ ਟੈਕਸ ਤੋਂ $1 ਵੱਧ ਹੈ। ਇਹ $3 ਬਾਅਦ ਦੇ ਸਾਲਾਂ ਲਈ ਕ੍ਰੈਡਿਟ ਹੈ, ਜਦੋਂ ਆਮ ਟੈਕਸ AMT ਤੋਂ ਵੱਧ ਹੋਵੇ, ਵੱਧ ਤੋਂ ਵੱਧ $4 ਟੈਕਸ ਸਾਲ।'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT ਲਾਗੂ ਨਹੀਂ ਹੁੰਦਾ: ਤੁਹਾਡੀ ਸਮਾਯੋਜਿਤ ਕੁੱਲ ਆਮਦਨ $1 ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੈ (ਧਾਰਾ 206(2)(d)(iii))।'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 ਦਾ ਆਮ ਟੈਕਸ $2 ਦੇ AMT ਤੋਂ ਘੱਟ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ AMT ਦੇਣਯੋਗ ਨਹੀਂ।'),
    ('^AMT at ([\\d.]+%)$',
     '$1 ਦਰ ਨਾਲ AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'ਸਮਾਯੋਜਿਤ ਕੁੱਲ ਆਮਦਨ ਦਾ $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
