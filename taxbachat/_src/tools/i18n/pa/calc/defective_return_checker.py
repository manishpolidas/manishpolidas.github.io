"""pa page pa/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ਨੁਕਸਦਾਰ ਰਿਟਰਨ (defective return) ਜਾਂਚ',
    title='ਨੁਕਸਦਾਰ ਰਿਟਰਨ ਜਾਂਚ: ਧਾਰਾ 263(7) ਅਤੇ ਨਿਯਮ 166, ਇਸਨੂੰ ਕਿਵੇਂ ਠੀਕ ਕਰੀਏ' + " | " + C.SITE_NAME,
    desc='ਨਿਯਮ 166 ਦੇ ਚਾਰ ਨੁਕਸਾਂ ਵਿੱਚੋਂ ਕਿਹੜਾ ਤੁਹਾਡੀ ਰਿਟਰਨ ਉੱਤੇ ਲਾਗੂ ਹੈ, ਉਸਨੂੰ ਕਿਵੇਂ ਠੀਕ ਕਰੀਏ, ਨੋਟਿਸ ਦੇ ਜਵਾਬ ਲਈ 15 ਦਿਨ ਅਤੇ ਅਵੈਧ ਰਿਟਰਨ ਦਾ ਮਤਲਬ।',
    blurb='ਨੁਕਸਦਾਰ ਰਿਟਰਨ ਦਾ ਨੋਟਿਸ ਮਿਲਿਆ? ਵੇਖੋ ਚਾਰ ਸ਼ਰਤਾਂ ਵਿੱਚੋਂ ਕਿਹੜੀ ਲਾਗੂ ਹੈ, ਇਸਨੂੰ ਕਿਵੇਂ ਠੀਕ ਕਰੀਏ ਅਤੇ ਕਿਸ ਤਾਰੀਖ਼ ਤੱਕ।',
    h1='ਨੁਕਸਦਾਰ ਰਿਟਰਨ (defective return) ਜਾਂਚ',
    lede='ਨੋਟਿਸ ਆਇਆ ਹੈ ਕਿ ਤੁਹਾਡੀ ਆਮਦਨ ਕਰ ਰਿਟਰਨ ਨੁਕਸਦਾਰ ਹੈ, ਜਾਂ ਇਸ ਤੋਂ ਬਚਣਾ ਚਾਹੁੰਦੇ ਹੋ? ਕੁਝ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦਿਓ। ਤੁਹਾਨੂੰ ਦਿਸੇਗਾ ਕਿ ਨਿਯਮ 166 ਦੀ ਕਿਹੜੀ ਸ਼ਰਤ ਲਾਗੂ ਹੈ, ਇਸਨੂੰ ਕਿਵੇਂ ਠੀਕ ਕਰੀਏ, ਨੋਟਿਸ ਦੇ ਜਵਾਬ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼, ਅਤੇ ਠੀਕ ਨਾ ਕਰਨ ਉੱਤੇ ਕੀ ਹੁੰਦਾ ਹੈ।',
    small='ਪੰਦਰਾਂ ਦਿਨ ਨੋਟਿਸ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਅਗਲੇ ਦਿਨ ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਛੁੱਟੀ ਵਾਲੇ ਦਿਨ ਆਉਣ ਵਾਲਾ ਆਖ਼ਰੀ ਦਿਨ ਅੱਗੇ ਨਹੀਂ ਕੀਤਾ ਜਾਂਦਾ। ਤੁਹਾਡੀ ਤਾਰੀਖ਼ ਨੋਟਿਸ ਹੀ ਤੈਅ ਕਰਦਾ ਹੈ। ਇਹ ਇੱਕ ਗਾਈਡ ਹੈ, ਤੁਹਾਡੀ ਰਿਟਰਨ ਬਾਰੇ ਫ਼ੈਸਲਾ ਨਹੀਂ। ' + SHORT,
    secs=[
        ('ਨਿਯਮ 166 ਦੀਆਂ ਚਾਰ ਸ਼ਰਤਾਂ', [
            'ਆਮਦਨ ਕਰ ਨਿਯਮ, 2026 ਦੇ ਨਿਯਮ 166(1) ਮੁਤਾਬਕ ਰਿਟਰਨ ਨੁਕਸਦਾਰ ਹੈ ਜਦੋਂ: (a) ਤੁਹਾਡੇ ਉੱਤੇ ਲਾਗੂ ਕੋਈ ਹਿੱਸਾ, ਅਨੁਸੂਚੀ ਜਾਂ ਕਾਲਮ ਖਾਲੀ ਹੋਵੇ, ਜਿਸ ਵਿੱਚ ਹਰ ਮਦ ਦੀ ਆਮਦਨ, ਕੁੱਲ ਸਕਲ ਆਮਦਨ ਅਤੇ ਕੁੱਲ ਆਮਦਨ ਸ਼ਾਮਲ ਹੈ; (b) ਖਾਤਿਆਂ ਦਾ ਟੈਕਸ ਆਡਿਟ ਜ਼ਰੂਰੀ ਹੋਵੇ (ਧਾਰਾ 63, ਪੁਰਾਣੀ 44AB) ਪਰ ਆਡਿਟ ਰਿਪੋਰਟ ਰਿਟਰਨ ਤੋਂ ਪਹਿਲਾਂ ਨਾ ਭਰੀ ਗਈ ਹੋਵੇ; (c) ਅੱਪਡੇਟਡ ਰਿਟਰਨ (ਧਾਰਾ 263(6)) ਵਿੱਚ ਧਾਰਾ 267 ਅਧੀਨ ਭਰੇ ਕਰ ਦਾ ਵੇਰਵਾ ਨਾ ਹੋਵੇ; (d) ਅੱਗੇ ਲਿਆਂਦਾ MAT ਜਾਂ AMT ਕ੍ਰੈਡਿਟ ਤੁਹਾਡੀ ਪਿਛਲੀ ਰਿਟਰਨ ਵਿੱਚ ਅੱਗੇ ਲਿਜਾਏ ਅਤੇ ਮਨਜ਼ੂਰ ਕ੍ਰੈਡਿਟ ਨਾਲ ਮੇਲ ਨਾ ਖਾਵੇ।',
            'ਕੇਂਦਰੀ ਪ੍ਰਤੱਖ ਕਰ ਬੋਰਡ ਕੁਝ ਲੋਕਾਂ ਲਈ ਕੋਈ ਸ਼ਰਤ ਹਟਾ ਜਾਂ ਬਦਲ ਸਕਦਾ ਹੈ (ਨਿਯਮ 166(2))। ਇਹ ਪੰਨਾ ਅਜਿਹੀਆਂ ਸੂਚਨਾਵਾਂ ਨਹੀਂ ਜਾਂਚਦਾ।',
        ]),
        ('ਧਾਰਾ 263(7) ਕੀ ਕਹਿੰਦੀ ਹੈ', [
            'ਅਸੈੱਸਿੰਗ ਅਫ਼ਸਰ ਨੁਕਸ ਦੱਸ ਕੇ ਉਸਨੂੰ ਠੀਕ ਕਰਨ ਲਈ ਨੋਟਿਸ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਪੰਦਰਾਂ ਦਿਨ ਦੇ ਸਕਦਾ ਹੈ, ਅਤੇ ਅਰਜ਼ੀ ਦੇਣ ਉੱਤੇ ਵੱਧ ਸਮਾਂ (ਧਾਰਾ 263(7)(a), ਪੁਰਾਣੀ 139(9))। ਸਮੇਂ ਸਿਰ ਠੀਕ ਨਾ ਹੋਵੇ ਤਾਂ ਰਿਟਰਨ ਅਵੈਧ ਮੰਨੀ ਜਾਂਦੀ ਹੈ, ਜਿਵੇਂ ਭਰੀ ਹੀ ਨਹੀਂ (ਧਾਰਾ 263(7)(b))। ਸਾਡੀ ਸਮਝ ਵਿੱਚ ਤਦ ਦੇਰ ਨਾਲ ਜਾਂ ਨਾ ਭਰੀ ਰਿਟਰਨ ਦਾ ਵਿਆਜ (ਧਾਰਾ 423, ਪੁਰਾਣੀ 234A) ਲੱਗ ਸਕਦਾ ਹੈ ਅਤੇ ਉਸ ਰਿਟਰਨ ਦਾ ਘਾਟਾ ਅੱਗੇ ਨਹੀਂ ਲਿਜਾਇਆ ਜਾ ਸਕਦਾ (ਧਾਰਾ 121, ਪੁਰਾਣੀ 80)।',
            'ਦੇਰ ਨਾਲ ਪਰ ਨਿਰਧਾਰਨ ਤੋਂ ਪਹਿਲਾਂ ਠੀਕ ਕਰੋ, ਤਾਂ ਅਫ਼ਸਰ ਦੇਰੀ ਮੁਆਫ਼ ਕਰਕੇ ਰਿਟਰਨ ਨੂੰ ਵੈਧ ਮੰਨ ਸਕਦਾ ਹੈ (ਧਾਰਾ 263(7)(c))। ਪੋਰਟਲ ਦੇ e-Proceedings FAQ ਵਿੱਚ ਨੋਟਿਸ ਮਿਲਣ ਤੋਂ 15 ਦਿਨ ਲਿਖਿਆ ਹੈ; ਨੋਟਿਸ ਵਿਚਲੀ ਤਾਰੀਖ਼ ਮੰਨੋ ਅਤੇ ਜਲਦੀ ਜਵਾਬ ਦਿਓ।',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'ਤੁਹਾਡੀ ਰਿਟਰਨ',
    'Which return is it?':
        'ਇਹ ਕਿਹੜੀ ਰਿਟਰਨ ਹੈ?',
    'Original, late or revised':
        'ਮੂਲ, ਦੇਰ ਨਾਲ ਭਰੀ ਜਾਂ ਸੋਧੀ',
    'Updated return':
        'ਅੱਪਡੇਟਡ ਰਿਟਰਨ',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'ਅੱਪਡੇਟਡ ਰਿਟਰਨ ਉਹ ਹੈ ਜੋ ਵਾਧੂ ਕਰ ਨਾਲ ਧਾਰਾ 263(6) (ਪੁਰਾਣੀ 139(8A)) ਅਧੀਨ ਭਰੀ ਜਾਂਦੀ ਹੈ',
    'Is any part of the return that applies to you left blank?':
        'ਕੀ ਰਿਟਰਨ ਦਾ ਕੋਈ ਹਿੱਸਾ, ਜੋ ਤੁਹਾਡੇ ਉੱਤੇ ਲਾਗੂ ਹੈ, ਖਾਲੀ ਰਹਿ ਗਿਆ ਹੈ?',
    'Not sure':
        'ਪੱਕਾ ਨਹੀਂ ਪਤਾ',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'ਕੋਈ ਅਨੁਸੂਚੀ, ਹਿੱਸਾ, ਵੇਰਵਾ ਜਾਂ ਕਾਲਮ, ਜਿਸ ਵਿੱਚ ਹਰ ਮਦ ਦੀ ਆਮਦਨ, ਕੁੱਲ ਸਕਲ ਆਮਦਨ ਅਤੇ ਕੁੱਲ ਆਮਦਨ ਸ਼ਾਮਲ ਹਨ',
    'Audit, tax paid and MAT credit':
        'ਆਡਿਟ, ਭਰਿਆ ਕਰ ਅਤੇ MAT ਕ੍ਰੈਡਿਟ',
    'Do your accounts need a tax audit under section 63?':
        'ਕੀ ਤੁਹਾਡੇ ਖਾਤਿਆਂ ਦਾ ਧਾਰਾ 63 ਅਧੀਨ ਟੈਕਸ ਆਡਿਟ ਜ਼ਰੂਰੀ ਹੈ?',
    'Old section 44AB':
        'ਪੁਰਾਣੀ ਧਾਰਾ 44AB',
    'Was the audit report filed before the return?':
        'ਕੀ ਆਡਿਟ ਰਿਪੋਰਟ ਰਿਟਰਨ ਤੋਂ ਪਹਿਲਾਂ ਭਰੀ ਗਈ ਸੀ?',
    'Only if your accounts are audited':
        'ਸਿਰਫ਼ ਜੇ ਤੁਹਾਡੇ ਖਾਤਿਆਂ ਦਾ ਆਡਿਟ ਹੁੰਦਾ ਹੈ',
    'Are the details of the tax you paid filled in?':
        'ਕੀ ਤੁਹਾਡੇ ਭਰੇ ਕਰ ਦਾ ਵੇਰਵਾ ਰਿਟਰਨ ਵਿੱਚ ਭਰਿਆ ਹੈ?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'ਸਿਰਫ਼ ਅੱਪਡੇਟਡ ਰਿਟਰਨ ਲਈ: ਧਾਰਾ 267 (ਪੁਰਾਣੀ 140B) ਅਧੀਨ ਭਰਿਆ ਕਰ, ਵਿਆਜ, ਫ਼ੀਸ ਅਤੇ ਵਾਧੂ ਕਰ',
    'Do you claim MAT or AMT credit brought forward?':
        'ਕੀ ਤੁਸੀਂ ਪਿਛਲੇ ਸਾਲਾਂ ਦਾ MAT ਜਾਂ AMT ਕ੍ਰੈਡਿਟ ਲੈ ਰਹੇ ਹੋ?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'ਪਿਛਲੇ ਸਾਲਾਂ ਵਿੱਚ ਭਰਿਆ ਘੱਟੋ-ਘੱਟ ਬਦਲਵਾਂ ਕਰ (MAT) ਜਾਂ ਬਦਲਵਾਂ ਘੱਟੋ-ਘੱਟ ਕਰ (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'ਕੀ ਇਹ ਤੁਹਾਡੀ ਪਿਛਲੀ ਰਿਟਰਨ ਵਿੱਚ ਅੱਗੇ ਲਿਜਾਏ ਅਤੇ ਮਨਜ਼ੂਰ ਕ੍ਰੈਡਿਟ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ?',
    'Only if you claim MAT or AMT credit':
        'ਸਿਰਫ਼ ਜੇ ਤੁਸੀਂ MAT ਜਾਂ AMT ਕ੍ਰੈਡਿਟ ਲੈ ਰਹੇ ਹੋ',
    'The defect notice':
        'ਨੁਕਸ ਦਾ ਨੋਟਿਸ',
    'Date of the defect notice':
        'ਨੁਕਸ ਦੇ ਨੋਟਿਸ ਦੀ ਤਾਰੀਖ਼',
    'Blank if you have not had one':
        'ਨੋਟਿਸ ਨਹੀਂ ਆਇਆ ਤਾਂ ਖਾਲੀ ਛੱਡੋ',
    'Check as on':
        'ਇਸ ਤਾਰੀਖ਼ ਨੂੰ ਜਾਂਚੋ',
    'Blank is today':
        'ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਅੱਜ ਦੀ ਤਾਰੀਖ਼',
    'Answer the questions to see the result.':
        'ਨਤੀਜਾ ਵੇਖਣ ਲਈ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦਿਓ।',
    'Check the dates.':
        'ਤਾਰੀਖ਼ਾਂ ਜਾਂਚੋ।',
    'Parts left blank (rule 166(1)(a))':
        'ਖਾਲੀ ਹਿੱਸੇ (ਨਿਯਮ 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'ਰਿਟਰਨ ਤੋਂ ਬਾਅਦ ਆਡਿਟ ਰਿਪੋਰਟ (ਨਿਯਮ 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'ਭਰੇ ਕਰ ਦੇ ਵੇਰਵੇ ਤੋਂ ਬਿਨਾਂ ਅੱਪਡੇਟਡ ਰਿਟਰਨ (ਨਿਯਮ 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT ਜਾਂ AMT ਕ੍ਰੈਡਿਟ ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ (ਨਿਯਮ 166(1)(d))',
    'Parts of the return left blank':
        'ਰਿਟਰਨ ਦੇ ਖਾਲੀ ਰਹਿ ਗਏ ਹਿੱਸੇ',
    'Audit report not filed before the return':
        'ਆਡਿਟ ਰਿਪੋਰਟ ਰਿਟਰਨ ਤੋਂ ਪਹਿਲਾਂ ਨਹੀਂ ਭਰੀ ਗਈ',
    'Tax paid details missing in the updated return':
        'ਅੱਪਡੇਟਡ ਰਿਟਰਨ ਵਿੱਚ ਭਰੇ ਕਰ ਦਾ ਵੇਰਵਾ ਨਹੀਂ',
    'MAT or AMT credit does not match':
        'MAT ਜਾਂ AMT ਕ੍ਰੈਡਿਟ ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'ਫ਼ਾਰਮ ਵਿੱਚ ਤੁਹਾਡੀ ਆਮਦਨ ਲਈ ਦਿਸਣ ਵਾਲੀ ਹਰ ਅਨੁਸੂਚੀ, ਹਿੱਸਾ ਅਤੇ ਕਾਲਮ ਭਰੋ, ਹਰ ਮਦ ਦੀ ਆਮਦਨ, ਕੁੱਲ ਸਕਲ ਆਮਦਨ ਅਤੇ ਕੁੱਲ ਆਮਦਨ ਸਮੇਤ। ਫਿਰ ਸੋਧੀ ਹੋਈ ਰਿਟਰਨ ਅੱਪਲੋਡ ਕਰੋ।',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'ਪਹਿਲਾਂ ਆਪਣੇ ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਤੋਂ ਪੋਰਟਲ ਉੱਤੇ ਟੈਕਸ ਆਡਿਟ ਰਿਪੋਰਟ ਭਰਵਾਓ। ਫਿਰ ਸੋਧੀ ਹੋਈ ਰਿਟਰਨ ਅੱਪਲੋਡ ਕਰੋ, ਤਾਂ ਜੋ ਉਹ ਰਿਪੋਰਟ ਤੋਂ ਬਾਅਦ ਆਵੇ।',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'ਅੱਪਡੇਟਡ ਰਿਟਰਨ ਵਿੱਚ ਕਰ, ਵਿਆਜ, ਫ਼ੀਸ ਅਤੇ ਵਾਧੂ ਕਰ ਦਾ ਹਰ ਚਲਾਨ ਭਰੋ। ਇਹ ਅੱਪਡੇਟਡ ਰਿਟਰਨ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਭਰਨੇ ਪੈਂਦੇ ਹਨ (ਧਾਰਾ 267(1))।',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'ਸਿਰਫ਼ ਉਹੀ ਕ੍ਰੈਡਿਟ ਲਓ ਜੋ ਤੁਹਾਡੀ ਪਿਛਲੀ ਰਿਟਰਨ ਵਿੱਚ ਅੱਗੇ ਲਿਜਾਇਆ ਗਿਆ ਅਤੇ ਵਿਭਾਗ ਦੀ ਕਿਸੇ ਤਬਦੀਲੀ ਤੋਂ ਬਾਅਦ ਮਨਜ਼ੂਰ ਹੈ, ਅਤੇ ਰਕਮ ਠੀਕ ਕਰੋ।',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'ਪੱਕਾ ਨਹੀਂ ਪਤਾ: ਫ਼ਾਰਮ ਵਿੱਚ ਤੁਹਾਡੀ ਆਮਦਨ ਲਈ ਦਿਸਣ ਵਾਲੀ ਹਰ ਅਨੁਸੂਚੀ ਵੇਖੋ, ਅਤੇ ਜਾਂਚੋ ਕਿ ਕੁੱਲ ਸਕਲ ਆਮਦਨ ਅਤੇ ਕੁੱਲ ਆਮਦਨ ਭਰੀਆਂ ਹਨ।',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'ਪੱਕਾ ਨਹੀਂ ਪਤਾ: ਜੋ ਕ੍ਰੈਡਿਟ ਤੁਸੀਂ ਲੈ ਰਹੇ ਹੋ, ਉਸਨੂੰ ਪਿਛਲੀ ਰਿਟਰਨ ਵਿੱਚ ਅੱਗੇ ਲਿਜਾਏ ਕ੍ਰੈਡਿਟ ਨਾਲ ਮਿਲਾਓ, ਵਿਭਾਗ ਦੀ ਕਿਸੇ ਤਬਦੀਲੀ ਤੋਂ ਬਾਅਦ।',
    'Applies':
        'ਲਾਗੂ ਹੈ',
    'Does not apply':
        'ਲਾਗੂ ਨਹੀਂ',
    'Not relevant':
        'ਸੰਬੰਧਿਤ ਨਹੀਂ',
    'Last date to fix (15 days, section 263(7)(a))':
        'ਠੀਕ ਕਰਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ (15 ਦਿਨ, ਧਾਰਾ 263(7)(a))',
    'Days left':
        'ਬਾਕੀ ਦਿਨ',
    'Days late':
        'ਦੇਰੀ ਦੇ ਦਿਨ',
    'If not fixed in time':
        'ਸਮੇਂ ਸਿਰ ਠੀਕ ਨਾ ਹੋਵੇ ਤਾਂ',
    'Invalid return':
        'ਅਵੈਧ ਰਿਟਰਨ',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'ਜੇ ਸੋਧੀ ਰਿਟਰਨ ਦਾ ਸਮਾਂ ਅਜੇ ਖੁੱਲ੍ਹਾ ਹੈ ਤਾਂ ਹੁਣੇ ਉਸ ਨਾਲ ਠੀਕ ਕਰੋ, ਜਾਂ ਨੁਕਸ ਦਾ ਨੋਟਿਸ ਆਉਣ ਉੱਤੇ ਪੰਦਰਾਂ ਦਿਨਾਂ ਵਿੱਚ (ਧਾਰਾ 263(7)(a))।',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'ਰਿਟਰਨ ਸਿਰਫ਼ ਨਿਯਮ 166(1) ਦੀਆਂ ਚਾਰ ਸ਼ਰਤਾਂ ਨਾਲ ਹੀ ਨੁਕਸਦਾਰ ਹੁੰਦੀ ਹੈ। ਹੇਠਾਂ ਨਿਸ਼ਾਨ ਵਾਲੀਆਂ ਜਾਂਚੋ।',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'ਫਿਰ ਵੀ ਨੋਟਿਸ ਆਇਆ ਹੋਵੇ, ਤਾਂ ਉਸ ਵਿੱਚ ਲਿਖਿਆ ਨੁਕਸ ਪੜ੍ਹੋ ਅਤੇ ਰਿਟਰਨ ਦਾ ਉਹ ਹਿੱਸਾ ਜਾਂਚੋ: ਨਿਯਮ 166(1) ਵਿੱਚ ਸਿਰਫ਼ ਇਹੀ ਚਾਰ ਸ਼ਰਤਾਂ ਹਨ।',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'ਸਮੇਂ ਸਿਰ ਨੁਕਸ ਠੀਕ ਨਾ ਹੋਵੇ, ਤਾਂ ਰਿਟਰਨ ਅਵੈਧ ਮੰਨੀ ਜਾਂਦੀ ਹੈ, ਜਿਵੇਂ ਤੁਸੀਂ ਭਰੀ ਹੀ ਨਹੀਂ (ਧਾਰਾ 263(7)(b))। ਸਾਡੀ ਸਮਝ ਵਿੱਚ ਤਦ ਦੇਰ ਨਾਲ ਜਾਂ ਨਾ ਭਰੀ ਰਿਟਰਨ ਦਾ ਵਿਆਜ ਲੱਗ ਸਕਦਾ ਹੈ (ਧਾਰਾ 423), ਅਤੇ ਉਸ ਰਿਟਰਨ ਦਾ ਘਾਟਾ ਅੱਗੇ ਨਹੀਂ ਲਿਜਾਇਆ ਜਾ ਸਕਦਾ (ਧਾਰਾ 121)।',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'ਪੰਦਰਾਂ ਦਿਨਾਂ ਤੋਂ ਬਾਅਦ ਪਰ ਨਿਰਧਾਰਨ ਤੋਂ ਪਹਿਲਾਂ ਠੀਕ ਕੀਤਾ, ਤਾਂ ਅਸੈੱਸਿੰਗ ਅਫ਼ਸਰ ਦੇਰੀ ਮੁਆਫ਼ ਕਰ ਸਕਦਾ ਹੈ (ਧਾਰਾ 263(7)(c))।',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'ਪੰਦਰਾਂ ਦਿਨ ਨੋਟਿਸ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਅਗਲੇ ਦਿਨ ਤੋਂ ਗਿਣੇ ਗਏ ਹਨ। ਪੋਰਟਲ ਦਾ FAQ ਉਨ੍ਹਾਂ ਨੂੰ ਨੋਟਿਸ ਮਿਲਣ ਦੇ ਦਿਨ ਤੋਂ ਗਿਣਦਾ ਹੈ: ਆਪਣੇ ਨੋਟਿਸ ਦੀ ਤਾਰੀਖ਼ ਮੰਨੋ, ਅਤੇ ਲੋੜ ਹੋਵੇ ਤਾਂ ਸਮਾਂ ਮੁੱਕਣ ਤੋਂ ਪਹਿਲਾਂ ਹੋਰ ਸਮਾਂ ਮੰਗੋ।',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'ਬੋਰਡ ਕੁਝ ਲੋਕਾਂ ਲਈ ਕੋਈ ਸ਼ਰਤ ਹਟਾ ਜਾਂ ਬਦਲ ਸਕਦਾ ਹੈ (ਨਿਯਮ 166(2))। ਇਹ ਪੰਨਾ ਅਜਿਹੀਆਂ ਸੂਚਨਾਵਾਂ ਨਹੀਂ ਜਾਂਚਦਾ।',
    'How to answer the notice':
        'ਨੋਟਿਸ ਦਾ ਜਵਾਬ ਕਿਵੇਂ ਦੇਈਏ',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ਈ-ਫ਼ਾਈਲਿੰਗ ਪੋਰਟਲ ਉੱਤੇ: Pending Actions, ਫਿਰ e-Proceedings, ਫਿਰ View Notice।',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree ਚੁਣ ਕੇ ਸੋਧੀ ਹੋਈ ਰਿਟਰਨ ਅੱਪਲੋਡ ਕਰੋ, ਜਾਂ Disagree ਚੁਣ ਕੇ ਲਿਖੋ ਕਿ ਰਿਟਰਨ ਨੁਕਸਦਾਰ ਕਿਉਂ ਨਹੀਂ।',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID ਸਾਂਭ ਕੇ ਰੱਖੋ, ਅਤੇ ਸੋਧੀ ਹੋਈ ਰਿਟਰਨ ਈ-ਵੈਰੀਫ਼ਾਈ ਕਰੋ।',
    'Value':
        'ਮੁੱਲ',
    'Notice explainer':
        'ਨੋਟਿਸ ਸਮਝੋ',
    'Revised return checker':
        'ਸੋਧੀ ਰਿਟਰਨ ਜਾਂਚ',
    'Tax audit checker':
        'ਟੈਕਸ ਆਡਿਟ ਜਾਂਚ',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'ਤੁਹਾਡੀ ਰਿਟਰਨ $1ਨੁਕਸਦਾਰ$2 ਲੱਗਦੀ ਹੈ'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'ਤੁਹਾਡੀ ਰਿਟਰਨ $3 ਗੱਲਾਂ ਵਿੱਚ $1ਨੁਕਸਦਾਰ$2 ਲੱਗਦੀ ਹੈ'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'ਜਿਨ੍ਹਾਂ ਹਿੱਸਿਆਂ ਬਾਰੇ $1ਪੱਕਾ ਨਹੀਂ ਪਤਾ$2, ਉਹ ਜਾਂਚੋ'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'ਚਾਰਾਂ ਵਿੱਚੋਂ ਕੋਈ ਸ਼ਰਤ $1ਲਾਗੂ ਨਹੀਂ$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 ਤੱਕ ਠੀਕ ਕਰੋ: ਈ-ਫ਼ਾਈਲਿੰਗ ਪੋਰਟਲ ਉੱਤੇ ਸੋਧੀ ਹੋਈ ਰਿਟਰਨ ਨਾਲ ਨੋਟਿਸ ਦਾ ਜਵਾਬ ਦਿਓ।'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'ਪੰਦਰਾਂ ਦਿਨ $1 ਨੂੰ ਮੁੱਕ ਗਏ। ਫਿਰ ਵੀ ਠੀਕ ਕਰੋ: ਨਿਰਧਾਰਨ ਤੋਂ ਪਹਿਲਾਂ ਅਸੈੱਸਿੰਗ ਅਫ਼ਸਰ ਰਿਟਰਨ ਨੂੰ ਵੈਧ ਮੰਨ ਸਕਦਾ ਹੈ (ਧਾਰਾ 263(7)(c))।'),
    ('^(\\d+) days?$',
     '$1 ਦਿਨ'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
