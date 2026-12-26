"""mni page mni/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ꯀꯝꯞꯂꯥꯏꯌꯦꯟꯁ ꯆꯩꯔꯥꯛ ꯊꯤꯕ',
    title='ꯃꯥꯡꯈꯤꯕ ꯐꯥꯏꯂꯤꯡꯒꯤ ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯐꯤ ꯑꯃꯁꯨꯡ ꯆꯩꯔꯥꯛ: ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯈ꯭ꯕꯥꯏꯗꯒꯤ ꯍꯦꯟꯕ ꯉꯝꯈꯩ' + " | " + C.SITE_NAME,
    desc='ꯔꯤꯇꯔꯟ, TDS ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ, ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ, SFT ꯅꯠꯇ꯭ꯔꯒ ꯅꯣꯇꯤꯁ ꯃꯥꯡꯈꯤꯕꯔ? ꯏꯅꯀꯝ ꯇꯦꯛꯁ Act, 2025ꯒꯤ ꯃꯈꯥꯗ ꯐꯤ ꯅꯠꯇ꯭ꯔꯒ ꯆꯩꯔꯥꯛ, ꯃꯁꯤꯒꯤ ꯉꯝꯈꯩ ꯑꯃꯁꯨꯡ ꯁꯦꯛꯁꯟ꯫',
    blurb='ꯔꯤꯇꯔꯟ, TDS ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ, ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ ꯅꯠꯇ꯭ꯔꯒ ꯅꯣꯇꯤꯁ ꯃꯥꯡꯈꯤꯕꯔ? ꯐꯤ ꯅꯠꯇ꯭ꯔꯒ ꯆꯩꯔꯥꯛ, ꯑꯃꯁꯨꯡ ꯃꯗꯨ ꯈ꯭ꯕꯥꯏꯗꯒꯤ ꯍꯦꯟꯅ ꯀꯌꯥ ꯑꯣꯏꯕ ꯌꯥꯕꯒꯦ꯫',
    h1='ꯀꯝꯞꯂꯥꯏꯌꯦꯟꯁ ꯆꯩꯔꯥꯛ ꯊꯤꯕ',
    lede='ꯀꯔꯤ ꯃꯥꯡꯈꯤꯕꯒꯦ ꯑꯃꯁꯨꯡ ꯀꯌꯥ ꯊꯦꯡꯈꯤꯕꯒꯦ ꯈꯟꯕꯤꯌꯨ꯫ ꯃꯁꯤ ꯐꯤꯅꯣ ꯆꯩꯔꯥꯛꯅꯣ, ꯁꯦꯜ, ꯈ꯭ꯕꯥꯏꯗꯒꯤ ꯍꯦꯟꯕ ꯉꯝꯈꯩ ꯑꯃꯁꯨꯡ ꯁꯦꯛꯁꯟ ꯎꯒꯅꯤ꯫ ꯑꯇꯣꯞꯄ ꯀꯦꯂꯀꯨꯂꯦꯇꯔ ꯑꯃꯅ ꯃꯄꯨꯡ ꯐꯥꯕ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤꯕ ꯃꯐꯃꯗ ꯃꯗꯨꯒꯤ ꯂꯤꯉ꯭ꯛ ꯐꯪꯒꯅꯤ꯫',
    small='ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ ꯑꯃꯁꯨꯡ ꯁꯦꯛꯁꯟ 172 ꯔꯤꯄꯣꯔꯠꯀꯤ ꯐꯤꯗ ꯅꯨꯃꯤꯠ 30 ꯐꯥꯑꯣꯕ ꯊꯦꯡꯕꯕꯨ “ꯊꯥ ꯑꯃ ꯐꯥꯑꯣꯕ” ꯍꯥꯌꯅ ꯂꯧꯏ꯫ ꯃꯁꯤꯅ ꯑꯥꯏꯅꯒꯤ ꯁꯦꯂꯁꯤꯡ ꯎꯠꯂꯤ; ꯆꯩꯔꯥꯛ ꯈꯔꯗ ꯑꯣꯐꯤꯁꯔꯅ ꯍꯟꯊꯅ ꯊꯝꯕ ꯌꯥꯏ, ꯅꯠꯇ꯭ꯔꯒ ꯃꯔꯝ ꯆꯨꯝꯂꯕꯗꯤ ꯀꯔꯤꯁꯨ ꯊꯃꯗꯦ꯫ ' + SHORT,
    secs=[
        ('ꯐꯤ ꯑꯃꯁꯨꯡ ꯆꯩꯔꯥꯛ ꯌꯦꯡꯕ ꯑꯃꯗ', [
            'ꯊꯦꯡꯅ ꯔꯤꯇꯔꯟ: ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ ₹5,00,000 ꯐꯥꯑꯣꯕ ꯑꯣꯏꯔꯕꯗꯤ ꯐꯤ ₹1,000, ꯅꯠꯇ꯭ꯔꯕꯗꯤ ₹5,000 (ꯁꯦꯛꯁꯟ 428(a), ꯑꯔꯤꯕ 234F); ꯊꯥ ꯃꯥꯄꯜ ꯃꯇꯨꯡꯒꯤ ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯅꯗꯁꯨ ꯐꯤ ꯑꯗꯨꯃꯛ (ꯁꯦꯛꯁꯟ 428(b))꯫ ꯊꯦꯡꯅ TDS ꯅꯠꯇ꯭ꯔꯒ TCS ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ: ꯅꯨꯃꯤꯠ ꯈꯨꯗꯤꯡꯗ ₹200, ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ TDS ꯐꯥꯑꯣꯕ (ꯁꯦꯛꯁꯟ 427(1), ꯑꯔꯤꯕ 234E); ꯊꯥ ꯑꯃꯗꯒꯤ ꯍꯦꯟꯅ ꯊꯦꯡꯂꯕꯗꯤ ₹10,000 ꯗꯒꯤ ₹1,00,000 ꯐꯥꯑꯣꯕ ꯆꯩꯔꯥꯛꯁꯨ (ꯁꯦꯛꯁꯟ 461)꯫',
            'ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ ꯔꯤꯄꯣꯔꯠ: ꯊꯥ ꯑꯃ ꯐꯥꯑꯣꯕ ꯊꯦꯡꯂꯕꯗꯤ ₹75,000, ꯃꯇꯨꯡꯗ ₹1,50,000 (ꯁꯦꯛꯁꯟ 428(c), ꯑꯔꯤꯕ 271B)꯫ ꯁꯦꯛꯁꯟ 172 ꯔꯤꯄꯣꯔꯠ: ₹50,000 ꯑꯃꯁꯨꯡ ₹1,00,000 (ꯁꯦꯛꯁꯟ 428(d))꯫ SFT: ꯅꯨꯃꯤꯠ ꯈꯨꯗꯤꯡꯗ ₹200, ꯈ꯭ꯕꯥꯏꯗꯒꯤ ꯍꯦꯟꯅ ₹1,00,000 (ꯁꯦꯛꯁꯟ 427(3)); ꯅꯣꯇꯤꯁꯀꯤ ꯃꯇꯨꯡꯗꯁꯨ ꯐꯥꯏꯜ ꯇꯧꯗ꯭ꯔꯕꯗꯤ ꯅꯨꯃꯤꯠ ꯈꯨꯗꯤꯡꯗ ₹1,000, ꯈ꯭ꯕꯥꯏꯗꯒꯤ ꯍꯦꯟꯅ ₹1,00,000 (ꯁꯦꯛꯁꯟ 454)꯫',
            'ꯑꯥꯙꯥꯔ-PAN ꯊꯦꯡꯅ ꯁꯝꯃꯤꯟꯅꯕ: ₹1,000 (ꯁꯦꯛꯁꯟ 430, ꯅꯤꯌꯝ 158(10))꯫ ꯍꯤꯁꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯊꯝꯗꯕ: ₹25,000 (ꯁꯦꯛꯁꯟ 441)꯫ ꯁꯦꯛꯁꯟ 268(1)ꯒꯤ ꯅꯣꯇꯤꯁꯇ ꯄꯥꯎꯈꯨꯝ ꯄꯤꯗꯕ: ꯑꯁꯣꯏꯕ ꯈꯨꯗꯤꯡꯗ ₹10,000 (ꯁꯦꯛꯁꯟ 465(1)(d))꯫ TDS ꯀꯛꯇꯕ: ꯇꯦꯛꯁ ꯑꯗꯨꯒ ꯃꯥꯟꯅꯕ (ꯁꯦꯛꯁꯟ 448)꯫ ꯉꯝꯈꯩꯗꯒꯤ ꯍꯦꯟꯕ ꯀꯦꯁ ꯂꯦꯅꯗꯦꯟ: ꯁꯦꯜ ꯑꯗꯨꯒ ꯃꯥꯟꯅꯕ (ꯁꯦꯛꯁꯟ 450, 451, 453)꯫ ꯏꯅꯀꯝ ꯍꯟꯊꯅ ꯎꯠꯄ: ꯃꯗꯨꯒꯤ ꯇꯦꯛꯁꯀꯤ 50%, ꯑꯔꯥꯅꯕ ꯄꯥꯎꯗ 200% (ꯁꯦꯛꯁꯟ 439)꯫',
        ]),
        ('ꯐꯤꯅꯣ ꯆꯩꯔꯥꯛꯅꯣ?', [
            'ꯐꯤ (ꯁꯦꯛꯁꯟ 427 ꯗꯒꯤ 430) ꯊꯦꯡꯂꯛꯄ ꯃꯇꯃꯗ ꯑꯥꯏꯅꯅ ꯂꯥꯀꯏ, ꯐꯥꯏꯜ ꯇꯧꯕꯒꯤ ꯃꯃꯥꯡꯗ ꯄꯤꯒꯗꯕꯅꯤ꯫ ꯁꯦꯛꯁꯟ 470ꯒꯤ ꯃꯔꯝ ꯆꯨꯝꯕꯒꯤ ꯊꯥꯗꯣꯀꯄ ꯑꯁꯤ ꯆꯩꯔꯥꯛꯀꯤꯗꯃꯛꯅꯤ, ꯐꯤꯒꯤꯗꯃꯛ ꯅꯠꯇꯦ ꯍꯥꯌꯅ Act ꯄꯥꯔꯒ ꯑꯩꯈꯣꯌꯅ ꯈꯉꯏ꯫ ꯆꯩꯔꯥꯛ ꯑꯁꯤ ꯇꯥꯕꯤꯕꯒꯤ ꯃꯇꯨꯡꯗ ꯑꯣꯔꯗꯔꯅ ꯊꯝꯃꯤ (ꯁꯦꯛꯁꯟ 471)꯫ Finance Act, 2026ꯅ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ, ꯁꯦꯛꯁꯟ 172 ꯔꯤꯄꯣꯔꯠ ꯑꯃꯁꯨꯡ ꯊꯦꯡꯅ SFTꯒꯤ ꯑꯔꯤꯕ ꯆꯩꯔꯥꯀꯁꯤꯡ ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27ꯗꯒꯤ ꯂꯦꯞꯄ ꯐꯤ ꯑꯣꯏꯍꯅꯈꯤ꯫',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'ꯀꯔꯤ ꯊꯣꯀꯈꯤꯕꯒꯦ',
    'What did you miss?':
        'ꯀꯔꯤ ꯃꯥꯡꯈꯤꯕꯒꯦ?',
    'Income tax return filed after the due date':
        'ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯇꯨꯡꯗ ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤ',
    'Revised return filed more than nine months after the tax year':
        'ꯇꯦꯛꯁ ꯆꯍꯤꯒꯤ ꯃꯇꯨꯡꯗ ꯊꯥ ꯃꯥꯄꯜꯗꯒꯤ ꯍꯦꯟꯅ ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯟ',
    'TDS or TCS statement filed late':
        'TDS ꯅꯠꯇ꯭ꯔꯒ TCS ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯊꯦꯡꯅ ꯐꯥꯏꯜ ꯇꯧꯈꯤ',
    'TDS not deducted or not paid':
        'TDS ꯀꯛꯈꯤꯗꯦ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤꯗꯦ',
    'Tax audit report late or not filed':
        'ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ ꯔꯤꯄꯣꯔꯠ ꯊꯦꯡꯈꯤ ꯅꯠꯇ꯭ꯔꯒ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯗꯦ',
    'Section 172 accountant’s report late (transfer pricing)':
        'ꯁꯦꯛꯁꯟ 172ꯒꯤ ꯑꯦꯀꯥꯎꯟꯇꯦꯟꯠ ꯔꯤꯄꯣꯔꯠ ꯊꯦꯡꯈꯤ (ꯠꯔꯥꯟꯁꯐꯔ ꯄ꯭ꯔꯥꯏꯁꯤꯡ)',
    'Statement of financial transactions (SFT) filed late':
        'ꯁꯦꯜ ꯂꯦꯅꯗꯦꯅꯒꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ (SFT) ꯊꯦꯡꯅ ꯐꯥꯏꯜ ꯇꯧꯈꯤ',
    'SFT still not filed after a notice':
        'ꯅꯣꯇꯤꯁꯀꯤ ꯃꯇꯨꯡꯗꯁꯨ SFT ꯐꯥꯏꯜ ꯇꯧꯈꯤꯗꯦ',
    'Aadhaar not linked to PAN in time':
        'ꯑꯥꯙꯥꯔ ꯃꯇꯝꯗ PAN ꯒ ꯁꯝꯃꯤꯟꯈꯤꯗꯦ',
    'Books of account not kept':
        'ꯍꯤꯁꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯊꯝꯈꯤꯗꯦ',
    'Notice under section 268(1) not answered':
        'ꯁꯦꯛꯁꯟ 268(1)ꯒꯤ ꯅꯣꯇꯤꯁꯇ ꯄꯥꯎꯈꯨꯝ ꯄꯤꯈꯤꯗꯦ',
    'Cash loan, receipt or repayment over the limit':
        'ꯉꯝꯈꯩꯗꯒꯤ ꯍꯦꯟꯕ ꯀꯦꯁ ꯂꯣꯟ, ꯐꯪꯕ ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯅ ꯄꯤꯕ',
    'Income under-reported in the return':
        'ꯔꯤꯇꯔꯅꯗ ꯏꯅꯀꯝ ꯍꯟꯊꯅ ꯎꯠꯈꯤ',
    'Days late':
        'ꯊꯦꯡꯅꯈꯤꯕ ꯅꯨꯃꯤꯠ',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ ꯔꯤꯄꯣꯔꯠ, ꯁꯦꯛꯁꯟ 172 ꯔꯤꯄꯣꯔꯠ ꯑꯃꯁꯨꯡ SFTꯒꯤꯗꯃꯛ: ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯇꯒꯤ (ꯅꯠꯇ꯭ꯔꯒ ꯅꯣꯇꯤꯁꯀꯤ ꯃꯇꯝ ꯂꯣꯏꯔꯕꯗꯒꯤ) ꯐꯥꯏꯜ ꯇꯧꯔꯤꯕ ꯅꯨꯃꯤꯠ ꯐꯥꯑꯣꯕꯒꯤ ꯅꯨꯃꯤꯠ',
    'Amount involved':
        'ꯃꯔꯤ ꯂꯩꯅꯕ ꯁꯦꯜ',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'ꯊꯦꯡꯅ ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯅꯒꯤꯗꯃꯛ ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ; TDSꯀꯤꯗꯃꯛ ꯀꯛꯇꯕ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯗꯕ ꯇꯦꯛꯁ; ꯀꯦꯁ ꯂꯣꯟ, ꯐꯪꯕ ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯅ ꯄꯤꯕꯒꯤꯗꯃꯛ ꯀꯦꯁꯀꯤ ꯁꯦꯜ',
    'Fee or penalty':
        'ꯐꯤ ꯅꯠꯇ꯭ꯔꯒ ꯆꯩꯔꯥꯛ',
    'Pick what you missed.':
        'ꯀꯔꯤ ꯃꯥꯡꯈꯤꯕꯒꯦ ꯈꯟꯕꯤꯌꯨ꯫',
    'Days and amounts can’t be below zero.':
        'ꯅꯨꯃꯤꯠ ꯑꯃꯁꯨꯡ ꯁꯦꯜ ꯁꯨꯟꯌꯗꯒꯤ ꯍꯟꯊꯕ ꯌꯥꯔꯣꯏ꯫',
    'Enter the number of days late.':
        'ꯊꯦꯡꯅꯈꯤꯕ ꯅꯨꯃꯤꯠꯀꯤ ꯃꯁꯤꯡ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Enter your total income for the year.':
        'ꯆꯍꯤꯒꯤ ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Enter the tax not deducted or not paid.':
        'ꯀꯛꯇꯕ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯗꯕ ꯇꯦꯛꯁ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Enter the cash amount.':
        'ꯀꯦꯁꯀꯤ ꯁꯦꯜ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'ꯊꯥ ꯑꯃꯒꯤ ꯃꯅꯥꯛꯇ: ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯅꯨꯃꯤꯠ 30 ꯐꯥꯑꯣꯕ ꯊꯥ ꯑꯃ ꯍꯥꯌꯅ ꯂꯧꯏ꯫ ꯅꯨꯃꯤꯠ 28 ꯗꯒꯤ 31 ꯐꯥꯑꯣꯕ ꯊꯦꯡꯕ ꯑꯁꯤ ꯊꯥ ꯑꯗꯨꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ ꯀꯅꯥꯒꯤ ꯃꯥꯏꯀꯩꯗꯁꯨ ꯆꯦꯟꯕ ꯌꯥꯏ꯫',
    'Fixed amount':
        'ꯂꯦꯞꯄ ꯁꯦꯜ',
    'The TDS or TCS in the statement':
        'ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ TDS ꯅꯠꯇ꯭ꯔꯒ TCS',
    'The tax not deducted or not paid':
        'ꯀꯛꯇꯕ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯗꯕ ꯇꯦꯛꯁ',
    'Fixed amount for each default':
        'ꯑꯁꯣꯏꯕ ꯈꯨꯗꯤꯡꯗ ꯂꯦꯞꯄ ꯁꯦꯜ',
    'The amount in cash':
        'ꯀꯦꯁꯀꯤ ꯁꯦꯜ',
    'Set by the tax on the under-reported income':
        'ꯍꯟꯊꯅ ꯎꯠꯈꯤꯕ ꯏꯅꯀꯝꯒꯤ ꯇꯦꯛꯁꯀꯤ ꯃꯇꯨꯡ ꯏꯟꯅ',
    'Equal to the tax not deducted or not paid':
        'ꯀꯛꯇꯕ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯗꯕ ꯇꯦꯛꯁꯀ ꯃꯥꯟꯅꯕ',
    'Equal to the amount taken, received or repaid in cash':
        'ꯀꯦꯁꯇ ꯂꯧꯈꯤꯕ, ꯐꯪꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯅ ꯄꯤꯈꯤꯕ ꯁꯦꯂꯒ ꯃꯥꯟꯅꯕ',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'ꯅꯍꯥꯛꯅ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕ ꯇꯉꯥꯏꯐꯗꯕ ꯅꯠꯇ꯭ꯔꯕꯗꯤ ꯐꯤ ꯂꯩꯇꯦ꯫ ꯄꯤꯗ꯭ꯔꯤꯕ ꯇꯦꯛꯁꯇ ꯊꯥ ꯈꯨꯗꯤꯡꯗ 1% ꯏꯟꯇꯔꯦꯁꯠ ꯇꯣꯉꯥꯟꯅ (ꯁꯦꯛꯁꯟ 423)꯫',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'ꯇꯦꯛꯁ ꯆꯍꯤ ꯂꯣꯏꯔꯕꯥ ꯊꯥ ꯃꯥꯄꯜꯗꯒꯤ ꯍꯦꯟꯅ ꯃꯇꯨꯡꯗ ꯐꯥꯏꯜ ꯇꯧꯔꯕ ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯅꯗ ꯆꯠꯂꯤ꯫ ꯁꯦꯛꯁꯟ 263(5)ꯅ ꯊꯥ ꯇꯔꯥꯅꯤꯊꯣꯏ ꯐꯥꯑꯣꯕ ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯟ ꯌꯥꯍꯜꯂꯤ꯫',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'ꯀꯛꯇꯕ ꯅꯠꯇ꯭ꯔꯒ ꯊꯦꯡꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯔꯕ TDSꯇ ꯏꯟꯇꯔꯦꯁꯠꯁꯨ ꯂꯥꯀꯏ (ꯁꯦꯛꯁꯟ 398(3))꯫',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'Finance Act, 2026ꯅ ꯆꯩꯔꯥꯛ ꯑꯁꯤ ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27ꯗꯒꯤ ꯂꯦꯞꯄ ꯐꯤ ꯑꯣꯏꯍꯅꯈꯤ꯫',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'ꯁꯦꯛꯁꯟ 508(7)ꯒꯤ ꯅꯣꯇꯤꯁꯀꯤ ꯃꯇꯨꯡꯗꯁꯨ ꯐꯥꯏꯜ ꯇꯧꯗ꯭ꯔꯕꯗꯤ ꯁꯦꯛꯁꯟ 454ꯒꯤ ꯆꯩꯔꯥꯛꯁꯨ ꯂꯥꯛꯄ ꯌꯥꯏ: ꯃꯗꯨ ꯌꯦꯡꯅꯕ ꯑꯣꯞꯁꯟ ꯑꯗꯨ ꯈꯟꯕꯤꯌꯨ꯫',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯅꯤꯌꯃꯁꯤꯡ, 2026ꯒꯤ ꯅꯤꯌꯝ 158(10)ꯅ ꯐꯤ ꯑꯁꯤ ꯂꯦꯞꯄꯤ꯫ ꯐꯤ ꯄꯤꯗꯨꯅ ꯑꯥꯙꯥꯔ ꯁꯝꯃꯤꯟꯕ ꯐꯥꯑꯣꯕ ꯅꯍꯥꯛꯀꯤ PAN ꯊꯕꯛ ꯇꯧꯗꯅ ꯂꯩꯒꯅꯤ (ꯅꯤꯌꯝ 162)꯫',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'ꯊꯦꯡꯂꯕꯁꯨ ꯅꯣꯇꯤꯁꯇ ꯄꯥꯎꯈꯨꯝ ꯄꯤꯕꯤꯌꯨ, ꯑꯃꯁꯨꯡ ꯄꯥꯎꯈꯨꯃꯒꯤ ꯈꯨꯗꯝ ꯊꯝꯕꯤꯌꯨ꯫',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'ꯀꯦꯁꯀꯤ ꯉꯝꯈꯩ ꯆꯠꯂꯤꯕꯔ ꯍꯥꯌꯕꯁꯤ ꯁꯦꯜ, ꯃꯤꯑꯣꯏ ꯑꯃꯁꯨꯡ ꯁꯦꯂꯒꯤ ꯃꯈꯂꯗ ꯃꯈꯥ ꯄꯣꯟꯏ: ꯃꯥꯡꯂꯣꯃꯗ ꯆꯠꯠꯔꯤꯉꯩꯗ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'ꯇꯦꯛꯁ, ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯍꯦꯅꯒꯠꯂꯕ ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯄꯤꯗꯨꯅ ꯑꯄꯤꯜ ꯇꯧꯗ꯭ꯔꯕꯗꯤ ꯃꯥꯐꯀꯤ ꯂꯝꯕꯤ ꯍꯥꯡꯗꯣꯛꯂꯤ (ꯁꯦꯛꯁꯟ 440)꯫',
    'Fee':
        'ꯐꯤ',
    'Penalty':
        'ꯆꯩꯔꯥꯛ',
    'Penalty that can be imposed':
        'ꯊꯝꯕ ꯌꯥꯕ ꯆꯩꯔꯥꯛ',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'ꯃꯈꯥꯗ ꯂꯤꯉ꯭ꯛ ꯇꯧꯔꯕ ꯀꯦꯂꯀꯨꯂꯦꯇꯔꯅ ꯃꯄꯨꯡ ꯐꯥꯕ ꯍꯤꯁꯥꯕ ꯇꯧꯏ, ꯆꯠꯂꯤꯕ ꯃꯐꯃꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯌꯥꯑꯣꯅ꯫',
    'A fee is due by law once you are late, and is paid before you file.':
        'ꯊꯦꯡꯂꯛꯄ ꯃꯇꯃꯗ ꯐꯤ ꯑꯥꯏꯅꯅ ꯂꯥꯀꯏ, ꯑꯃꯁꯨꯡ ꯐꯥꯏꯜ ꯇꯧꯕꯒꯤ ꯃꯃꯥꯡꯗ ꯄꯤꯒꯗꯕꯅꯤ꯫',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'ꯆꯩꯔꯥꯛ ꯇꯥꯕꯤꯕꯒꯤ ꯃꯇꯨꯡꯗ ꯑꯣꯔꯗꯔꯅ ꯊꯝꯃꯤ (ꯁꯦꯛꯁꯟ 471)꯫ ꯃꯔꯝ ꯆꯨꯝꯕ ꯎꯠꯂꯕꯗꯤ ꯊꯝꯗꯦ (ꯁꯦꯛꯁꯟ 470)꯫',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'ꯆꯩꯔꯥꯛ ꯇꯥꯕꯤꯕꯒꯤ ꯃꯇꯨꯡꯗ ꯑꯣꯔꯗꯔꯅ ꯊꯝꯃꯤ (ꯁꯦꯛꯁꯟ 471)꯫ ꯁꯦꯛꯁꯟ 470ꯒꯤ ꯃꯔꯝ ꯆꯨꯝꯕꯒꯤ ꯊꯥꯗꯣꯀꯄ ꯃꯁꯤꯗ ꯆꯠꯇꯦ꯫',
    'Section (Income-tax Act, 2025)':
        'ꯁꯦꯛꯁꯟ (ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, 2025)',
    'Old section (1961 Act)':
        'ꯑꯔꯤꯕ ꯁꯦꯛꯁꯟ (1961 ꯑꯦꯛꯠ)',
    'Rule':
        'ꯅꯤꯌꯝ',
    'Most it can be':
        'ꯈ꯭ꯕꯥꯏꯗꯒꯤ ꯍꯦꯟꯅ',
    'Total income':
        'ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ',
    'Amount':
        'ꯁꯦꯜ',
    'Worked out on another calculator':
        'ꯍꯤꯁꯥꯕ ꯑꯇꯣꯞꯄ ꯀꯦꯂꯀꯨꯂꯦꯇꯔꯗ',
    'Work out the full sum:':
        'ꯃꯄꯨꯡ ꯐꯥꯕ ꯍꯤꯁꯥꯕ ꯇꯧꯕꯤꯌꯨ:',
    'Late filing fee and interest calculator':
        'ꯊꯦꯡꯅ ꯔꯤꯇꯔꯅꯒꯤ ꯐꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯀꯦꯂꯀꯨꯂꯦꯇꯔ',
    'Revised return checker':
        'ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯟ ꯌꯦꯡꯁꯤꯟꯕ',
    'TDS late interest and fee calculator':
        'TDS ꯊꯦꯡꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯐꯤ ꯀꯦꯂꯀꯨꯂꯦꯇꯔ',
    'Tax audit checker':
        'ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ ꯌꯦꯡꯁꯤꯟꯕ',
    'Books of account checker':
        'ꯍꯤꯁꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯌꯦꯡꯁꯤꯟꯕ',
    'Cash rules checker':
        'ꯀꯦꯁꯀꯤ ꯅꯤꯌꯝ ꯌꯦꯡꯁꯤꯟꯕ',
    'Penalty and waiver calculator':
        'ꯆꯩꯔꯥꯛ ꯑꯃꯁꯨꯡ ꯃꯥꯐ ꯀꯦꯂꯀꯨꯂꯦꯇꯔ',
    'Item':
        'ꯄꯣꯠ',
    'Value':
        'ꯃꯃꯜ',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ $2 ꯐꯥꯑꯣꯕ ꯑꯣꯏꯔꯕꯗꯤ $1, ꯅꯠꯇ꯭ꯔꯕꯗꯤ $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯊꯦꯡꯂꯤꯕ ꯅꯨꯃꯤꯠ ꯈꯨꯗꯤꯡꯗ $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'ꯊꯥ ꯑꯃꯗꯒꯤ ꯍꯦꯟꯅ ꯊꯦꯡꯂꯕꯗꯤ ꯅꯠꯇ꯭ꯔꯒ ꯐꯥꯏꯜ ꯇꯧꯗ꯭ꯔꯕꯗꯤ $1 ꯗꯒꯤ $2 ꯐꯥꯑꯣꯕ ꯆꯩꯔꯥꯛꯁꯨ ꯂꯥꯛꯄ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 461)꯫'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'ꯊꯥ ꯑꯃ ꯐꯥꯑꯣꯕ ꯊꯦꯡꯂꯕꯗꯤ $1, ꯃꯇꯨꯡꯗ $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'ꯅꯣꯇꯤꯁꯀꯤ ꯃꯇꯝ ꯂꯣꯏꯔꯕ ꯃꯇꯨꯡꯗ ꯅꯨꯃꯤꯠ ꯈꯨꯗꯤꯡꯗ $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'ꯂꯦꯞꯄ $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'ꯑꯁꯣꯏꯕ ꯈꯨꯗꯤꯡꯗ $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'ꯍꯟꯊꯅ ꯎꯠꯈꯤꯕ ꯏꯅꯀꯝꯒꯤ ꯇꯦꯛꯁꯀꯤ $1, ꯑꯔꯥꯅꯕ ꯄꯥꯎ ꯑꯣꯏꯔꯕꯗꯤ $2'),
    ('^(\\d+) days?$',
     'ꯅꯨꯃꯤꯠ $1'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
