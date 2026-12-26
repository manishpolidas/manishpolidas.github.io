"""mni page mni/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ꯕꯣꯅꯁ, ꯔꯥꯏꯠꯁ ꯑꯃꯁꯨꯡ ꯗꯤꯃꯔꯖꯔ ꯃꯃꯜ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ',
    title='ꯕꯣꯅꯁ ꯁꯦꯌꯔ, ꯔꯥꯏꯠꯁ ꯏꯁ꯭ꯌꯨ ꯑꯃꯁꯨꯡ ꯗꯤꯃꯔꯖꯔ: ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯊꯝꯕꯒꯤ ꯇꯔꯤꯛ' + " | " + C.SITE_NAME,
    desc='ꯕꯣꯅꯁ ꯏꯁ꯭ꯌꯨ, ꯔꯥꯏꯠꯁ ꯏꯁ꯭ꯌꯨ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯃꯔꯖꯔꯒꯤ ꯃꯇꯨꯡꯗ ꯂꯣꯠ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯊꯝꯕꯒꯤ ꯇꯔꯤꯛ, 2025ꯒꯤ ꯑꯦꯛꯇꯀꯤ ꯁꯦꯛꯁꯟ 90(6), 73 ꯑꯃꯁꯨꯡ 2(101)ꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ꯫',
    blurb='ꯕꯣꯅꯁ ꯁꯦꯌꯔ, ꯔꯥꯏꯠꯁ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯃꯔꯖꯔꯗꯒꯤ ꯁꯦꯌꯔ ꯐꯪꯈꯤꯕꯔ? ꯂꯣꯠ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯊꯝꯕꯒꯤ ꯇꯔꯤꯛ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    h1='ꯕꯣꯅꯁ, ꯔꯥꯏꯠꯁ ꯑꯃꯁꯨꯡ ꯗꯤꯃꯔꯖꯔ ꯃꯃꯜ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ',
    lede='ꯕꯣꯅꯁ ꯏꯁ꯭ꯌꯨ, ꯔꯥꯏꯠꯁ ꯏꯁ꯭ꯌꯨ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯃꯔꯖꯔꯅ ꯅꯍꯥꯛꯀꯤ ꯁꯦꯌꯔꯁꯤꯡ ꯇꯣꯉꯥꯟꯅ ꯂꯣꯠꯇ ꯈꯥꯌꯗꯣꯛꯏ, ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯃꯁꯥꯒꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯇꯔꯤꯛ꯫ ꯅꯍꯥꯛꯀꯤ ꯂꯩꯔꯝꯕ ꯁꯦꯌꯔꯁꯤꯡ ꯑꯃꯁꯨꯡ ꯀꯝꯄꯅꯤꯒꯤ ꯊꯧꯔꯥꯡꯁꯤꯡ ꯍꯥꯞꯄꯤꯌꯨ꯫ ꯂꯣꯠ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯃꯃꯜ, ꯁꯦꯌꯔ ꯑꯃꯒꯤ ꯃꯃꯜ, ꯀꯔꯤ ꯇꯔꯤꯛꯇꯒꯤ ꯊꯤꯡꯒꯅꯤ ꯑꯃꯁꯨꯡ ꯀꯗꯥꯏꯗ ꯂꯣꯡ-ꯇꯔꯝ ꯑꯣꯏꯒꯅꯤ ꯎꯒꯅꯤ꯫',
    small='ꯁꯦꯌꯔꯒꯤ ꯁꯔꯨꯀꯁꯤꯡ ꯊꯥꯗꯣꯛꯂꯤ꯫ ꯎꯠꯂꯕ ꯇꯔꯤꯛꯇꯒꯤ ꯊꯥ 12 (ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ) ꯅꯠꯇ꯭ꯔꯒ ꯊꯥ 24 ꯃꯄꯨꯡ ꯐꯥꯔꯕ ꯃꯇꯨꯡꯒꯤ ꯅꯨꯃꯤꯠꯇꯒꯤ ꯂꯣꯠ ꯑꯗꯨ ꯂꯣꯡ-ꯇꯔꯝ ꯑꯣꯏꯔꯛꯏ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯆꯍꯤ ꯃꯄꯨꯡ ꯐꯥꯕ ꯅꯨꯃꯤꯠꯇ ꯌꯣꯟꯕꯗꯤ ꯍꯧꯖꯤꯛꯁꯨ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯑꯣꯏꯔꯤ꯫ ꯑꯁꯦꯡꯕ ꯃꯁꯤꯡꯁꯤꯡ ꯅꯍꯥꯛꯀꯤ ꯀꯟꯠꯔꯦꯛꯠ ꯅꯣꯠ ꯑꯃꯁꯨꯡ ꯀꯝꯄꯅꯤꯒꯤ ꯅꯣꯇꯤꯁꯅ ꯂꯦꯞꯄꯤ꯫ ' + SHORT,
    secs=[
        ('ꯀꯔꯄꯣꯔꯦꯠ ꯑꯦꯛꯁꯟ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯅꯤꯌꯝ', [
            'ꯕꯣꯅꯁ ꯁꯦꯌꯔꯒꯤ ꯃꯃꯜ ꯂꯩꯇꯦ, ꯑꯃꯁꯨꯡ ꯃꯈꯣꯌ ꯑꯦꯂꯣꯠꯃꯦꯟꯠ (allotment) ꯇꯔꯤꯛꯇꯒꯤ ꯊꯤꯡꯏ (ꯁꯦꯛꯁꯟ 90(6)(d), ꯑꯔꯤꯕ 55(2)(aa); ꯁꯦꯛꯁꯟ 2(101))꯫ ꯑꯍꯧꯕ ꯁꯦꯌꯔꯁꯤꯡꯅ ꯃꯈꯣꯌꯒꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯇꯔꯤꯛ ꯊꯝꯏ꯫ ꯂꯧꯈꯤꯕ ꯔꯥꯏꯠꯁ ꯁꯦꯌꯔꯒꯤ ꯃꯃꯜ ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ ꯑꯗꯨꯅꯤ (ꯁꯦꯛꯁꯟ 90(6)(c)), ꯑꯃꯁꯨꯡ ꯑꯦꯂꯣꯠꯃꯦꯟꯠ ꯇꯔꯤꯛꯇꯒꯤ ꯊꯤꯡꯏ꯫ ꯌꯣꯟꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯊꯥꯗꯣꯀꯈꯤꯕ ꯔꯥꯏꯠꯁꯀꯤ ꯍꯛꯀꯤ ꯃꯃꯜ ꯂꯩꯇꯦ, ꯑꯣꯐꯔ ꯇꯔꯤꯛꯇꯒꯤ ꯊꯤꯡꯏ (ꯁꯦꯛꯁꯟ 90(6)(b))꯫',
            'ꯗꯤꯃꯔꯖꯔꯗ ꯑꯅꯧꯕ ꯀꯝꯄꯅꯤꯒꯤ ꯁꯦꯌꯔꯒꯤ ꯃꯃꯜ ꯅꯍꯥꯛꯀꯤ ꯑꯍꯧꯕ ꯃꯃꯂꯒꯤ A × B ÷ C ꯅꯤ, ꯑꯇꯣꯞꯄ ꯑꯗꯨ ꯑꯍꯧꯕ ꯁꯦꯌꯔꯗ ꯂꯩꯔꯤ (ꯁꯦꯛꯁꯟ 73, ꯇꯦꯕꯜ: ꯃꯁꯤꯡ 14 ꯑꯃꯁꯨꯡ 15, ꯑꯔꯤꯕ 49(2C) ꯑꯃꯁꯨꯡ (2D))꯫ B ꯗꯤ ꯗꯤꯃꯔꯖꯔꯗ ꯊꯥꯗꯣꯀꯈꯤꯕ ꯄꯣꯠꯂꯃꯁꯤꯡꯒꯤ ꯅꯦꯠ ꯕꯨꯛ ꯚꯦꯜꯌꯨ, C ꯗꯤ ꯗꯤꯃꯔꯖꯔꯒꯤ ꯃꯃꯥꯡꯗ ꯀꯝꯄꯅꯤꯒꯤ ꯅꯦꯠꯋꯔꯊ: ꯄꯤꯔꯦꯡꯕ ꯁꯦꯌꯔ ꯀꯦꯄꯤꯇꯦꯜ ꯑꯃꯁꯨꯡ ꯖꯦꯅꯦꯔꯦꯜ ꯔꯤꯖꯥꯔꯕ (ꯁꯦꯛꯁꯟ 73(2)(c))꯫ ꯑꯅꯧꯕ ꯀꯝꯄꯅꯤ ꯑꯗꯨ ꯚꯥꯔꯠꯀꯤ ꯑꯣꯏꯔꯕꯗꯤ ꯃꯗꯨꯒꯤ ꯁꯦꯌꯔꯁꯤꯡ ꯑꯍꯧꯕ ꯁꯦꯌꯔ ꯂꯩꯈꯤꯕ ꯇꯔꯤꯛꯇꯒꯤ ꯊꯤꯡꯏ (ꯁꯦꯛꯁꯟ 2(101))꯫',
        ]),
        ('ꯁꯣꯔꯠ-ꯇꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯡ-ꯇꯔꯝ', [
            'ꯚꯥꯔꯠꯀꯤ ꯁ꯭ꯇꯣꯛ ꯑꯦꯛꯁꯦꯟꯖꯗ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯊꯥ 12ꯗꯒꯤ ꯍꯦꯟꯅ ꯊꯝꯂꯕꯗꯤ ꯂꯣꯡ-ꯇꯔꯝ; ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ ꯅꯠꯇ꯭ꯔꯒ ꯃꯄꯥꯟ ꯂꯩꯕꯥꯛꯀꯤ ꯁꯦꯌꯔ ꯊꯥ 24ꯗꯒꯤ ꯍꯦꯟꯅ (ꯁꯦꯛꯁꯟ 2(101), ꯑꯔꯤꯕ 2(42A))꯫ ꯕꯣꯅꯁ ꯑꯃꯁꯨꯡ ꯔꯥꯏꯠꯁ ꯁꯦꯌꯔꯒꯤ ꯊꯤꯡꯕ ꯑꯦꯂꯣꯠꯃꯦꯟꯠ ꯇꯔꯤꯛꯇꯒꯤ ꯇꯣꯉꯥꯟꯅ ꯍꯧꯏ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯑꯍꯧꯕ ꯁꯦꯌꯔ ꯂꯣꯡ-ꯇꯔꯝ ꯑꯣꯏꯔꯕꯁꯨ ꯃꯈꯣꯌ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯑꯣꯏꯕ ꯌꯥꯏ꯫',
            'ꯁꯦꯌꯔ ꯐꯪꯕ ꯑꯁꯤ ꯌꯣꯟꯕ ꯅꯠꯇꯦ꯫ ꯑꯩꯈꯣꯌꯒꯤ ꯈꯪꯕꯗꯥ ꯇꯦꯛꯁ ꯌꯣꯟꯕ ꯃꯇꯝꯗ ꯈꯛꯇ ꯂꯥꯛꯏ, ꯑꯗꯨꯒꯤ ꯃꯇꯝꯗ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯇꯔꯤꯛ ꯑꯁꯤ ꯁꯤꯖꯤꯟꯅꯩ꯫',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'ꯀꯔꯄꯣꯔꯦꯠ ꯑꯦꯛꯁꯟ',
    'What did the company do?':
        'ꯀꯝꯄꯅꯤꯅ ꯀꯔꯤ ꯇꯧꯈꯤꯕꯒꯦ?',
    'Bonus issue':
        'ꯕꯣꯅꯁ ꯏꯁ꯭ꯌꯨ',
    'Rights issue':
        'ꯔꯥꯏꯠꯁ ꯏꯁ꯭ꯌꯨ',
    'Demerger':
        'ꯗꯤꯃꯔꯖꯔ',
    'Are the shares listed on a stock exchange in India?':
        'ꯁꯦꯌꯔꯁꯤꯡ ꯚꯥꯔꯠꯀꯤ ꯁ꯭ꯇꯣꯛ ꯑꯦꯛꯁꯦꯟꯖ ꯑꯃꯗ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕꯔ?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ: ꯊꯥ 12ꯒꯤ ꯃꯇꯨꯡꯗ ꯂꯣꯡ-ꯇꯔꯝ꯫ ꯅꯠꯔꯕꯗꯤ ꯊꯥ 24ꯒꯤ ꯃꯇꯨꯡꯗ (ꯁꯦꯛꯁꯟ 2(101))',
    'Your shares before it':
        'ꯃꯗꯨꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯁꯦꯌꯔ',
    'Number of shares you held':
        'ꯅꯍꯥꯛꯀꯤ ꯂꯩꯔꯝꯕ ꯁꯦꯌꯔꯒꯤ ꯃꯁꯤꯡ',
    'Before the bonus, rights or demerger':
        'ꯕꯣꯅꯁ, ꯔꯥꯏꯠꯁ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯃꯔꯖꯔꯒꯤ ꯃꯃꯥꯡꯗ',
    'What you paid for them, in all':
        'ꯃꯈꯣꯌꯒꯤꯗꯃꯛ ꯄꯨꯝꯅꯃꯛ ꯀꯌꯥ ꯄꯤꯈꯤꯕꯒꯦ',
    '₹, with the charges of buying':
        '₹, ꯂꯩꯕꯒꯤ ꯆꯥꯔꯖ ꯌꯥꯎꯅ',
    'Date you bought them':
        'ꯅꯍꯥꯛꯅ ꯃꯈꯣꯌ ꯀꯗꯥꯏꯗ ꯂꯩꯈꯤꯕꯒꯦ',
    'Shares bought on different days: one purchase at a time':
        'ꯇꯣꯉꯥꯟꯕ ꯅꯨꯃꯤꯠꯇ ꯂꯩꯈꯤꯕ ꯁꯦꯌꯔ: ꯑꯃꯨꯛꯇ ꯂꯩꯕ ꯑꯃ',
    'The company’s terms':
        'ꯀꯝꯄꯅꯤꯒꯤ ꯊꯧꯔꯥꯡꯁꯤꯡ',
    'New shares in the ratio':
        'ꯔꯦꯁꯤꯑꯣꯗ ꯑꯅꯧꯕ ꯁꯦꯌꯔ',
    'The first number: 1 in a 1:2 ratio':
        'ꯑꯍꯥꯅꯕ ꯃꯁꯤꯡ: 1:2 ꯔꯦꯁꯤꯑꯣꯗ 1',
    'For every this many shares held':
        'ꯁꯦꯌꯔ ꯑꯁꯨꯛ ꯈꯨꯗꯤꯡꯗ',
    'The second number: 2 in a 1:2 ratio':
        'ꯑꯅꯤꯁꯨꯕ ꯃꯁꯤꯡ: 1:2 ꯔꯦꯁꯤꯑꯣꯗ 2',
    'Date of allotment':
        'ꯑꯦꯂꯣꯠꯃꯦꯟꯠ (allotment) ꯇꯔꯤꯛ',
    'For rights you sold, the date of the offer':
        'ꯌꯣꯟꯈꯤꯕ ꯔꯥꯏꯠꯁꯀꯤꯗꯃꯛ ꯑꯣꯐꯔ ꯇꯔꯤꯛ',
    'Did you take the rights shares?':
        'ꯅꯍꯥꯛꯅ ꯔꯥꯏꯠꯁ ꯁꯦꯌꯔ ꯂꯧꯈꯤꯕꯔ?',
    'Yes, I paid for them':
        'ꯍꯣꯌ, ꯑꯩꯅ ꯁꯦꯜ ꯄꯤꯈꯤ',
    'No, I sold or gave up the right':
        'ꯅꯠꯇꯦ, ꯑꯩꯅ ꯍꯛ ꯑꯗꯨ ꯌꯣꯟꯈꯤ ꯅꯠꯇ꯭ꯔꯒ ꯊꯥꯗꯣꯀꯈꯤ',
    'Price paid per rights share':
        'ꯔꯥꯏꯠꯁ ꯁꯦꯌꯔ ꯑꯃꯗ ꯄꯤꯈꯤꯕ ꯃꯃꯜ',
    '₹, as in the offer':
        '₹, ꯑꯣꯐꯔꯗ ꯂꯩꯕꯒꯨꯝꯅ',
    'What did the company publish?':
        'ꯀꯝꯄꯅꯤꯅ ꯀꯔꯤ ꯐꯣꯡꯗꯣꯀꯈꯤꯕꯒꯦ?',
    'Net book value and net worth':
        'ꯅꯦꯠ ꯕꯨꯛ ꯚꯦꯜꯌꯨ ꯑꯃꯁꯨꯡ ꯅꯦꯠꯋꯔꯊ',
    'A cost split percentage':
        'ꯃꯃꯜ ꯈꯥꯌꯗꯣꯀꯄꯒꯤ ꯆꯥꯡꯊꯣꯛ',
    'Net book value of the assets transferred':
        'ꯗꯤꯃꯔꯖꯔꯗ ꯊꯥꯗꯣꯀꯈꯤꯕ ꯄꯣꯠꯂꯃꯁꯤꯡꯒꯤ ꯅꯦꯠ ꯕꯨꯛ ꯚꯦꯜꯌꯨ (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'ꯀꯝꯄꯅꯤꯅ ꯐꯣꯡꯗꯣꯀꯈꯤꯕꯒꯨꯝꯅ, ꯌꯨꯅꯤꯠ ꯑꯃꯠꯇꯗ, ꯈꯨꯗꯝ ₹ ꯀ꯭ꯔꯣꯔ',
    'Net worth of the company before the demerger':
        'ꯗꯤꯃꯔꯖꯔꯒꯤ ꯃꯃꯥꯡꯗ ꯀꯝꯄꯅꯤꯒꯤ ꯅꯦꯠꯋꯔꯊ',
    'Paid-up capital plus general reserves, in the same unit':
        'ꯄꯤꯔꯦꯡꯕ ꯀꯦꯄꯤꯇꯦꯜ ꯑꯃꯁꯨꯡ ꯖꯦꯅꯦꯔꯦꯜ ꯔꯤꯖꯥꯔꯕ, ꯌꯨꯅꯤꯠ ꯑꯗꯨꯃꯛꯇ',
    'Share of the cost for the new company, in %':
        'ꯑꯅꯧꯕ ꯀꯝꯄꯅꯤꯒꯤ ꯁꯔꯨꯛꯀꯤ ꯃꯃꯜ, %ꯗ',
    'From the company’s note to shareholders':
        'ꯁꯦꯌꯔ ꯍꯣꯜꯗꯔꯁꯤꯡꯒꯤꯗꯃꯛ ꯀꯝꯄꯅꯤꯒꯤ ꯅꯣꯠꯇꯒꯤ',
    'Enter your shares and the company’s terms to see each lot.':
        'ꯂꯣꯠ ꯈꯨꯗꯤꯡꯃꯛ ꯌꯦꯡꯅꯕ ꯅꯍꯥꯛꯀꯤ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯀꯝꯄꯅꯤꯒꯤ ꯊꯧꯔꯥꯡꯁꯤꯡ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Your lots':
        'ꯅꯍꯥꯛꯀꯤ ꯂꯣꯠꯁꯤꯡ',
    'Short-term or long-term on the sale date':
        'ꯌꯣꯟꯕ ꯇꯔꯤꯛꯇ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯡ-ꯇꯔꯝ',
    'Tax on the shares you sell':
        'ꯌꯣꯟꯕ ꯁꯦꯌꯔꯗ ꯇꯦꯛꯁ',
    'Check the dates.':
        'ꯇꯔꯤꯀꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'Enter the number of shares you held and the date you bought them.':
        'ꯅꯍꯥꯛꯀꯤ ꯂꯩꯔꯝꯕ ꯁꯦꯌꯔꯒꯤ ꯃꯁꯤꯡ ꯑꯃꯁꯨꯡ ꯂꯩꯈꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Enter what you paid for the shares.':
        'ꯁꯦꯌꯔꯒꯤꯗꯃꯛ ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ ꯑꯗꯨ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Enter the ratio: new shares for every so many shares held.':
        'ꯔꯦꯁꯤꯑꯣ ꯍꯥꯞꯄꯤꯌꯨ: ꯁꯦꯌꯔ ꯑꯁꯨꯛ ꯈꯨꯗꯤꯡꯗ ꯑꯅꯧꯕ ꯁꯦꯌꯔ ꯀꯌꯥ꯫',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'ꯔꯦꯁꯤꯑꯣ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯅ ꯑꯅꯧꯕ ꯁꯦꯌꯔ ꯑꯃꯠꯇ ꯐꯪꯗꯦ꯫ ꯔꯦꯁꯤꯑꯣ ꯑꯃꯁꯨꯡ ꯁꯦꯌꯔꯒꯤ ꯃꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'Enter the date of the offer.':
        'ꯑꯣꯐꯔ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Enter the date of allotment.':
        'ꯑꯦꯂꯣꯠꯃꯦꯟꯠ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'ꯑꯦꯂꯣꯠꯃꯦꯟꯠ ꯇꯔꯤꯛ ꯑꯁꯤ ꯁꯦꯌꯔ ꯂꯩꯈꯤꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯃꯥꯡꯗ ꯂꯩ꯫ ꯇꯔꯤꯛ ꯑꯅꯤꯃꯛ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'Enter the price you paid per rights share.':
        'ꯔꯥꯏꯠꯁ ꯁꯦꯌꯔ ꯑꯃꯗ ꯄꯤꯈꯤꯕ ꯃꯃꯜ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Enter the net book value and the net worth the company published.':
        'ꯀꯝꯄꯅꯤꯅ ꯐꯣꯡꯗꯣꯀꯈꯤꯕ ꯅꯦꯠ ꯕꯨꯛ ꯚꯦꯜꯌꯨ ꯑꯃꯁꯨꯡ ꯅꯦꯠꯋꯔꯊ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'ꯅꯦꯠ ꯕꯨꯛ ꯚꯦꯜꯌꯨ ꯑꯁꯤ ꯅꯦꯠꯋꯔꯊꯇꯒꯤ ꯍꯦꯟꯏ: ꯃꯁꯤꯅ ꯑꯅꯧꯕ ꯁꯦꯌꯔꯗ ꯅꯍꯥꯛꯀꯤ ꯃꯃꯜ ꯄꯨꯝꯅꯃꯛꯇꯒꯤꯁꯨ ꯍꯦꯟꯅ ꯆꯠꯀꯅꯤ꯫ ꯀꯝꯄꯅꯤꯒꯤ ꯃꯁꯤꯡꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'Lot':
        'ꯂꯣꯠ',
    'Shares':
        'ꯁꯦꯌꯔ',
    'Cost per share':
        'ꯁꯦꯌꯔ ꯑꯃꯒꯤ ꯃꯃꯜ',
    'Held from':
        'ꯀꯔꯤ ꯇꯔꯤꯛꯇꯒꯤ',
    'Long-term if sold from':
        'ꯇꯔꯤꯛ ꯑꯁꯤꯗꯒꯤ ꯌꯣꯟꯂꯕꯗꯤ ꯂꯣꯡ-ꯇꯔꯝ',
    'Original shares':
        'ꯑꯍꯧꯕ ꯁꯦꯌꯔ',
    'Original shares, after the demerger':
        'ꯑꯍꯧꯕ ꯁꯦꯌꯔ, ꯗꯤꯃꯔꯖꯔꯒꯤ ꯃꯇꯨꯡꯗ',
    'Bonus shares':
        'ꯕꯣꯅꯁ ꯁꯦꯌꯔ',
    'Rights shares':
        'ꯔꯥꯏꯠꯁ ꯁꯦꯌꯔ',
    'Rights entitlement sold':
        'ꯌꯣꯟꯈꯤꯕ ꯔꯥꯏꯠꯁꯀꯤ ꯍꯛ',
    'New company’s shares':
        'ꯑꯅꯧꯕ ꯀꯝꯄꯅꯤꯒꯤ ꯁꯦꯌꯔ',
    'New shares':
        'ꯑꯅꯧꯕ ꯁꯦꯌꯔ',
    'Cost of the bonus shares':
        'ꯕꯣꯅꯁ ꯁꯦꯌꯔꯒꯤ ꯃꯃꯜ',
    'Nil (section 90(6)(d))':
        'ꯂꯩꯇꯦ (ꯁꯦꯛꯁꯟ 90(6)(d))',
    'Cost of the rights shares':
        'ꯔꯥꯏꯠꯁ ꯁꯦꯌꯔꯒꯤ ꯃꯃꯜ',
    'Cost of the rights entitlement':
        'ꯔꯥꯏꯠꯁꯀꯤ ꯍꯛꯀꯤ ꯃꯃꯜ',
    'Nil (section 90(6)(b))':
        'ꯂꯩꯇꯦ (ꯁꯦꯛꯁꯟ 90(6)(b))',
    'New company’s share of the cost':
        'ꯑꯅꯧꯕ ꯀꯝꯄꯅꯤꯒꯤ ꯁꯔꯨꯛꯀꯤ ꯃꯃꯜ',
    'Left with the original shares':
        'ꯑꯍꯧꯕ ꯁꯦꯌꯔꯗ ꯂꯦꯝꯂꯤꯕ ꯃꯃꯜ',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'ꯔꯥꯏꯠꯁꯀꯤ ꯍꯛ ꯑꯁꯤ ꯊꯥ 12ꯒꯤ ꯅꯤꯌꯃꯒꯤꯗꯃꯛ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯑꯣꯏꯅ ꯂꯧꯕꯔ ꯅꯠꯇꯕꯔ ꯍꯥꯌꯕꯗꯨ ꯃꯐꯝ ꯑꯁꯤꯗ ꯂꯦꯞꯄꯤꯗꯦ꯫ ꯍꯛ ꯃꯌꯥꯝꯅ ꯑꯣꯐꯔꯒꯤ ꯃꯇꯨꯡꯗ ꯍꯞꯇꯥ ꯈꯔꯒꯤ ꯃꯅꯨꯡꯗ ꯌꯣꯟꯊꯣꯛꯏ, ꯃꯁꯤ ꯀꯔꯝꯅ ꯑꯣꯏꯔꯕꯁꯨ ꯁꯣꯔꯠ-ꯇꯔꯝꯅꯤ꯫',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'ꯑꯩꯈꯣꯌꯒꯤ ꯈꯪꯕꯗꯥ ꯑꯅꯧꯕ ꯀꯝꯄꯅꯤ ꯑꯗꯨ ꯚꯥꯔꯠꯀꯤ ꯀꯝꯄꯅꯤ ꯑꯣꯏꯔꯕꯗꯤ ꯈꯛꯇ ꯃꯗꯨꯒꯤ ꯁꯦꯌꯔꯁꯤꯡꯅ ꯅꯍꯥꯛꯀꯤ ꯂꯩꯈꯤꯕ ꯇꯔꯤꯛ ꯊꯝꯏ (ꯁꯦꯛꯁꯟ 2(101))꯫ ꯅꯦꯠꯋꯔꯊ ꯍꯥꯌꯕꯗꯤ ꯗꯤꯃꯔꯖꯔꯒꯤ ꯃꯃꯥꯡꯗ ꯀꯝꯄꯅꯤꯒꯤ ꯂꯦꯕꯛꯇ ꯂꯩꯕ ꯄꯤꯔꯦꯡꯕ ꯁꯦꯌꯔ ꯀꯦꯄꯤꯇꯦꯜ ꯑꯃꯁꯨꯡ ꯖꯦꯅꯦꯔꯦꯜ ꯔꯤꯖꯥꯔꯕꯅꯤ (ꯁꯦꯛꯁꯟ 73(2)(c))꯫ ꯀꯝꯄꯅꯤꯅ ꯐꯣꯡꯗꯣꯀꯈꯤꯕ ꯃꯁꯤꯡꯁꯤꯡ ꯈꯛꯇ ꯁꯤꯖꯤꯟꯅꯕꯤꯌꯨ꯫',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'ꯁꯦꯌꯔꯒꯤ ꯁꯔꯨꯀꯁꯤꯡ ꯊꯥꯗꯣꯀꯈ꯭ꯔꯦ; ꯀꯝꯄꯅꯤꯁꯤꯡꯅ ꯃꯌꯥꯝꯅ ꯃꯗꯨꯒꯤ ꯃꯍꯨꯠꯇ ꯁꯦꯜ ꯄꯤ꯫ ꯅꯍꯥꯛꯀꯤ ꯗꯤꯃꯦꯠ ꯑꯦꯀꯥꯎꯟꯇꯇ ꯁꯦꯌꯔꯒꯤ ꯃꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 ꯐꯦꯕꯔꯨꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯥꯡꯗ ꯂꯩꯈꯤꯕ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ, ꯅꯠꯇ꯭ꯔꯒ ꯃꯗꯨꯒꯤ ꯃꯃꯥꯡꯗ ꯑꯦꯂꯣꯠ ꯇꯧꯈꯤꯕ ꯕꯣꯅꯁ ꯁꯦꯌꯔꯅ ꯍꯦꯟꯕ ꯃꯃꯜ ꯂꯧꯕ ꯌꯥꯏ: 31 ꯖꯅꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯜ (ꯁꯦꯛꯁꯟ 90(7))꯫ ꯁꯦꯌꯔ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔꯅ ꯃꯗꯨ ꯊꯤꯒꯠꯂꯤ꯫',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 ꯑꯦꯞꯔꯤꯜ 2001ꯒꯤ ꯃꯃꯥꯡꯗꯒꯤ ꯊꯝꯂꯤꯕ ꯁꯦꯌꯔꯒꯤꯗꯃꯛ ꯃꯃꯂꯒꯤ ꯃꯍꯨꯠꯇ 1 ꯑꯦꯞꯔꯤꯜ 2001ꯒꯤ ꯚꯦꯜꯌꯨ ꯂꯧꯕ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 90(9)(a))꯫',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ꯫ ꯑꯁꯦꯡꯕ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯇꯔꯤꯀꯁꯤꯡ ꯀꯝꯄꯅꯤꯒꯤ ꯅꯣꯇꯤꯁ ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ ꯀꯟꯠꯔꯦꯛꯠ ꯅꯣꯠꯅ ꯂꯦꯞꯄꯤ꯫ ꯁꯦꯌꯔ ꯐꯪꯕ ꯑꯁꯤ ꯌꯣꯟꯕ ꯅꯠꯇꯦ: ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯇꯔꯤꯛ ꯌꯣꯟꯕ ꯃꯇꯝꯗ ꯁꯤꯖꯤꯟꯅꯩ꯫',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     'ꯕꯣꯅꯁ ꯁꯦꯌꯔ $1$2$3, ꯃꯃꯜ $4ꯂꯩꯇꯦ$5'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ꯔꯥꯏꯠꯁ ꯁꯦꯌꯔ $1$2$3, ꯃꯃꯜ $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'ꯌꯣꯟꯈꯤꯕ ꯔꯥꯏꯠꯁꯀꯤ ꯍꯛ: ꯃꯃꯜ $1ꯂꯩꯇꯦ$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'ꯅꯍꯥꯛꯀꯤ ꯃꯃꯂꯗꯒꯤ $1$2$3 ꯑꯅꯧꯕ ꯀꯝꯄꯅꯤꯒꯤ ꯁꯦꯌꯔꯗ ꯆꯠꯏ'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'ꯅꯍꯥꯛꯀꯤ ꯕꯣꯅꯁ ꯁꯦꯌꯔ $1ꯗꯒꯤ ꯊꯤꯡꯏ, ꯃꯗꯨ ꯑꯦꯂꯣꯠꯃꯦꯟꯠ ꯇꯔꯤꯛꯅꯤ (ꯁꯦꯛꯁꯟ 2(101))꯫ ꯑꯍꯧꯕ ꯁꯦꯌꯔꯁꯤꯡꯅ ꯃꯈꯣꯌꯒꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯇꯔꯤꯛ ꯊꯝꯏ꯫'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'ꯅꯍꯥꯛꯀꯤ ꯔꯥꯏꯠꯁ ꯁꯦꯌꯔ $1ꯗꯒꯤ ꯊꯤꯡꯏ, ꯃꯗꯨ ꯑꯦꯂꯣꯠꯃꯦꯟꯠ ꯇꯔꯤꯛꯅꯤ (ꯁꯦꯛꯁꯟ 2(101))꯫ ꯑꯍꯧꯕ ꯁꯦꯌꯔꯁꯤꯡꯅ ꯃꯈꯣꯌꯒꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯇꯔꯤꯛ ꯊꯝꯏ꯫'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'ꯍꯛꯀꯤꯗꯃꯛ ꯐꯪꯈꯤꯕ ꯃꯃꯜ ꯄꯨꯝꯅꯃꯛ, ꯌꯣꯟꯕꯒꯤ ꯆꯥꯔꯖ ꯀꯛꯊꯣꯛꯇꯨꯅ, ꯒꯦꯟꯅꯤ꯫ ꯃꯁꯤ $1ꯗꯒꯤ ꯊꯤꯡꯏ, ꯃꯗꯨ ꯑꯣꯐꯔ ꯇꯔꯤꯛꯅꯤ (ꯁꯦꯛꯁꯟ 2(101))꯫'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'ꯂꯣꯠ ꯑꯅꯤꯃꯛ $1ꯗꯒꯤ ꯊꯤꯡꯏ, ꯅꯍꯥꯛꯅ ꯑꯍꯧꯕ ꯁꯦꯌꯔ ꯂꯩꯈꯤꯕ ꯅꯨꯃꯤꯠ (ꯁꯦꯛꯁꯟ 2(101))꯫ ꯑꯅꯤꯃꯛꯀꯤ ꯃꯃꯜ ꯄꯨꯟꯁꯤꯟꯂꯕꯗꯤ ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ $2꯫'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, ꯃꯄꯨꯡ ꯐꯥꯕ ꯁꯦꯌꯔ ꯈꯛꯇ'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (ꯁꯦꯛꯁꯟ 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (ꯁꯦꯛꯁꯟ 73, ꯇꯦꯕꯜ: ꯃꯁꯤꯡ 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (ꯁꯦꯛꯁꯟ 73, ꯇꯦꯕꯜ: ꯃꯁꯤꯡ 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (ꯃꯁꯤꯡ 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'ꯀꯝꯄꯅꯤꯅ ꯄꯤꯕ ꯆꯥꯡꯊꯣꯛ ꯍꯥꯞꯄꯤꯌꯨ, $1ꯗꯒꯤ ꯍꯦꯟꯅ ꯑꯃꯁꯨꯡ $2 ꯐꯥꯑꯣꯕ꯫'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'ꯁꯦꯌꯔ $1, ꯃꯃꯜ $2, $3ꯗꯒꯤ'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
