"""pa page pa/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ਪਾਲਣਾ ਜੁਰਮਾਨਾ ਖੋਜਕ',
    title='ਖੁੰਝੀ ਫ਼ਾਈਲਿੰਗ ’ਤੇ ਆਮਦਨ ਕਰ ਫ਼ੀਸ ਅਤੇ ਜੁਰਮਾਨੇ: ਰਕਮ ਅਤੇ ਵੱਧ ਤੋਂ ਵੱਧ ਹੱਦ' + " | " + C.SITE_NAME,
    desc='ਰਿਟਰਨ, TDS ਸਟੇਟਮੈਂਟ, ਟੈਕਸ ਆਡਿਟ, SFT ਜਾਂ ਨੋਟਿਸ ਖੁੰਝ ਗਿਆ? ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਹੇਠ ਫ਼ੀਸ ਜਾਂ ਜੁਰਮਾਨਾ, ਉਸ ਦੀ ਵੱਧ ਤੋਂ ਵੱਧ ਹੱਦ ਅਤੇ ਧਾਰਾ।',
    blurb='ਰਿਟਰਨ, TDS ਸਟੇਟਮੈਂਟ, ਟੈਕਸ ਆਡਿਟ ਜਾਂ ਨੋਟਿਸ ਖੁੰਝ ਗਿਆ? ਫ਼ੀਸ ਜਾਂ ਜੁਰਮਾਨਾ, ਅਤੇ ਉਹ ਵੱਧ ਤੋਂ ਵੱਧ ਕਿੰਨਾ ਹੋ ਸਕਦਾ ਹੈ।',
    h1='ਪਾਲਣਾ ਜੁਰਮਾਨਾ ਖੋਜਕ',
    lede='ਚੁਣੋ ਕਿ ਕੀ ਖੁੰਝਿਆ ਅਤੇ ਕਿੰਨੀ ਦੇਰੀ ਹੋਈ। ਤੁਹਾਨੂੰ ਦਿਸੇਗਾ ਕਿ ਇਹ ਫ਼ੀਸ ਹੈ ਜਾਂ ਜੁਰਮਾਨਾ, ਰਕਮ, ਵੱਧ ਤੋਂ ਵੱਧ ਹੱਦ ਅਤੇ ਧਾਰਾ। ਜਿੱਥੇ ਕੋਈ ਹੋਰ ਕੈਲਕੁਲੇਟਰ ਪੂਰਾ ਹਿਸਾਬ ਕਰਦਾ ਹੈ, ਉੱਥੇ ਉਸ ਦਾ ਲਿੰਕ ਮਿਲੇਗਾ।',
    small='ਟੈਕਸ ਆਡਿਟ ਅਤੇ ਧਾਰਾ 172 ਰਿਪੋਰਟ ਦੀ ਫ਼ੀਸ ਵਿੱਚ 30 ਦਿਨ ਤੱਕ ਦੀ ਦੇਰੀ ਨੂੰ “ਇੱਕ ਮਹੀਨੇ ਤੱਕ” ਮੰਨਿਆ ਗਿਆ ਹੈ। ਇਹ ਕਾਨੂੰਨ ਦੀਆਂ ਰਕਮਾਂ ਦਿਖਾਉਂਦਾ ਹੈ; ਕੁਝ ਜੁਰਮਾਨਿਆਂ ਵਿੱਚ ਅਧਿਕਾਰੀ ਘੱਟ ਲਾ ਸਕਦਾ ਹੈ, ਜਾਂ ਵਾਜਬ ਕਾਰਨ ਹੋਵੇ ਤਾਂ ਕੁਝ ਨਹੀਂ। ' + SHORT,
    secs=[
        ('ਫ਼ੀਸ ਅਤੇ ਜੁਰਮਾਨੇ ਇੱਕ ਨਜ਼ਰ ਵਿੱਚ', [
            'ਦੇਰੀ ਨਾਲ ਰਿਟਰਨ: ਕੁੱਲ ਆਮਦਨ ₹5,00,000 ਤੱਕ ਹੋਵੇ ਤਾਂ ਫ਼ੀਸ ₹1,000, ਨਹੀਂ ਤਾਂ ₹5,000 (ਧਾਰਾ 428(a), ਪੁਰਾਣੀ 234F); ਨੌਂ ਮਹੀਨਿਆਂ ਬਾਅਦ ਸੋਧੀ ਰਿਟਰਨ ’ਤੇ ਵੀ ਇਹੀ ਫ਼ੀਸ (ਧਾਰਾ 428(b))। ਦੇਰੀ ਨਾਲ TDS ਜਾਂ TCS ਸਟੇਟਮੈਂਟ: ਰੋਜ਼ ₹200, ਸਟੇਟਮੈਂਟ ਦੇ TDS ਤੱਕ (ਧਾਰਾ 427(1), ਪੁਰਾਣੀ 234E); ਇੱਕ ਮਹੀਨੇ ਤੋਂ ਵੱਧ ਦੇਰੀ ’ਤੇ ₹10,000 ਤੋਂ ₹1,00,000 ਤੱਕ ਜੁਰਮਾਨਾ ਵੀ (ਧਾਰਾ 461)।',
            'ਟੈਕਸ ਆਡਿਟ ਰਿਪੋਰਟ: ਇੱਕ ਮਹੀਨੇ ਤੱਕ ਦੇਰੀ ’ਤੇ ₹75,000, ਫਿਰ ₹1,50,000 (ਧਾਰਾ 428(c), ਪੁਰਾਣੀ 271B)। ਧਾਰਾ 172 ਰਿਪੋਰਟ: ₹50,000 ਅਤੇ ₹1,00,000 (ਧਾਰਾ 428(d))। SFT: ਰੋਜ਼ ₹200, ਵੱਧ ਤੋਂ ਵੱਧ ₹1,00,000 (ਧਾਰਾ 427(3)); ਨੋਟਿਸ ਤੋਂ ਬਾਅਦ ਵੀ ਨਾ ਭਰਿਆ ਤਾਂ ਰੋਜ਼ ₹1,000, ਵੱਧ ਤੋਂ ਵੱਧ ₹1,00,000 (ਧਾਰਾ 454)।',
            'ਆਧਾਰ-PAN ਦੇਰੀ ਨਾਲ ਜੋੜਨਾ: ₹1,000 (ਧਾਰਾ 430, ਨਿਯਮ 158(10))। ਲੇਖੇ ਦੀਆਂ ਕਿਤਾਬਾਂ ਨਾ ਰੱਖਣਾ: ₹25,000 (ਧਾਰਾ 441)। ਧਾਰਾ 268(1) ਦੇ ਨੋਟਿਸ ਦਾ ਜਵਾਬ ਨਾ ਦੇਣਾ: ਹਰ ਚੂਕ ’ਤੇ ₹10,000 (ਧਾਰਾ 465(1)(d))। TDS ਨਾ ਕੱਟਣਾ: ਉਸ ਟੈਕਸ ਦੇ ਬਰਾਬਰ (ਧਾਰਾ 448)। ਹੱਦ ਤੋਂ ਵੱਧ ਨਕਦ ਲੈਣ-ਦੇਣ: ਉਸ ਰਕਮ ਦੇ ਬਰਾਬਰ (ਧਾਰਾ 450, 451, 453)। ਘੱਟ ਆਮਦਨ ਦਿਖਾਉਣਾ: ਉਸ ’ਤੇ ਬਣਦੇ ਟੈਕਸ ਦਾ 50%, ਗ਼ਲਤ ਜਾਣਕਾਰੀ ’ਤੇ 200% (ਧਾਰਾ 439)।',
        ]),
        ('ਫ਼ੀਸ ਜਾਂ ਜੁਰਮਾਨਾ?', [
            'ਫ਼ੀਸ (ਧਾਰਾ 427 ਤੋਂ 430) ਦੇਰੀ ਹੁੰਦੇ ਹੀ ਕਾਨੂੰਨ ਨਾਲ ਬਣਦੀ ਹੈ ਅਤੇ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਦੇਣੀ ਪੈਂਦੀ ਹੈ। ਧਾਰਾ 470 ਦੀ ਵਾਜਬ ਕਾਰਨ ਵਾਲੀ ਰਾਹਤ ਜੁਰਮਾਨਿਆਂ ਲਈ ਹੈ, ਫ਼ੀਸ ਲਈ ਨਹੀਂ, ਅਜਿਹਾ ਅਸੀਂ ਐਕਟ ਪੜ੍ਹ ਕੇ ਸਮਝਦੇ ਹਾਂ। ਜੁਰਮਾਨਾ ਸੁਣਵਾਈ ਤੋਂ ਬਾਅਦ ਹੁਕਮ ਨਾਲ ਲੱਗਦਾ ਹੈ (ਧਾਰਾ 471)। ਵਿੱਤ ਐਕਟ, 2026 ਨੇ ਟੈਕਸ ਆਡਿਟ, ਧਾਰਾ 172 ਰਿਪੋਰਟ ਅਤੇ ਦੇਰੀ ਨਾਲ SFT ਦੇ ਪੁਰਾਣੇ ਜੁਰਮਾਨਿਆਂ ਨੂੰ ਟੈਕਸ ਸਾਲ 2026-27 ਤੋਂ ਤੈਅ ਫ਼ੀਸ ਬਣਾ ਦਿੱਤਾ।',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'ਕੀ ਹੋਇਆ',
    'What did you miss?':
        'ਕੀ ਖੁੰਝਿਆ?',
    'Income tax return filed after the due date':
        'ਨਿਯਤ ਤਾਰੀਖ਼ ਤੋਂ ਬਾਅਦ ਆਮਦਨ ਕਰ ਰਿਟਰਨ ਭਰੀ',
    'Revised return filed more than nine months after the tax year':
        'ਟੈਕਸ ਸਾਲ ਤੋਂ ਨੌਂ ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਬਾਅਦ ਸੋਧੀ ਰਿਟਰਨ',
    'TDS or TCS statement filed late':
        'TDS ਜਾਂ TCS ਸਟੇਟਮੈਂਟ ਦੇਰੀ ਨਾਲ ਭਰੀ',
    'TDS not deducted or not paid':
        'TDS ਨਹੀਂ ਕੱਟਿਆ ਜਾਂ ਜਮ੍ਹਾਂ ਨਹੀਂ ਕੀਤਾ',
    'Tax audit report late or not filed':
        'ਟੈਕਸ ਆਡਿਟ ਰਿਪੋਰਟ ਦੇਰੀ ਨਾਲ ਜਾਂ ਨਹੀਂ ਭਰੀ',
    'Section 172 accountant’s report late (transfer pricing)':
        'ਧਾਰਾ 172 ਦੀ ਅਕਾਊਂਟੈਂਟ ਰਿਪੋਰਟ ਦੇਰੀ ਨਾਲ (ਟ੍ਰਾਂਸਫ਼ਰ ਪ੍ਰਾਈਸਿੰਗ)',
    'Statement of financial transactions (SFT) filed late':
        'ਵਿੱਤੀ ਲੈਣ-ਦੇਣ ਦੀ ਸਟੇਟਮੈਂਟ (SFT) ਦੇਰੀ ਨਾਲ ਭਰੀ',
    'SFT still not filed after a notice':
        'ਨੋਟਿਸ ਤੋਂ ਬਾਅਦ ਵੀ SFT ਨਹੀਂ ਭਰੀ',
    'Aadhaar not linked to PAN in time':
        'ਆਧਾਰ ਸਮੇਂ ਸਿਰ PAN ਨਾਲ ਨਹੀਂ ਜੋੜਿਆ',
    'Books of account not kept':
        'ਲੇਖੇ ਦੀਆਂ ਕਿਤਾਬਾਂ ਨਹੀਂ ਰੱਖੀਆਂ',
    'Notice under section 268(1) not answered':
        'ਧਾਰਾ 268(1) ਦੇ ਨੋਟਿਸ ਦਾ ਜਵਾਬ ਨਹੀਂ ਦਿੱਤਾ',
    'Cash loan, receipt or repayment over the limit':
        'ਹੱਦ ਤੋਂ ਵੱਧ ਨਕਦ ਕਰਜ਼ਾ, ਪ੍ਰਾਪਤੀ ਜਾਂ ਵਾਪਸੀ',
    'Income under-reported in the return':
        'ਰਿਟਰਨ ਵਿੱਚ ਘੱਟ ਆਮਦਨ ਦਿਖਾਈ',
    'Days late':
        'ਦੇਰੀ ਦੇ ਦਿਨ',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ਟੈਕਸ ਆਡਿਟ ਰਿਪੋਰਟ, ਧਾਰਾ 172 ਰਿਪੋਰਟ ਅਤੇ SFT ਲਈ: ਨਿਯਤ ਤਾਰੀਖ਼ ਤੋਂ (ਜਾਂ ਨੋਟਿਸ ਦਾ ਸਮਾਂ ਮੁੱਕਣ ਤੋਂ) ਭਰਨ ਦੇ ਦਿਨ ਤੱਕ ਦੇ ਦਿਨ',
    'Amount involved':
        'ਸੰਬੰਧਿਤ ਰਕਮ',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'ਦੇਰੀ ਨਾਲ ਸੋਧੀ ਰਿਟਰਨ ਲਈ ਕੁੱਲ ਆਮਦਨ; TDS ਲਈ ਨਾ ਕੱਟਿਆ ਜਾਂ ਨਾ ਜਮ੍ਹਾਂ ਕੀਤਾ ਟੈਕਸ; ਨਕਦ ਕਰਜ਼ੇ, ਪ੍ਰਾਪਤੀ ਜਾਂ ਵਾਪਸੀ ਲਈ ਨਕਦ ਰਕਮ',
    'Fee or penalty':
        'ਫ਼ੀਸ ਜਾਂ ਜੁਰਮਾਨਾ',
    'Pick what you missed.':
        'ਚੁਣੋ ਕਿ ਕੀ ਖੁੰਝਿਆ।',
    'Days and amounts can’t be below zero.':
        'ਦਿਨ ਅਤੇ ਰਕਮਾਂ ਸਿਫ਼ਰ ਤੋਂ ਘੱਟ ਨਹੀਂ ਹੋ ਸਕਦੀਆਂ।',
    'Enter the number of days late.':
        'ਦੇਰੀ ਦੇ ਦਿਨ ਪਾਓ।',
    'Enter your total income for the year.':
        'ਸਾਲ ਦੀ ਕੁੱਲ ਆਮਦਨ ਪਾਓ।',
    'Enter the tax not deducted or not paid.':
        'ਨਾ ਕੱਟਿਆ ਜਾਂ ਨਾ ਜਮ੍ਹਾਂ ਕੀਤਾ ਟੈਕਸ ਪਾਓ।',
    'Enter the cash amount.':
        'ਨਕਦ ਰਕਮ ਪਾਓ।',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'ਲਗਭਗ ਇੱਕ ਮਹੀਨਾ: ਇਹ ਸਫ਼ਾ 30 ਦਿਨ ਤੱਕ ਨੂੰ ਇੱਕ ਮਹੀਨਾ ਮੰਨਦਾ ਹੈ। 28 ਤੋਂ 31 ਦਿਨ ਦੀ ਦੇਰੀ ਮਹੀਨੇ ਮੁਤਾਬਕ ਕਿਸੇ ਵੀ ਪਾਸੇ ਪੈ ਸਕਦੀ ਹੈ।',
    'Fixed amount':
        'ਤੈਅ ਰਕਮ',
    'The TDS or TCS in the statement':
        'ਸਟੇਟਮੈਂਟ ਦਾ TDS ਜਾਂ TCS',
    'The tax not deducted or not paid':
        'ਨਾ ਕੱਟਿਆ ਜਾਂ ਨਾ ਜਮ੍ਹਾਂ ਕੀਤਾ ਟੈਕਸ',
    'Fixed amount for each default':
        'ਹਰ ਚੂਕ ’ਤੇ ਤੈਅ ਰਕਮ',
    'The amount in cash':
        'ਨਕਦ ਰਕਮ',
    'Set by the tax on the under-reported income':
        'ਘੱਟ ਦਿਖਾਈ ਆਮਦਨ ’ਤੇ ਬਣਦੇ ਟੈਕਸ ਤੋਂ ਤੈਅ',
    'Equal to the tax not deducted or not paid':
        'ਨਾ ਕੱਟੇ ਜਾਂ ਨਾ ਜਮ੍ਹਾਂ ਕੀਤੇ ਟੈਕਸ ਦੇ ਬਰਾਬਰ',
    'Equal to the amount taken, received or repaid in cash':
        'ਨਕਦ ਵਿੱਚ ਲਈ, ਮਿਲੀ ਜਾਂ ਮੋੜੀ ਰਕਮ ਦੇ ਬਰਾਬਰ',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'ਜੇ ਤੁਹਾਡੇ ਲਈ ਰਿਟਰਨ ਭਰਨੀ ਲਾਜ਼ਮੀ ਹੀ ਨਹੀਂ ਸੀ, ਤਾਂ ਕੋਈ ਫ਼ੀਸ ਨਹੀਂ। ਬਕਾਇਆ ਟੈਕਸ ’ਤੇ 1% ਮਹੀਨਾ ਵਿਆਜ ਵੱਖਰਾ (ਧਾਰਾ 423)।',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'ਇਹ ਟੈਕਸ ਸਾਲ ਖ਼ਤਮ ਹੋਣ ਤੋਂ ਨੌਂ ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਬਾਅਦ ਭਰੀ ਸੋਧੀ ਰਿਟਰਨ ’ਤੇ ਲੱਗਦੀ ਹੈ। ਧਾਰਾ 263(5) ਸੋਧੀ ਰਿਟਰਨ ਬਾਰਾਂ ਮਹੀਨਿਆਂ ਤੱਕ ਭਰਨ ਦਿੰਦੀ ਹੈ।',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'ਨਾ ਕੱਟੇ ਜਾਂ ਦੇਰੀ ਨਾਲ ਜਮ੍ਹਾਂ TDS ’ਤੇ ਵਿਆਜ ਵੀ ਲੱਗਦਾ ਹੈ (ਧਾਰਾ 398(3))।',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'ਵਿੱਤ ਐਕਟ, 2026 ਨੇ ਇਸ ਜੁਰਮਾਨੇ ਨੂੰ ਟੈਕਸ ਸਾਲ 2026-27 ਤੋਂ ਤੈਅ ਫ਼ੀਸ ਬਣਾ ਦਿੱਤਾ।',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'ਧਾਰਾ 508(7) ਦੇ ਨੋਟਿਸ ਤੋਂ ਬਾਅਦ ਵੀ ਨਾ ਭਰੀ ਹੋਵੇ, ਤਾਂ ਧਾਰਾ 454 ਦਾ ਜੁਰਮਾਨਾ ਵੀ ਲੱਗ ਸਕਦਾ ਹੈ: ਉਹ ਦੇਖਣ ਲਈ ਉਹ ਵਿਕਲਪ ਚੁਣੋ।',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'ਆਮਦਨ ਕਰ ਨਿਯਮ, 2026 ਦਾ ਨਿਯਮ 158(10) ਇਹ ਫ਼ੀਸ ਤੈਅ ਕਰਦਾ ਹੈ। ਫ਼ੀਸ ਭਰ ਕੇ ਆਧਾਰ ਜੋੜਨ ਤੱਕ ਤੁਹਾਡਾ PAN ਨਿਸ਼ਕ੍ਰਿਆ ਰਹਿੰਦਾ ਹੈ (ਨਿਯਮ 162)।',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'ਦੇਰੀ ਹੋ ਗਈ ਹੋਵੇ ਤਾਂ ਵੀ ਨੋਟਿਸ ਦਾ ਜਵਾਬ ਦਿਓ, ਅਤੇ ਜਵਾਬ ਦਾ ਸਬੂਤ ਰੱਖੋ।',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'ਨਕਦ ਹੱਦ ਲਾਗੂ ਹੁੰਦੀ ਹੈ ਜਾਂ ਨਹੀਂ, ਇਹ ਰਕਮ, ਵਿਅਕਤੀ ਅਤੇ ਪੈਸੇ ਦੀ ਕਿਸਮ ’ਤੇ ਨਿਰਭਰ ਹੈ: ਅੱਗੇ ਵਧਣ ਤੋਂ ਪਹਿਲਾਂ ਜਾਂਚੋ।',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'ਜੇ ਤੁਸੀਂ ਟੈਕਸ, ਵਿਆਜ ਅਤੇ ਵਾਧੂ ਆਮਦਨ ਕਰ ਭਰ ਦਿਓ ਅਤੇ ਅਪੀਲ ਨਾ ਕਰੋ, ਤਾਂ ਮੁਆਫ਼ੀ ਦਾ ਰਾਹ ਖੁੱਲ੍ਹਾ ਹੈ (ਧਾਰਾ 440)।',
    'Fee':
        'ਫ਼ੀਸ',
    'Penalty':
        'ਜੁਰਮਾਨਾ',
    'Penalty that can be imposed':
        'ਲੱਗ ਸਕਣ ਵਾਲਾ ਜੁਰਮਾਨਾ',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'ਹੇਠਾਂ ਲਿੰਕ ਕੀਤਾ ਕੈਲਕੁਲੇਟਰ ਪੂਰਾ ਹਿਸਾਬ ਕਰਦਾ ਹੈ, ਜਿੱਥੇ ਲਾਗੂ ਹੋਵੇ ਵਿਆਜ ਸਮੇਤ।',
    'A fee is due by law once you are late, and is paid before you file.':
        'ਦੇਰੀ ਹੁੰਦੇ ਹੀ ਫ਼ੀਸ ਕਾਨੂੰਨ ਨਾਲ ਬਣਦੀ ਹੈ, ਅਤੇ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਦੇਣੀ ਪੈਂਦੀ ਹੈ।',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'ਜੁਰਮਾਨਾ ਸੁਣਵਾਈ ਤੋਂ ਬਾਅਦ ਹੁਕਮ ਨਾਲ ਲੱਗਦਾ ਹੈ (ਧਾਰਾ 471)। ਵਾਜਬ ਕਾਰਨ ਦਿਖਾਉਣ ’ਤੇ ਨਹੀਂ ਲੱਗਦਾ (ਧਾਰਾ 470)।',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'ਜੁਰਮਾਨਾ ਸੁਣਵਾਈ ਤੋਂ ਬਾਅਦ ਹੁਕਮ ਨਾਲ ਲੱਗਦਾ ਹੈ (ਧਾਰਾ 471)। ਧਾਰਾ 470 ਦੀ ਵਾਜਬ ਕਾਰਨ ਵਾਲੀ ਰਾਹਤ ਇਸ ’ਤੇ ਲਾਗੂ ਨਹੀਂ।',
    'Section (Income-tax Act, 2025)':
        'ਧਾਰਾ (ਆਮਦਨ ਕਰ ਐਕਟ, 2025)',
    'Old section (1961 Act)':
        'ਪੁਰਾਣੀ ਧਾਰਾ (1961 ਐਕਟ)',
    'Rule':
        'ਨਿਯਮ',
    'Most it can be':
        'ਵੱਧ ਤੋਂ ਵੱਧ',
    'Total income':
        'ਕੁੱਲ ਆਮਦਨ',
    'Amount':
        'ਰਕਮ',
    'Worked out on another calculator':
        'ਹਿਸਾਬ ਹੋਰ ਕੈਲਕੁਲੇਟਰ ’ਤੇ',
    'Work out the full sum:':
        'ਪੂਰਾ ਹਿਸਾਬ ਕਰੋ:',
    'Late filing fee and interest calculator':
        'ਦੇਰੀ ਨਾਲ ਰਿਟਰਨ ਦੀ ਫ਼ੀਸ ਅਤੇ ਵਿਆਜ ਕੈਲਕੁਲੇਟਰ',
    'Revised return checker':
        'ਸੋਧੀ ਰਿਟਰਨ ਜਾਂਚ',
    'TDS late interest and fee calculator':
        'TDS ਦੇਰੀ ਵਿਆਜ ਅਤੇ ਫ਼ੀਸ ਕੈਲਕੁਲੇਟਰ',
    'Tax audit checker':
        'ਟੈਕਸ ਆਡਿਟ ਜਾਂਚ',
    'Books of account checker':
        'ਲੇਖੇ ਦੀਆਂ ਕਿਤਾਬਾਂ ਦੀ ਜਾਂਚ',
    'Cash rules checker':
        'ਨਕਦ ਨਿਯਮ ਜਾਂਚ',
    'Penalty and waiver calculator':
        'ਜੁਰਮਾਨਾ ਅਤੇ ਮੁਆਫ਼ੀ ਕੈਲਕੁਲੇਟਰ',
    'Item':
        'ਮਦ',
    'Value':
        'ਮੁੱਲ',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'ਕੁੱਲ ਆਮਦਨ $2 ਤੱਕ ਹੋਵੇ ਤਾਂ $1, ਨਹੀਂ ਤਾਂ $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'ਸਟੇਟਮੈਂਟ ਦੀ ਦੇਰੀ ਦੇ ਹਰ ਦਿਨ $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'ਇੱਕ ਮਹੀਨੇ ਤੋਂ ਵੱਧ ਦੇਰੀ ਹੋਵੇ ਜਾਂ ਭਰੀ ਹੀ ਨਾ ਹੋਵੇ, ਤਾਂ $1 ਤੋਂ $2 ਤੱਕ ਜੁਰਮਾਨਾ ਵੀ ਲੱਗ ਸਕਦਾ ਹੈ (ਧਾਰਾ 461)।'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'ਇੱਕ ਮਹੀਨੇ ਤੱਕ ਦੇਰੀ ’ਤੇ $1, ਫਿਰ $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'ਨੋਟਿਸ ਦਾ ਸਮਾਂ ਮੁੱਕਣ ਤੋਂ ਬਾਅਦ ਰੋਜ਼ $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'ਤੈਅ $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'ਹਰ ਚੂਕ ’ਤੇ $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'ਘੱਟ ਦਿਖਾਈ ਆਮਦਨ ’ਤੇ ਬਣਦੇ ਟੈਕਸ ਦਾ $1, ਗ਼ਲਤ ਜਾਣਕਾਰੀ ਹੋਵੇ ਤਾਂ $2'),
    ('^(\\d+) days?$',
     '$1 ਦਿਨ'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
