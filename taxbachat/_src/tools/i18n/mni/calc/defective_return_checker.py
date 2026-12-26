"""mni page mni/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ꯑꯁꯣꯏꯕ ꯂꯩꯕ ꯔꯤꯇꯔꯟ (defective return) ꯌꯦꯡꯁꯤꯟꯕ',
    title='ꯑꯁꯣꯏꯕ ꯂꯩꯕ ꯔꯤꯇꯔꯟ ꯌꯦꯡꯁꯤꯟꯕ: ꯁꯦꯛꯁꯟ 263(7) ꯑꯃꯁꯨꯡ ꯅꯤꯌꯝ 166, ꯀꯔꯝꯅ ꯁꯦꯃꯗꯣꯛꯀꯗꯒꯦ' + " | " + C.SITE_NAME,
    desc='ꯅꯤꯌꯝ 166ꯒꯤ ꯑꯁꯣꯏꯕ ꯃꯔꯤꯒꯤ ꯃꯅꯨꯡꯗ ꯀꯅꯥꯅ ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯗ ꯍꯥꯞꯆꯤꯜꯂꯤꯕꯒꯦ, ꯀꯔꯝꯅ ꯁꯦꯃꯗꯣꯛꯀꯗꯒꯦ, ꯅꯣꯇꯤꯁꯀꯤ ꯄꯥꯎꯈꯨꯃꯒꯤꯗꯃꯛ ꯅꯨꯃꯤꯠ 15 ꯑꯃꯁꯨꯡ ꯌꯥꯔꯣꯏꯗꯕ ꯔꯤꯇꯔꯟꯒꯤ ꯑꯔꯊ꯫',
    blurb='ꯑꯁꯣꯏꯕ ꯂꯩꯕ ꯔꯤꯇꯔꯟꯒꯤ ꯅꯣꯇꯤꯁ ꯐꯪꯂꯕꯔ? ꯊꯧꯔꯥꯡ ꯃꯔꯤꯒꯤ ꯃꯅꯨꯡꯗ ꯀꯅꯥꯅ ꯍꯥꯞꯆꯤꯜꯂꯤꯕꯒꯦ, ꯀꯔꯝꯅ ꯁꯦꯃꯗꯣꯛꯀꯗꯒꯦ ꯑꯃꯁꯨꯡ ꯀꯔꯤ ꯇꯔꯤꯛ ꯐꯥꯑꯣꯕꯒꯦ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    h1='ꯑꯁꯣꯏꯕ ꯂꯩꯕ ꯔꯤꯇꯔꯟ (defective return) ꯌꯦꯡꯁꯤꯟꯕ',
    lede='ꯅꯍꯥꯛꯀꯤ ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯔꯤꯇꯔꯟꯗ ꯑꯁꯣꯏꯕ ꯂꯩ ꯍꯥꯌꯕ ꯅꯣꯇꯤꯁ ꯂꯥꯀꯈꯤꯕꯔ, ꯅꯠꯔꯒ ꯃꯗꯨ ꯂꯥꯞꯊꯣꯛꯀꯅꯤ ꯍꯥꯌꯕꯔ? ꯋꯥꯍꯪ ꯈꯔꯒꯤ ꯄꯥꯎꯈꯨꯝ ꯄꯤꯌꯨ꯫ ꯅꯤꯌꯝ 166ꯒꯤ ꯀꯔꯤ ꯊꯧꯔꯥꯡ ꯍꯥꯞꯆꯤꯜꯂꯤꯕꯒꯦ, ꯀꯔꯝꯅ ꯁꯦꯃꯗꯣꯛꯀꯗꯒꯦ, ꯅꯣꯇꯤꯁꯀꯤ ꯄꯥꯎꯈꯨꯝ ꯄꯤꯒꯗꯕ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ, ꯑꯃꯁꯨꯡ ꯁꯦꯃꯗꯣꯛꯇꯔꯕꯗꯤ ꯀꯔꯤ ꯊꯣꯛꯀꯅꯤ ꯎꯒꯅꯤ꯫',
    small='ꯅꯨꯃꯤꯠ ꯇꯔꯥꯃꯉꯥ ꯑꯁꯤ ꯅꯣꯇꯤꯁꯀꯤ ꯇꯔꯤꯛꯀꯤ ꯃꯊꯪꯒꯤ ꯅꯨꯃꯤꯠꯇꯒꯤ ꯃꯁꯤꯡ ꯊꯤꯔꯤ, ꯑꯃꯁꯨꯡ ꯅꯨꯃꯤꯠ ꯊꯦꯡꯕꯗ ꯊꯨꯡꯂꯤꯕ ꯑꯔꯣꯏꯕ ꯅꯨꯃꯤꯠ ꯂꯦꯡꯍꯟꯗꯦ꯫ ꯅꯍꯥꯛꯀꯤ ꯇꯔꯤꯛ ꯑꯁꯤ ꯅꯣꯇꯤꯁꯅ ꯂꯦꯄꯆꯤꯜꯂꯤ꯫ ꯃꯁꯤ ꯂꯝꯖꯤꯡꯕꯅꯤ, ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯒꯤ ꯋꯥꯔꯦꯞ ꯅꯠꯇꯦ꯫ ' + SHORT,
    secs=[
        ('ꯅꯤꯌꯝ 166ꯒꯤ ꯊꯧꯔꯥꯡ ꯃꯔꯤ', [
            'ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯅꯤꯌꯝ, 2026ꯒꯤ ꯅꯤꯌꯝ 166(1) ꯃꯇꯨꯡ ꯏꯟꯅ ꯔꯤꯇꯔꯟꯗ ꯑꯁꯣꯏꯕ ꯂꯩꯕꯗꯤ: (a) ꯅꯍꯥꯛꯇ ꯍꯥꯞꯆꯤꯜꯂꯤꯕ ꯁꯔꯨꯛ, ꯁꯦꯗ꯭ꯌꯨꯜ ꯅꯠꯔꯒ ꯀꯣꯂꯝ ꯑꯃꯍꯦꯛꯇ ꯑꯍꯥꯡꯕ ꯂꯩꯔꯕꯗꯤ, ꯍꯦꯗ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯏꯅꯀꯝ, ꯄꯨꯝꯅꯃꯛ ꯒ꯭ꯔꯣꯁ ꯏꯅꯀꯝ ꯑꯃꯁꯨꯡ ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ ꯌꯥꯑꯣꯅ; (b) ꯑꯦꯀꯥꯎꯟꯇꯀꯤ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ ꯃꯊꯧ ꯇꯥꯔꯕ (ꯁꯦꯛꯁꯟ 63, ꯑꯔꯤꯕ 44AB) ꯑꯗꯨꯕꯨ ꯑꯣꯗꯤꯠ ꯔꯤꯄꯣꯔꯠ ꯔꯤꯇꯔꯟꯒꯤ ꯃꯃꯥꯡꯗ ꯄꯤꯗꯔꯕꯗꯤ; (c) ꯑꯄꯗꯦꯠ ꯇꯧꯔꯕ ꯔꯤꯇꯔꯟꯗ (ꯁꯦꯛꯁꯟ 263(6)) ꯁꯦꯛꯁꯟ 267 ꯃꯈꯥꯗ ꯄꯤꯔꯕ ꯇꯦꯛꯁꯀꯤ ꯃꯔꯣꯜ ꯂꯩꯇꯔꯕꯗꯤ; (d) ꯃꯥꯡꯒꯤ ꯆꯍꯤꯗꯒꯤ ꯄꯨꯔꯛꯂꯕ MAT ꯅꯠꯔꯒ AMT ꯀ꯭ꯔꯦꯗꯤꯠ ꯅꯍꯥꯛꯀꯤ ꯑꯔꯣꯏꯕ ꯔꯤꯇꯔꯟꯗ ꯃꯥꯡꯗ ꯄꯨꯔꯛꯂꯕ ꯑꯃꯁꯨꯡ ꯌꯥꯔꯕ ꯀ꯭ꯔꯦꯗꯤꯠꯀꯥ ꯃꯥꯟꯅꯗꯔꯕꯗꯤ꯫',
            'ꯁꯦꯟꯠꯔꯦꯜ ꯕꯣꯔꯗ ꯑꯣꯐ ꯗꯥꯏꯔꯦꯛꯠ ꯇꯦꯛꯁꯦꯁꯅ ꯃꯤ ꯈꯔꯒꯤꯗꯃꯛ ꯊꯧꯔꯥꯡ ꯑꯃ ꯂꯧꯊꯣꯛꯄ ꯅꯠꯔꯒ ꯍꯣꯡꯗꯣꯛꯄ ꯌꯥꯏ (ꯅꯤꯌꯝ 166(2))꯫ ꯄꯦꯖ ꯑꯁꯤꯅ ꯑꯁꯤꯒꯨꯝꯕ ꯅꯣꯇꯤꯐꯤꯀꯦꯁꯟ ꯌꯦꯡꯁꯤꯟꯗꯦ꯫',
        ]),
        ('ꯁꯦꯛꯁꯟ 263(7)ꯅ ꯀꯔꯤ ꯍꯥꯏꯕꯒꯦ', [
            'ꯑꯦꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯅ ꯑꯁꯣꯏꯕ ꯈꯉꯍꯟꯗꯨꯅ ꯃꯗꯨ ꯁꯦꯃꯗꯣꯛꯅꯕ ꯅꯣꯇꯤꯁꯀꯤ ꯇꯔꯤꯛꯇꯒꯤ ꯅꯨꯃꯤꯠ ꯇꯔꯥꯃꯉꯥ ꯄꯤꯕ ꯌꯥꯏ, ꯑꯔꯖꯤ ꯄꯤꯔꯕꯗꯤ ꯃꯇꯝ ꯍꯦꯟꯅ (ꯁꯦꯛꯁꯟ 263(7)(a), ꯑꯔꯤꯕ 139(9))꯫ ꯃꯇꯃꯗ ꯁꯦꯃꯗꯣꯛꯇꯔꯕꯗꯤ ꯔꯤꯇꯔꯟ ꯑꯗꯨ ꯌꯥꯔꯣꯏꯗꯕ ꯑꯣꯏꯅ ꯂꯧꯏ, ꯐꯥꯏꯜ ꯇꯧꯗꯕꯒꯨꯝ (ꯁꯦꯛꯁꯟ 263(7)(b))꯫ ꯑꯩꯈꯣꯌꯒꯤ ꯈꯟꯅꯕꯗꯤ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ ꯊꯦꯡꯅꯕ ꯅꯠꯔꯒ ꯐꯥꯏꯜ ꯇꯧꯗꯕ ꯔꯤꯇꯔꯟꯒꯤ ꯁꯦꯟꯃꯨꯟ (ꯁꯦꯛꯁꯟ 423, ꯑꯔꯤꯕ 234A) ꯂꯥꯀꯄ ꯌꯥꯏ ꯑꯃꯁꯨꯡ ꯔꯤꯇꯔꯟ ꯑꯗꯨꯒꯤ ꯃꯥꯡꯈꯤꯕ ꯃꯥꯡꯗ ꯄꯨꯕ ꯌꯥꯔꯣꯏ (ꯁꯦꯛꯁꯟ 121, ꯑꯔꯤꯕ 80)꯫',
            'ꯊꯦꯡꯅꯔꯕꯁꯨ ꯑꯦꯁꯦꯁꯃꯦꯟꯠꯀꯤ ꯃꯃꯥꯡꯗ ꯁꯦꯃꯗꯣꯛꯂꯕꯗꯤ ꯑꯣꯐꯤꯁꯔꯅ ꯊꯦꯡꯅꯕ ꯀꯣꯀꯄꯤꯗꯨꯅ ꯔꯤꯇꯔꯟ ꯑꯗꯨ ꯌꯥꯔꯕ ꯑꯣꯏꯅ ꯂꯧꯕ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 263(7)(c))꯫ ꯄꯣꯔꯇꯦꯂꯒꯤ e-Proceedings FAQꯗ ꯅꯣꯇꯤꯁ ꯐꯪꯂꯕꯗꯒꯤ ꯅꯨꯃꯤꯠ 15 ꯍꯥꯌꯅ ꯏꯔꯤ; ꯅꯣꯇꯤꯁꯀꯤ ꯇꯔꯤꯛ ꯉꯥꯛꯄꯤꯌꯨ ꯑꯃꯁꯨꯡ ꯊꯨꯅ ꯄꯥꯎꯈꯨꯝ ꯄꯤꯌꯨ꯫',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟ',
    'Which return is it?':
        'ꯃꯁꯤ ꯀꯔꯤ ꯔꯤꯇꯔꯟꯅꯣ?',
    'Original, late or revised':
        'ꯑꯍꯧꯕ, ꯊꯦꯡꯅ ꯐꯥꯏꯜ ꯇꯧꯔꯕ ꯅꯠꯔꯒ ꯁꯦꯃꯗꯣꯛꯂꯕ',
    'Updated return':
        'ꯑꯄꯗꯦꯠ ꯇꯧꯔꯕ ꯔꯤꯇꯔꯟ',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'ꯑꯄꯗꯦꯠ ꯇꯧꯔꯕ ꯔꯤꯇꯔꯟ ꯍꯥꯌꯕꯁꯤ ꯍꯦꯅꯒꯠꯂꯕ ꯇꯦꯛꯁꯒꯥ ꯂꯣꯌꯅꯅ ꯁꯦꯛꯁꯟ 263(6) (ꯑꯔꯤꯕ 139(8A)) ꯃꯈꯥꯗ ꯐꯥꯏꯜ ꯇꯧꯕ ꯔꯤꯇꯔꯟꯅꯤ',
    'Is any part of the return that applies to you left blank?':
        'ꯅꯍꯥꯛꯇ ꯍꯥꯞꯆꯤꯜꯂꯤꯕ ꯔꯤꯇꯔꯟꯒꯤ ꯁꯔꯨꯛ ꯑꯃꯍꯦꯛꯇ ꯑꯍꯥꯡꯕ ꯂꯩꯔꯤꯕꯔ?',
    'Not sure':
        'ꯁꯣꯏꯗꯅ ꯈꯉꯗꯦ',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'ꯁꯦꯗ꯭ꯌꯨꯜ, ꯁꯔꯨꯛ, ꯁ꯭ꯇꯦꯇꯃꯦꯟꯠ ꯅꯠꯔꯒ ꯀꯣꯂꯝ ꯑꯃꯍꯦꯛꯇ, ꯍꯦꯗ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯏꯅꯀꯝ, ꯄꯨꯝꯅꯃꯛ ꯒ꯭ꯔꯣꯁ ꯏꯅꯀꯝ ꯑꯃꯁꯨꯡ ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ ꯌꯥꯑꯣꯅ',
    'Audit, tax paid and MAT credit':
        'ꯑꯣꯗꯤꯠ, ꯄꯤꯔꯕ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ MAT ꯀ꯭ꯔꯦꯗꯤꯠ',
    'Do your accounts need a tax audit under section 63?':
        'ꯅꯍꯥꯛꯀꯤ ꯑꯦꯀꯥꯎꯟꯇꯁꯤꯡꯗ ꯁꯦꯛꯁꯟ 63 ꯃꯈꯥꯗ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ ꯃꯊꯧ ꯇꯥꯕꯔ?',
    'Old section 44AB':
        'ꯑꯔꯤꯕ ꯁꯦꯛꯁꯟ 44AB',
    'Was the audit report filed before the return?':
        'ꯑꯣꯗꯤꯠ ꯔꯤꯄꯣꯔꯠ ꯔꯤꯇꯔꯟꯒꯤ ꯃꯃꯥꯡꯗ ꯄꯤꯈꯤꯕꯔ?',
    'Only if your accounts are audited':
        'ꯅꯍꯥꯛꯀꯤ ꯑꯦꯀꯥꯎꯟꯇꯁꯤꯡ ꯑꯣꯗꯤꯠ ꯇꯧꯔꯕꯗꯤ ꯈꯛ',
    'Are the details of the tax you paid filled in?':
        'ꯅꯍꯥꯛꯅ ꯄꯤꯔꯕ ꯇꯦꯛꯁꯀꯤ ꯃꯔꯣꯜ ꯔꯤꯇꯔꯟꯗ ꯃꯄꯨꯡ ꯐꯥꯅ ꯍꯥꯞꯂꯕꯔ?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'ꯑꯄꯗꯦꯠ ꯇꯧꯔꯕ ꯔꯤꯇꯔꯟꯒꯤꯗꯃꯛ ꯈꯛ: ꯁꯦꯛꯁꯟ 267 (ꯑꯔꯤꯕ 140B) ꯃꯈꯥꯗ ꯄꯤꯔꯕ ꯇꯦꯛꯁ, ꯁꯦꯟꯃꯨꯟ, ꯐꯤ ꯑꯃꯁꯨꯡ ꯍꯦꯅꯒꯠꯂꯕ ꯇꯦꯛꯁ',
    'Do you claim MAT or AMT credit brought forward?':
        'ꯅꯍꯥꯛꯅ ꯃꯥꯡꯒꯤ ꯆꯍꯤꯁꯤꯡꯒꯤ MAT ꯅꯠꯔꯒ AMT ꯀ꯭ꯔꯦꯗꯤꯠ ꯂꯧꯔꯤꯕꯔ?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'ꯃꯥꯡꯒꯤ ꯆꯍꯤꯁꯤꯡꯗ ꯄꯤꯈꯤꯕ ꯃꯤꯅꯤꯃꯝ ꯑꯣꯜꯇꯔꯅꯦꯠ ꯇꯦꯛꯁ (MAT) ꯅꯠꯔꯒ ꯑꯣꯜꯇꯔꯅꯦꯠ ꯃꯤꯅꯤꯃꯝ ꯇꯦꯛꯁ (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'ꯃꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯑꯔꯣꯏꯕ ꯔꯤꯇꯔꯟꯗ ꯃꯥꯡꯗ ꯄꯨꯔꯛꯂꯕ ꯑꯃꯁꯨꯡ ꯌꯥꯔꯕ ꯀ꯭ꯔꯦꯗꯤꯠꯀꯥ ꯃꯥꯟꯅꯕꯔ?',
    'Only if you claim MAT or AMT credit':
        'MAT ꯅꯠꯔꯒ AMT ꯀ꯭ꯔꯦꯗꯤꯠ ꯂꯧꯔꯕꯗꯤ ꯈꯛ',
    'The defect notice':
        'ꯑꯁꯣꯏꯕꯒꯤ ꯅꯣꯇꯤꯁ',
    'Date of the defect notice':
        'ꯑꯁꯣꯏꯕꯒꯤ ꯅꯣꯇꯤꯁꯀꯤ ꯇꯔꯤꯛ',
    'Blank if you have not had one':
        'ꯅꯣꯇꯤꯁ ꯂꯥꯀꯇꯔꯕꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯝꯃꯨ',
    'Check as on':
        'ꯇꯔꯤꯛ ꯑꯁꯤꯗ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ',
    'Blank is today':
        'ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ ꯉꯁꯤꯒꯤ ꯇꯔꯤꯛ',
    'Answer the questions to see the result.':
        'ꯃꯍꯩ ꯎꯅꯕ ꯋꯥꯍꯪꯁꯤꯡꯒꯤ ꯄꯥꯎꯈꯨꯝ ꯄꯤꯌꯨ꯫',
    'Check the dates.':
        'ꯇꯔꯤꯀꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'Parts left blank (rule 166(1)(a))':
        'ꯑꯍꯥꯡꯕ ꯁꯔꯨꯀꯁꯤꯡ (ꯅꯤꯌꯝ 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'ꯔꯤꯇꯔꯟꯒꯤ ꯃꯇꯨꯡꯗ ꯑꯣꯗꯤꯠ ꯔꯤꯄꯣꯔꯠ (ꯅꯤꯌꯝ 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'ꯄꯤꯔꯕ ꯇꯦꯛꯁꯀꯤ ꯃꯔꯣꯜ ꯌꯥꯑꯣꯗꯕ ꯑꯄꯗꯦꯠ ꯇꯧꯔꯕ ꯔꯤꯇꯔꯟ (ꯅꯤꯌꯝ 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT ꯅꯠꯔꯒ AMT ꯀ꯭ꯔꯦꯗꯤꯠ ꯃꯥꯟꯅꯗꯕ (ꯅꯤꯌꯝ 166(1)(d))',
    'Parts of the return left blank':
        'ꯔꯤꯇꯔꯟꯒꯤ ꯑꯍꯥꯡꯕ ꯂꯩꯔꯤꯕ ꯁꯔꯨꯀꯁꯤꯡ',
    'Audit report not filed before the return':
        'ꯑꯣꯗꯤꯠ ꯔꯤꯄꯣꯔꯠ ꯔꯤꯇꯔꯟꯒꯤ ꯃꯃꯥꯡꯗ ꯄꯤꯈꯤꯗꯦ',
    'Tax paid details missing in the updated return':
        'ꯑꯄꯗꯦꯠ ꯇꯧꯔꯕ ꯔꯤꯇꯔꯟꯗ ꯄꯤꯔꯕ ꯇꯦꯛꯁꯀꯤ ꯃꯔꯣꯜ ꯂꯩꯇꯦ',
    'MAT or AMT credit does not match':
        'MAT ꯅꯠꯔꯒ AMT ꯀ꯭ꯔꯦꯗꯤꯠ ꯃꯥꯟꯅꯗꯦ',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'ꯐꯣꯔꯃꯗ ꯅꯍꯥꯛꯀꯤ ꯏꯅꯀꯃꯒꯤꯗꯃꯛ ꯎꯠꯂꯤꯕ ꯁꯦꯗ꯭ꯌꯨꯜ, ꯁꯔꯨꯛ ꯑꯃꯁꯨꯡ ꯀꯣꯂꯝ ꯈꯨꯗꯤꯡꯃꯛ ꯃꯄꯨꯡ ꯐꯥꯍꯟꯕꯤꯌꯨ, ꯍꯦꯗ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯏꯅꯀꯝ, ꯄꯨꯝꯅꯃꯛ ꯒ꯭ꯔꯣꯁ ꯏꯅꯀꯝ ꯑꯃꯁꯨꯡ ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ ꯌꯥꯑꯣꯅ꯫ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯟ ꯑꯄꯂꯣꯗ ꯇꯧꯕꯤꯌꯨ꯫',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'ꯑꯍꯥꯅꯕꯗ ꯅꯍꯥꯛꯀꯤ ꯆꯥꯔꯇꯔꯗ ꯑꯦꯀꯥꯎꯟꯇꯦꯟꯇꯅ ꯄꯣꯔꯇꯦꯂꯗ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ ꯔꯤꯄꯣꯔꯠ ꯄꯤꯍꯟꯕꯤꯌꯨ꯫ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯟ ꯑꯄꯂꯣꯗ ꯇꯧꯕꯤꯌꯨ, ꯃꯗꯨ ꯔꯤꯄꯣꯔꯠꯀꯤ ꯃꯇꯨꯡꯗ ꯂꯥꯛꯅꯕ꯫',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'ꯑꯄꯗꯦꯠ ꯇꯧꯔꯕ ꯔꯤꯇꯔꯟꯗ ꯇꯦꯛꯁ, ꯁꯦꯟꯃꯨꯟ, ꯐꯤ ꯑꯃꯁꯨꯡ ꯍꯦꯅꯒꯠꯂꯕ ꯇꯦꯛꯁꯀꯤ ꯆꯂꯥꯟ ꯈꯨꯗꯤꯡꯃꯛ ꯏꯕꯤꯌꯨ꯫ ꯃꯈꯣꯌ ꯑꯁꯤ ꯑꯄꯗꯦꯠ ꯇꯧꯔꯕ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯗ꯭ꯔꯤꯉꯩꯗ ꯄꯤꯒꯗꯕꯅꯤ (ꯁꯦꯛꯁꯟ 267(1))꯫',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'ꯅꯍꯥꯛꯀꯤ ꯑꯔꯣꯏꯕ ꯔꯤꯇꯔꯟꯗ ꯃꯥꯡꯗ ꯄꯨꯔꯛꯂꯕ ꯑꯃꯁꯨꯡ ꯗꯤꯄꯥꯔꯇꯃꯦꯟꯠꯅ ꯍꯣꯡꯗꯣꯛꯂꯕ ꯃꯇꯨꯡꯗ ꯌꯥꯔꯕ ꯀ꯭ꯔꯦꯗꯤꯠ ꯈꯛ ꯂꯧꯕꯤꯌꯨ, ꯑꯃꯁꯨꯡ ꯁꯦꯜ ꯁꯦꯃꯗꯣꯛꯄꯤꯌꯨ꯫',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'ꯁꯣꯏꯗꯅ ꯈꯉꯗꯦ: ꯐꯣꯔꯃꯗ ꯅꯍꯥꯛꯀꯤ ꯏꯅꯀꯃꯒꯤꯗꯃꯛ ꯎꯠꯂꯤꯕ ꯁꯦꯗ꯭ꯌꯨꯜ ꯈꯨꯗꯤꯡꯃꯛ ꯌꯦꯡꯕꯤꯌꯨ, ꯑꯃꯁꯨꯡ ꯄꯨꯝꯅꯃꯛ ꯒ꯭ꯔꯣꯁ ꯏꯅꯀꯝ ꯑꯃꯁꯨꯡ ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ ꯍꯥꯞꯂꯕꯔꯥ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'ꯁꯣꯏꯗꯅ ꯈꯉꯗꯦ: ꯅꯍꯥꯛꯅ ꯂꯧꯔꯤꯕ ꯀ꯭ꯔꯦꯗꯤꯠ ꯑꯗꯨ ꯑꯔꯣꯏꯕ ꯔꯤꯇꯔꯟꯗ ꯃꯥꯡꯗ ꯄꯨꯔꯛꯂꯕ ꯀ꯭ꯔꯦꯗꯤꯠꯀꯥ ꯆꯥꯡꯗꯝꯅꯕꯤꯌꯨ, ꯗꯤꯄꯥꯔꯇꯃꯦꯟꯠꯅ ꯍꯣꯡꯗꯣꯛꯂꯕ ꯃꯇꯨꯡꯗ꯫',
    'Applies':
        'ꯍꯥꯞꯆꯤꯜꯂꯤ',
    'Does not apply':
        'ꯍꯥꯞꯆꯤꯜꯂꯗꯦ',
    'Not relevant':
        'ꯃꯔꯤ ꯂꯩꯇꯦ',
    'Last date to fix (15 days, section 263(7)(a))':
        'ꯁꯦꯃꯗꯣꯛꯅꯕ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ (ꯅꯨꯃꯤꯠ 15, ꯁꯦꯛꯁꯟ 263(7)(a))',
    'Days left':
        'ꯂꯦꯃꯍꯧꯔꯤꯕ ꯅꯨꯃꯤꯠ',
    'Days late':
        'ꯊꯦꯡꯅꯈꯤꯕ ꯅꯨꯃꯤꯠ',
    'If not fixed in time':
        'ꯃꯇꯃꯗ ꯁꯦꯃꯗꯣꯛꯇꯔꯕꯗꯤ',
    'Invalid return':
        'ꯌꯥꯔꯣꯏꯗꯕ ꯔꯤꯇꯔꯟ',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯟꯒꯤ ꯃꯇꯝ ꯍꯧꯖꯤꯛꯁꯨ ꯍꯥꯡꯗꯣꯛꯂꯕꯗꯤ ꯍꯧꯖꯤꯛꯇꯥ ꯃꯗꯨꯅ ꯁꯦꯃꯗꯣꯛꯄꯤꯌꯨ, ꯅꯠꯔꯒ ꯑꯁꯣꯏꯕꯒꯤ ꯅꯣꯇꯤꯁ ꯂꯥꯀꯄꯗꯒꯤ ꯅꯨꯃꯤꯠ ꯇꯔꯥꯃꯉꯥꯒꯤ ꯃꯅꯨꯡꯗ (ꯁꯦꯛꯁꯟ 263(7)(a))꯫',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'ꯔꯤꯇꯔꯟꯗ ꯑꯁꯣꯏꯕ ꯂꯩꯕ ꯑꯁꯤ ꯅꯤꯌꯝ 166(1)ꯒꯤ ꯊꯧꯔꯥꯡ ꯃꯔꯤꯅ ꯈꯛꯇꯅꯤ꯫ ꯃꯈꯥꯗ ꯈꯟꯗꯣꯛꯂꯕꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'ꯑꯗꯨꯕꯨ ꯅꯣꯇꯤꯁ ꯂꯥꯀꯂꯕꯗꯤ ꯃꯗꯨꯗ ꯏꯔꯤꯕ ꯑꯁꯣꯏꯕ ꯄꯥꯕꯤꯌꯨ ꯑꯃꯁꯨꯡ ꯔꯤꯇꯔꯟꯒꯤ ꯁꯔꯨꯛ ꯑꯗꯨ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ: ꯅꯤꯌꯝ 166(1)ꯗ ꯊꯧꯔꯥꯡ ꯃꯔꯤ ꯑꯁꯤ ꯈꯛꯇꯅ ꯂꯩ꯫',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'ꯃꯇꯃꯗ ꯑꯁꯣꯏꯕ ꯁꯦꯃꯗꯣꯛꯇꯔꯕꯗꯤ ꯔꯤꯇꯔꯟ ꯑꯗꯨ ꯌꯥꯔꯣꯏꯗꯕ ꯑꯣꯏꯅ ꯂꯧꯏ, ꯅꯍꯥꯛꯅ ꯐꯥꯏꯜ ꯇꯧꯗꯕꯒꯨꯝ (ꯁꯦꯛꯁꯟ 263(7)(b))꯫ ꯑꯩꯈꯣꯌꯒꯤ ꯈꯟꯅꯕꯗꯤ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ ꯊꯦꯡꯅꯕ ꯅꯠꯔꯒ ꯐꯥꯏꯜ ꯇꯧꯗꯕ ꯔꯤꯇꯔꯟꯒꯤ ꯁꯦꯟꯃꯨꯟ ꯂꯥꯀꯄ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 423), ꯑꯃꯁꯨꯡ ꯔꯤꯇꯔꯟ ꯑꯗꯨꯒꯤ ꯃꯥꯡꯈꯤꯕ ꯃꯥꯡꯗ ꯄꯨꯕ ꯌꯥꯔꯣꯏ (ꯁꯦꯛꯁꯟ 121)꯫',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'ꯅꯨꯃꯤꯠ ꯇꯔꯥꯃꯉꯥꯒꯤ ꯃꯇꯨꯡꯗ ꯑꯗꯨꯕꯨ ꯑꯦꯁꯦꯁꯃꯦꯟꯠꯀꯤ ꯃꯃꯥꯡꯗ ꯁꯦꯃꯗꯣꯛꯂꯕꯗꯤ ꯑꯦꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯅ ꯊꯦꯡꯅꯕ ꯀꯣꯀꯄꯤꯕ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 263(7)(c))꯫',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'ꯅꯨꯃꯤꯠ ꯇꯔꯥꯃꯉꯥ ꯑꯁꯤ ꯅꯣꯇꯤꯁꯀꯤ ꯇꯔꯤꯛꯀꯤ ꯃꯊꯪꯒꯤ ꯅꯨꯃꯤꯠꯇꯒꯤ ꯃꯁꯤꯡ ꯊꯤꯔꯦ꯫ ꯄꯣꯔꯇꯦꯂꯒꯤ FAQꯅ ꯃꯈꯣꯌ ꯑꯁꯤ ꯅꯣꯇꯤꯁ ꯐꯪꯂꯕ ꯅꯨꯃꯤꯠꯇꯒꯤ ꯃꯁꯤꯡ ꯊꯤ: ꯅꯍꯥꯛꯀꯤ ꯅꯣꯇꯤꯁꯀꯤ ꯇꯔꯤꯛ ꯉꯥꯛꯄꯤꯌꯨ, ꯑꯃꯁꯨꯡ ꯃꯊꯧ ꯇꯥꯔꯕꯗꯤ ꯃꯇꯝ ꯂꯣꯏꯗ꯭ꯔꯤꯉꯩꯗ ꯃꯇꯝ ꯍꯦꯟꯅ ꯍꯥꯌꯖꯕꯤꯌꯨ꯫',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'ꯕꯣꯔꯗꯅ ꯃꯤ ꯈꯔꯒꯤꯗꯃꯛ ꯊꯧꯔꯥꯡ ꯑꯃ ꯂꯧꯊꯣꯛꯄ ꯅꯠꯔꯒ ꯍꯣꯡꯗꯣꯛꯄ ꯌꯥꯏ (ꯅꯤꯌꯝ 166(2))꯫ ꯄꯦꯖ ꯑꯁꯤꯅ ꯑꯁꯤꯒꯨꯝꯕ ꯅꯣꯇꯤꯐꯤꯀꯦꯁꯟ ꯌꯦꯡꯁꯤꯟꯗꯦ꯫',
    'How to answer the notice':
        'ꯅꯣꯇꯤꯁꯀꯤ ꯄꯥꯎꯈꯨꯝ ꯀꯔꯝꯅ ꯄꯤꯒꯗꯒꯦ',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯦꯂꯗ: Pending Actions, ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ e-Proceedings, ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ View Notice꯫',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree ꯈꯅꯗꯨꯅ ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯟ ꯑꯄꯂꯣꯗ ꯇꯧꯕꯤꯌꯨ, ꯅꯠꯔꯒ Disagree ꯈꯅꯗꯨꯅ ꯔꯤꯇꯔꯟꯗ ꯀꯔꯤꯒꯤ ꯑꯁꯣꯏꯕ ꯂꯩꯇꯕꯒꯦ ꯏꯕꯤꯌꯨ꯫',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID ꯊꯝꯃꯨ, ꯑꯃꯁꯨꯡ ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯟ ꯏ-ꯚꯦꯔꯤꯐꯥꯏ ꯇꯧꯕꯤꯌꯨ꯫',
    'Value':
        'ꯃꯃꯜ',
    'Notice explainer':
        'ꯅꯣꯇꯤꯁ ꯈꯉꯕ',
    'Revised return checker':
        'ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯟ ꯌꯦꯡꯁꯤꯟꯕ',
    'Tax audit checker':
        'ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ ꯌꯦꯡꯁꯤꯟꯕ',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯗ $1ꯑꯁꯣꯏꯕ$2 ꯂꯩꯕ ꯃꯑꯣꯡ ꯎꯏ'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯗ ꯃꯐꯝ $3ꯗ $1ꯑꯁꯣꯏꯕ$2 ꯂꯩꯕ ꯃꯑꯣꯡ ꯎꯏ'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     '$1ꯁꯣꯏꯗꯅ ꯈꯉꯗꯕ$2 ꯁꯔꯨꯀꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'ꯊꯧꯔꯥꯡ ꯃꯔꯤꯒꯤ ꯃꯅꯨꯡꯗ ꯑꯃꯠꯇ $1ꯍꯥꯞꯆꯤꯜꯂꯗꯦ$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 ꯐꯥꯑꯣꯕ ꯁꯦꯃꯗꯣꯛꯄꯤꯌꯨ: ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯦꯂꯗ ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯟꯒꯥ ꯂꯣꯌꯅꯅ ꯅꯣꯇꯤꯁꯀꯤ ꯄꯥꯎꯈꯨꯝ ꯄꯤꯌꯨ꯫'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'ꯅꯨꯃꯤꯠ ꯇꯔꯥꯃꯉꯥ ꯑꯁꯤ $1ꯗ ꯂꯣꯏꯔꯦ꯫ ꯑꯗꯨꯕꯨ ꯁꯦꯃꯗꯣꯛꯄꯤꯌꯨ: ꯑꯦꯁꯦꯁꯃꯦꯟꯠꯀꯤ ꯃꯃꯥꯡꯗ ꯑꯦꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯅ ꯔꯤꯇꯔꯟ ꯑꯗꯨ ꯌꯥꯔꯕ ꯑꯣꯏꯅ ꯂꯧꯕ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 263(7)(c))꯫'),
    ('^(\\d+) days?$',
     'ꯅꯨꯃꯤꯠ $1'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
