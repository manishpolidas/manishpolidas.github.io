"""mni page mni/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ꯑꯄꯤꯂꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯐꯤ',
    title='ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯑꯄꯤꯂꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯐꯤ: ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ) ꯑꯃꯁꯨꯡ ꯇ꯭ꯔꯥꯏꯕ꯭ꯌꯨꯅꯥꯜ' + " | " + C.SITE_NAME,
    desc='ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯑꯣꯔꯗꯔꯒꯤ ꯃꯥꯌꯣꯛꯇ ꯑꯄꯤꯂꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ, ꯐꯤ, ꯐꯣꯔꯝ (Form 35 / 99 ꯅꯠꯇ꯭ꯔꯒ Form 36 / 115) ꯑꯃꯁꯨꯡ ꯃꯃꯥꯡꯗ ꯄꯤꯒꯗꯕ ꯇꯦꯛꯁ, ꯁꯦꯛꯁꯟ 358 ꯑꯃꯁꯨꯡ 362ꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ꯫',
    blurb='ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯑꯣꯔꯗꯔꯒꯤ ꯃꯥꯌꯣꯛꯇ ꯑꯄꯤꯂꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ, ꯐꯤ, ꯐꯣꯔꯝ, ꯑꯃꯁꯨꯡ ꯑꯄꯤꯂꯒꯤ ꯃꯃꯥꯡꯗ ꯄꯤꯒꯗꯕ ꯇꯦꯛꯁ꯫',
    h1='ꯑꯄꯤꯂꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯐꯤ',
    lede='ꯇꯦꯛꯁ ꯂꯦꯞꯄ, ꯆꯩꯔꯥꯛ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯑꯣꯔꯗꯔ ꯑꯃꯥ ꯑꯁꯣꯌꯕꯅꯤ ꯍꯥꯌꯅ ꯈꯜꯂꯤꯕꯔ? ꯃꯗꯨ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ꯫ ꯑꯄꯤꯂꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ, ꯐꯤ, ꯐꯣꯔꯝ, ꯑꯍꯥꯅꯕ ꯑꯄꯤꯂꯒꯤ ꯃꯃꯥꯡꯗ ꯄꯤꯒꯗꯕ ꯇꯦꯛꯁ, ꯑꯃꯁꯨꯡ ꯁꯦꯃꯗꯣꯛꯄ (rectification) ꯃꯇꯧ ꯂꯥꯏꯕꯔꯥ ꯎꯒꯅꯤ꯫',
    small='ꯅꯨꯃꯤꯠ ꯇꯔꯥꯍꯨꯝ ꯑꯁꯤ ꯑꯣꯔꯗꯔ ꯐꯪꯈꯤꯕ ꯃꯇꯨꯡꯒꯤ ꯅꯨꯃꯤꯠꯇꯒꯤ ꯃꯁꯤꯡ ꯊꯤꯔꯤ, ꯃꯍꯧꯁꯥꯅ ꯇꯧꯕꯒꯨꯝꯅ; ꯅꯨꯃꯤꯠ ꯊꯦꯡꯕꯗ ꯊꯨꯡꯂꯤꯕ ꯑꯔꯣꯏꯕ ꯅꯨꯃꯤꯠ ꯂꯦꯡꯍꯟꯗꯦ꯫ ꯃꯁꯤ ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠꯀꯤ ꯂꯝꯖꯤꯡꯕꯅꯤ, ꯅꯍꯥꯛꯀꯤ ꯀꯦꯁꯀꯤ ꯋꯥꯔꯦꯞ ꯅꯠꯇꯦ꯫ ' + SHORT,
    secs=[
        ('ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠ, ꯐꯤ ꯑꯃꯁꯨꯡ ꯐꯣꯔꯝ', [
            'ꯑꯍꯥꯅꯕ ꯑꯄꯤꯜ: ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ) ꯅꯠꯇ꯭ꯔꯒ ꯖꯣꯏꯟꯠ ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ)ꯗ Form 35 / 99 (ꯅꯤꯌꯝ 167), ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯦꯂꯗ, ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯑꯣꯔꯗꯔ ꯐꯪꯂꯕꯗꯒꯤ ꯅꯨꯃꯤꯠ 30ꯒꯤ ꯃꯅꯨꯡꯗ (ꯏꯅꯀꯝ-ꯇꯦꯛꯁ ꯑꯦꯛꯠ, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 358(3); ꯑꯔꯤꯕ 249)꯫ ꯐꯤ (ꯁꯦꯛꯁꯟ 358(2)): ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ ₹1,00,000 ꯐꯥꯑꯣꯕ ₹250, ₹2,00,000 ꯐꯥꯑꯣꯕ ₹500, ꯃꯗꯨꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ ₹1,000; ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝꯒꯤ ꯃꯔꯃꯗ ꯅꯠꯇ꯭ꯔꯕꯗꯤ ₹250꯫',
            'ꯑꯄꯤꯂꯦꯠ ꯇ꯭ꯔꯥꯏꯕ꯭ꯌꯨꯅꯥꯜ: Form 36 / 115 (ꯅꯤꯌꯝ 193), ꯑꯣꯔꯗꯔ ꯐꯪꯈꯤꯕ ꯊꯥꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯊꯥ ꯑꯅꯤꯒꯤ ꯃꯅꯨꯡꯗ (ꯁꯦꯛꯁꯟ 362(3); ꯑꯔꯤꯕ 253)꯫ ꯐꯤ (ꯁꯦꯛꯁꯟ 362(6)): ₹500, ₹1,500, ꯅꯠꯇ꯭ꯔꯒ ꯂꯦꯞꯈꯤꯕ ꯏꯅꯀꯝꯒꯤ 1%, ꯈ꯭ꯕꯥꯏꯗꯒꯤ ꯌꯥꯝꯕ ₹10,000; ꯑꯇꯣꯞꯄꯗ ₹500꯫ ꯊꯦꯡꯅꯔꯕ ꯑꯄꯤꯜ ꯃꯔꯝ ꯆꯨꯝꯂꯕꯗꯤ ꯈꯛ ꯂꯧꯁꯤꯜꯂꯤ (ꯁꯦꯛꯁꯟ 358(5), 362(5))꯫',
        ]),
        ('ꯑꯍꯥꯅꯕꯗ ꯇꯦꯛꯁ ꯄꯤꯌꯨ, ꯑꯃꯁꯨꯡ ꯊꯥꯗꯣꯛꯅꯕ ꯑꯔꯖꯤ', [
            'ꯅꯁꯥꯒꯤ ꯔꯤꯇꯔꯟꯒꯤ ꯏꯅꯀꯃꯗ ꯇꯦꯛꯁ ꯄꯤꯔꯕꯗꯤ ꯈꯛ ꯑꯍꯥꯅꯕ ꯑꯄꯤꯜ ꯂꯧꯁꯤꯜꯂꯤ (ꯁꯦꯛꯁꯟ 358(6)(a)); ꯔꯤꯇꯔꯟ ꯂꯩꯇ꯭ꯔꯕꯗꯤ ꯄꯤꯒꯗꯕ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁꯀꯥ ꯆꯥꯡ ꯃꯥꯟꯅꯕ ꯁꯦꯜ, ꯃꯁꯤꯗꯒꯤ ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ)ꯅ ꯊꯥꯗꯣꯛꯄ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 358(7))꯫',
            'ꯁꯦꯛꯁꯟ 440ꯒꯤ ꯃꯈꯥꯗ ꯑꯄꯤꯂꯒꯤ ꯃꯍꯨꯠꯇ ꯆꯩꯔꯥꯛ ꯊꯥꯗꯣꯛꯅꯕ ꯍꯥꯌꯖꯕ ꯌꯥꯏ (ꯐꯥꯏꯅꯥꯟꯁ ꯑꯦꯛꯠ, 2026ꯅ ꯁꯦꯛꯁꯟ 440 ꯍꯣꯡꯗꯣꯀꯈꯤ)꯫ ꯌꯥꯗꯔꯕꯗꯤ ꯑꯔꯖꯤꯗꯒꯤ ꯌꯥꯗꯕ ꯐꯥꯑꯣꯕꯒꯤ ꯅꯨꯃꯤꯠꯁꯤꯡ ꯅꯨꯃꯤꯠ ꯇꯔꯥꯍꯨꯃꯗ ꯃꯁꯤꯡ ꯊꯤꯗꯦ (ꯁꯦꯛꯁꯟ 358(4)); ꯌꯥꯔꯕꯗꯤ ꯑꯄꯤꯜ ꯇꯧꯕ ꯌꯥꯔꯣꯏ꯫ ꯋꯥꯔꯦꯞ ꯑꯁꯤ ꯆꯥꯔꯇꯔꯗ ꯑꯦꯀꯥꯎꯟꯇꯦꯟꯇꯀꯥ ꯂꯣꯌꯅꯅ ꯂꯧꯕꯤꯌꯨ꯫',
        ]),
        ('ꯁꯦꯃꯗꯣꯛꯄꯔꯥ ꯑꯄꯤꯂꯔꯥ?', [
            'ꯁꯦꯃꯗꯣꯛꯄ (rectification) (ꯁꯦꯛꯁꯟ 287, ꯑꯔꯤꯕ 154)ꯅ ꯔꯦꯀꯣꯔꯗꯀꯤ ꯃꯌꯦꯛ ꯁꯦꯡꯕ ꯑꯁꯣꯏꯕ ꯁꯦꯃꯗꯣꯛꯏ, ꯈꯨꯗꯝꯅ ꯀꯥꯈꯤꯕ TDS ꯀ꯭ꯔꯦꯗꯤꯠ꯫ ꯐꯤ ꯂꯩꯇꯦ; ꯑꯣꯔꯗꯔꯒꯤ ꯐꯥꯏꯅꯥꯟꯁꯤꯌꯜ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯆꯍꯤ ꯃꯔꯤ ꯐꯥꯑꯣꯕ ꯍꯥꯌꯖꯕ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 287(8))꯫',
            'ꯑꯄꯤꯜ ꯑꯁꯤ ꯋꯥꯈꯜ ꯇꯣꯉꯥꯟꯕꯒꯤꯗꯃꯛꯅꯤ꯫ ꯑꯩꯈꯣꯌꯒꯤ ꯈꯉꯕꯗ ꯁꯦꯃꯗꯣꯛꯄ ꯍꯥꯌꯖꯔꯕꯁꯨ ꯑꯄꯤꯂꯒꯤ ꯃꯇꯝ ꯂꯦꯞꯂꯣꯏ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯊꯧ ꯇꯥꯔꯕꯗꯤ ꯃꯇꯝꯗ ꯑꯄꯤꯂꯁꯨ ꯇꯧꯕꯤꯌꯨ꯫',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ꯑꯣꯔꯗꯔ',
    'Where does the appeal go?':
        'ꯑꯄꯤꯜ ꯀꯗꯥꯏꯗ ꯆꯠꯀꯅꯤ?',
    'Commissioner (Appeals)':
        'ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ)',
    'Appellate Tribunal':
        'ꯑꯄꯤꯂꯦꯠ ꯇ꯭ꯔꯥꯏꯕ꯭ꯌꯨꯅꯥꯜ',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'ꯑꯦꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯒꯤ ꯑꯣꯔꯗꯔꯒꯤ ꯃꯥꯌꯣꯛꯇ ꯑꯍꯥꯅꯕ ꯑꯄꯤꯜ ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ) ꯅꯠꯇ꯭ꯔꯒ ꯖꯣꯏꯟꯠ ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ)ꯗ ꯆꯠꯂꯤ꯫ ꯃꯈꯣꯌꯒꯤ ꯑꯣꯔꯗꯔꯒꯤ ꯃꯥꯌꯣꯛꯇ ꯑꯄꯤꯜ ꯑꯄꯤꯂꯦꯠ ꯇ꯭ꯔꯥꯏꯕ꯭ꯌꯨꯅꯥꯂꯗ ꯆꯠꯂꯤ꯫',
    'What is the order?':
        'ꯑꯣꯔꯗꯔ ꯑꯁꯤ ꯀꯔꯝꯕ ꯃꯈꯂꯅꯣ?',
    'Assessment or reassessment':
        'ꯇꯦꯛꯁ ꯂꯦꯞꯄ ꯅꯠꯇ꯭ꯔꯒ ꯑꯃꯨꯛ ꯍꯟꯅ ꯂꯦꯞꯄ',
    'Penalty order':
        'ꯆꯩꯔꯥꯛꯀꯤ ꯑꯣꯔꯗꯔ',
    'Intimation that changed your return':
        'ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟ ꯍꯣꯡꯗꯣꯛꯈꯤꯕ ꯈꯪꯍꯟꯕ',
    'Rectification order':
        'ꯁꯦꯃꯗꯣꯛꯄꯒꯤ (rectification) ꯑꯣꯔꯗꯔ',
    'TDS or TCS order':
        'TDS ꯅꯠꯇ꯭ꯔꯒ TCSꯀꯤ ꯑꯣꯔꯗꯔ',
    'Other order':
        'ꯑꯇꯣꯞꯄ ꯑꯣꯔꯗꯔ',
    'Used for an appeal to the Commissioner (Appeals)':
        'ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ)ꯗ ꯑꯄꯤꯜ ꯇꯧꯅꯕ ꯁꯤꯖꯤꯟꯅꯩ',
    'Date you received it':
        'ꯅꯍꯥꯛꯅ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'ꯇꯦꯛꯁ ꯂꯦꯞꯄ ꯅꯠꯇ꯭ꯔꯒ ꯆꯩꯔꯥꯛꯇ, ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁ (notice of demand) ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ; ꯑꯇꯣꯞꯄ ꯑꯣꯔꯗꯔꯗ, ꯑꯣꯔꯗꯔ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ',
    'Check as on':
        'ꯇꯔꯤꯛ ꯑꯁꯤꯗ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ',
    'Blank is today':
        'ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ ꯉꯁꯤꯒꯤ ꯇꯔꯤꯛ',
    'Fee':
        'ꯐꯤ',
    'Total income in the order':
        'ꯑꯣꯔꯗꯔꯗ ꯌꯥꯑꯣꯔꯤꯕ ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'ꯑꯦꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯅ ꯍꯤꯁꯥꯕ ꯇꯧꯈꯤꯕꯒꯨꯝꯅ꯫ ꯑꯄꯤꯜ ꯑꯁꯤ ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝꯒꯤ ꯃꯔꯃꯗ ꯅꯠꯇ꯭ꯔꯕꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ',
    'Tax to pay before a first appeal':
        'ꯑꯍꯥꯅꯕ ꯑꯄꯤꯂꯒꯤ ꯃꯃꯥꯡꯗ ꯄꯤꯒꯗꯕ ꯇꯦꯛꯁ',
    'Did you file a return for that year?':
        'ꯆꯍꯤ ꯑꯗꯨꯒꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕꯔ?',
    'Tax due on the income in your return':
        'ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯗ ꯌꯥꯑꯣꯔꯤꯕ ꯏꯅꯀꯃꯗ ꯄꯤꯒꯗꯕ ꯇꯦꯛꯁ',
    'Tax on the income you returned, before TDS and other payments':
        'ꯅꯍꯥꯛꯅ ꯎꯠꯈꯤꯕ ꯏꯅꯀꯃꯗ ꯇꯦꯛꯁ, TDS ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯄꯤꯕꯒꯤ ꯃꯃꯥꯡꯗ',
    'Tax already paid for that year':
        'ꯆꯍꯤ ꯑꯗꯨꯒꯤꯗꯃꯛ ꯍꯥꯟꯅꯅ ꯄꯤꯔꯕ ꯇꯦꯛꯁ',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯁꯦꯜꯐ-ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯇꯦꯛꯁ',
    'Waiver application (section 440)':
        'ꯊꯥꯗꯣꯛꯅꯕ ꯑꯔꯖꯤ (ꯁꯦꯛꯁꯟ 440)',
    'Date you applied for the waiver':
        'ꯊꯥꯗꯣꯛꯅꯕ ꯑꯔꯖꯤ ꯄꯤꯈꯤꯕ ꯇꯔꯤꯛ',
    'Date the rejection reached you':
        'ꯌꯥꯗꯕ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ',
    'Blank if there is no decision yet':
        'ꯍꯧꯖꯤꯛ ꯐꯥꯑꯣꯕ ꯋꯥꯔꯦꯞ ꯂꯧꯗ꯭ꯔꯤꯉꯩꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'ꯑꯦꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯗ ꯆꯩꯔꯥꯛ ꯊꯥꯗꯣꯛꯅꯕ ꯍꯥꯌꯖꯈꯤꯔꯕꯗꯤ ꯈꯛ',
    'Your appeal':
        'ꯅꯍꯥꯛꯀꯤ ꯑꯄꯤꯜ',
    'Enter the date you received the order.':
        'ꯑꯣꯔꯗꯔ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Check the dates.':
        'ꯇꯔꯤꯀꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'Enter the date you applied for the waiver as well.':
        'ꯊꯥꯗꯣꯛꯅꯕ ꯑꯔꯖꯤꯒꯤ ꯇꯔꯤꯛꯁꯨ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'ꯇꯔꯤꯀꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ: ꯊꯥꯗꯣꯛꯅꯕ ꯑꯔꯖꯤ ꯑꯣꯔꯗꯔꯒꯤ ꯃꯇꯨꯡꯗ, ꯑꯃꯁꯨꯡ ꯌꯥꯗꯕ ꯑꯔꯖꯤꯒꯤ ꯃꯇꯨꯡꯗ ꯂꯥꯛꯀꯅꯤ꯫',
    'Amounts can’t be below zero.':
        'ꯁꯦꯜ ꯃꯁꯤꯡ ꯁꯨꯟꯌꯗꯒꯤ ꯍꯦꯟꯅ ꯌꯥꯃꯗ꯭ꯔꯕ ꯌꯥꯔꯣꯏ꯫',
    'Appeal not about total income':
        'ꯑꯄꯤꯜ ꯑꯁꯤ ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝꯒꯤ ꯃꯔꯃꯗ ꯅꯠꯇꯦ',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'ꯅꯍꯥꯛꯀꯤ ꯊꯥꯗꯣꯛꯅꯕ ꯑꯔꯖꯤ ꯅꯨꯃꯤꯠ ꯇꯔꯥꯍꯨꯝ ꯂꯣꯏꯔꯕ ꯃꯇꯨꯡꯗ ꯄꯤꯈꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯇꯝ ꯑꯃꯠꯇ ꯂꯧꯊꯣꯛꯂꯣꯏ꯫',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'ꯁꯦꯛꯁꯟ 440ꯒꯤ ꯊꯥꯗꯣꯛꯅꯕ ꯑꯔꯖꯤꯅ ꯇꯦꯛꯁ ꯂꯦꯞꯄ ꯅꯠꯇ꯭ꯔꯒ ꯆꯩꯔꯥꯛꯀꯤ ꯑꯣꯔꯗꯔꯗ ꯈꯛ ꯃꯇꯝ ꯂꯦꯞꯍꯜꯂꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯗꯨꯒꯤ ꯇꯔꯤꯀꯁꯤꯡ ꯃꯐꯝ ꯑꯁꯤꯗ ꯂꯧꯈꯤꯗꯦ꯫',
    'Time paused while your waiver application is pending':
        'ꯊꯥꯗꯣꯛꯅꯕ ꯑꯔꯖꯤ ꯂꯦꯞꯂꯤꯉꯩ ꯐꯥꯑꯣꯕ ꯃꯇꯝ ꯂꯦꯞꯂꯤ',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'ꯑꯔꯖꯤ ꯌꯥꯗꯔꯕꯗꯤ, ꯌꯥꯗꯕ ꯐꯪꯈꯤꯕ ꯃꯇꯨꯡꯒꯤ ꯅꯨꯃꯤꯠꯇꯒꯤ ꯂꯦꯃꯍꯧꯔꯤꯕ ꯅꯨꯃꯤꯠꯁꯤꯡ ꯑꯃꯨꯛ ꯍꯟꯅ ꯃꯁꯤꯡ ꯊꯤꯒꯅꯤ (ꯁꯦꯛꯁꯟ 358(4))꯫',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯦꯂꯗ ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ)ꯗ Form 35 / 99 ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ꯫',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'ꯑꯄꯤꯂꯦꯠ ꯇ꯭ꯔꯥꯏꯕ꯭ꯌꯨꯅꯥꯂꯗ Form 36 / 115 ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ꯫',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'ꯊꯦꯡꯅꯈꯤꯕ ꯀꯥꯟꯅꯅꯕ ꯍꯥꯌꯖꯕꯒ ꯂꯣꯌꯅꯅ ꯍꯧꯖꯤꯀꯁꯨ ꯑꯄꯤꯜ ꯇꯧꯕ ꯌꯥꯏ꯫ ꯃꯔꯝ ꯆꯨꯝꯂꯕꯗꯤ ꯈꯛ ꯂꯧꯁꯤꯜꯂꯤ (ꯁꯦꯛꯁꯟ 358(5))꯫',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'ꯊꯦꯡꯅꯈꯤꯕ ꯀꯥꯟꯅꯅꯕ ꯍꯥꯌꯖꯕꯒ ꯂꯣꯌꯅꯅ ꯍꯧꯖꯤꯀꯁꯨ ꯑꯄꯤꯜ ꯇꯧꯕ ꯌꯥꯏ꯫ ꯃꯔꯝ ꯆꯨꯝꯂꯕꯗꯤ ꯈꯛ ꯂꯧꯁꯤꯜꯂꯤ (ꯁꯦꯛꯁꯟ 362(5))꯫',
    'Appeal to':
        'ꯑꯄꯤꯜ ꯀꯅꯥꯗ',
    'Form':
        'ꯐꯣꯔꯝ',
    'Time limit':
        'ꯃꯇꯝꯒꯤ ꯂꯤꯃꯤꯠ',
    '30 days, section 358(3)':
        'ꯅꯨꯃꯤꯠ 30, ꯁꯦꯛꯁꯟ 358(3)',
    'Two months, section 362(3)':
        'ꯊꯥ ꯑꯅꯤ, ꯁꯦꯛꯁꯟ 362(3)',
    'Days left once the rejection reaches you':
        'ꯌꯥꯗꯕ ꯐꯪꯂꯕ ꯃꯇꯨꯡꯗ ꯂꯦꯃꯍꯧꯔꯤꯕ ꯅꯨꯃꯤꯠ',
    'Last date':
        'ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ',
    'Days left':
        'ꯂꯦꯃꯍꯧꯔꯤꯕ ꯅꯨꯃꯤꯠ',
    'Days late':
        'ꯊꯦꯡꯅꯈꯤꯕ ꯅꯨꯃꯤꯠ',
    'Waiver application days left out (section 358(4))':
        'ꯊꯥꯗꯣꯛꯅꯕ ꯑꯔꯖꯤꯒꯤꯗꯃꯛ ꯂꯧꯊꯣꯛꯈꯤꯕ ꯅꯨꯃꯤꯠ (ꯁꯦꯛꯁꯟ 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'ꯊꯥꯗꯣꯛꯅꯕ ꯑꯔꯖꯤꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ (ꯁꯦꯛꯁꯟ 440(2))',
    'Appeal fee':
        'ꯑꯄꯤꯂꯒꯤ ꯐꯤ',
    'Pay before filing (section 358(6))':
        'ꯑꯄꯤꯂꯒꯤ ꯃꯃꯥꯡꯗ ꯄꯤꯌꯨ (ꯁꯦꯛꯁꯟ 358(6))',
    'Advance tax due':
        'ꯄꯤꯒꯗꯕ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ',
    'Rectification open until (section 287(8))':
        'ꯁꯦꯃꯗꯣꯛꯄ ꯇꯔꯤꯛ ꯑꯁꯤ ꯐꯥꯑꯣꯕ (ꯁꯦꯛꯁꯟ 287(8))',
    'Form 35 / 99':
        'ꯐꯣꯔꯝ 35 / 99',
    'Form 36 / 115':
        'ꯐꯣꯔꯝ 36 / 115',
    'As you entered':
        'ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕꯒꯨꯝꯅ',
    'Less tax already paid':
        'ꯊꯥꯗꯣꯛꯄ: ꯍꯥꯟꯅꯅ ꯄꯤꯔꯕ ꯇꯦꯛꯁ',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, ꯑꯦꯗꯚꯥꯟꯁ ꯑꯃꯁꯨꯡ ꯁꯦꯜꯐ-ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯇꯦꯛꯁ',
    'Pay before filing':
        'ꯑꯄꯤꯂꯒꯤ ꯃꯃꯥꯡꯗ ꯄꯤꯌꯨ',
    'Not less than zero':
        'ꯁꯨꯟꯌꯗꯒꯤ ꯍꯦꯟꯅ ꯌꯥꯝꯗꯕ ꯅꯠꯇꯦ',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'ꯅꯍꯥꯛꯅ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯑꯄꯤꯂꯒꯤ ꯃꯃꯥꯡꯗ ꯆꯍꯤ ꯑꯗꯨꯒꯤ ꯄꯤꯒꯗꯕ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁꯀꯥ ꯆꯥꯡ ꯃꯥꯟꯅꯕ ꯁꯦꯜ ꯄꯤꯌꯨ, ꯅꯠꯇ꯭ꯔꯒ ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ)ꯗ ꯊꯥꯗꯣꯛꯅꯕ ꯍꯥꯌꯖꯧ (ꯁꯦꯛꯁꯟ 358(7))꯫',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'ꯁꯦꯃꯗꯣꯛꯄ ꯑꯁꯤ ꯔꯦꯀꯣꯔꯗꯇ ꯃꯌꯦꯛ ꯁꯦꯡꯅ ꯎꯕ ꯑꯁꯣꯏꯕꯒꯤꯗꯃꯛꯅꯤ, ꯑꯃꯁꯨꯡ ꯆꯍꯤ ꯃꯔꯤ ꯑꯣꯔꯗꯔ ꯄꯥꯁ ꯇꯧꯈꯤꯕ ꯐꯥꯏꯅꯥꯟꯁꯤꯌꯜ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯃꯁꯤꯡ ꯊꯤꯔꯤ: ꯃꯊꯛꯇ ꯂꯩꯕ ꯇꯔꯤꯛ ꯑꯁꯤꯅ ꯃꯗꯨ ꯑꯣꯔꯗꯔ ꯐꯪꯈꯤꯕ ꯆꯍꯤ ꯑꯣꯏꯅ ꯂꯧꯔꯤ꯫',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'ꯅꯨꯃꯤꯠ ꯇꯔꯥꯍꯨꯝ ꯅꯠꯇ꯭ꯔꯒ ꯊꯥ ꯑꯅꯤ ꯑꯁꯤ ꯑꯣꯔꯗꯔ ꯐꯪꯈꯤꯕ ꯃꯇꯨꯡꯒꯤ ꯅꯨꯃꯤꯠꯇꯒꯤ ꯃꯁꯤꯡ ꯊꯤꯔꯤ꯫ ꯑꯔꯣꯏꯕ ꯅꯨꯃꯤꯠ ꯅꯣꯡꯃꯥꯏꯖꯤꯡ ꯅꯠꯇ꯭ꯔꯒ ꯅꯨꯃꯤꯠ ꯊꯦꯡꯕ ꯑꯣꯏꯔꯕꯗꯤ, ꯃꯗꯨꯒꯤ ꯃꯃꯥꯡꯗ ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ꯫',
    'Before you file':
        'ꯐꯥꯏꯜ ꯇꯧꯗ꯭ꯔꯤꯉꯩꯗ',
    'Keep the order, the notice of demand and the date each reached you.':
        'ꯑꯣꯔꯗꯔ, ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁ ꯑꯃꯁꯨꯡ ꯈꯨꯗꯤꯡꯃꯛ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ ꯊꯝꯃꯨ꯫',
    'Pay the tax on your own return first, and keep the challan.':
        'ꯑꯍꯥꯅꯕꯗ ꯅꯁꯥꯒꯤ ꯔꯤꯇꯔꯟꯒꯤ ꯇꯦꯛꯁ ꯄꯤꯌꯨ, ꯑꯃꯁꯨꯡ ꯆꯂꯥꯟ ꯊꯝꯃꯨ꯫',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'ꯀꯃꯤꯁꯟꯅꯔ (ꯑꯄꯤꯜ)ꯒꯤ ꯑꯣꯔꯗꯔ ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ Form 35 / 99 ꯑꯄꯤꯜ ꯊꯝꯃꯨ꯫',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'ꯑꯄꯤꯂꯒꯤ ꯃꯔꯝ (grounds of appeal) ꯏꯕꯤꯌꯨ: ꯌꯥꯗꯕ ꯋꯥꯐꯝ ꯈꯨꯗꯤꯡꯃꯛ ꯇꯣꯉꯥꯟꯅ ꯂꯥꯏꯟ ꯑꯃꯗ꯫',
    'Value':
        'ꯃꯃꯜ',
    'Notice explainer':
        'ꯅꯣꯇꯤꯁ ꯈꯉꯕ',
    'Revised return checker':
        'ꯁꯦꯃꯗꯣꯛꯂꯕ ꯔꯤꯇꯔꯟ ꯌꯦꯡꯁꯤꯟꯕ',
    'Intimation checker':
        'ꯈꯪꯍꯟꯕ (intimation) ꯌꯦꯡꯁꯤꯟꯕ',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ꯑꯄꯤꯂꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ꯑꯄꯤꯂꯒꯤ ꯃꯇꯝ $1$2$3 ꯗ ꯂꯣꯏꯔꯦ'),
    ('^(\\d+) days?$',
     'ꯅꯨꯃꯤꯠ $1'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ $1 ꯐꯥꯑꯣꯕ'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ $1 ꯍꯦꯟꯕ'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝꯒꯤ $1, ꯈ꯭ꯕꯥꯏꯗꯒꯤ ꯌꯥꯝꯕ $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝꯒꯤ $1, ꯃꯊꯪꯒꯤ ꯃꯄꯨꯡ ꯐꯥꯕ ꯔꯨꯄꯤ ꯐꯥꯑꯣꯕ'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ꯇ꯭ꯔꯥꯏꯕ꯭ꯌꯨꯅꯥꯂꯗ ꯗꯤꯃꯥꯟꯗ ꯂꯦꯞꯍꯟꯅꯕ (stay of demand) ꯍꯥꯌꯖꯅꯕ $1 ꯍꯦꯅꯒꯠꯅ ꯄꯤꯒꯗꯕꯅꯤ (ꯁꯦꯛꯁꯟ 362(8))꯫ ꯁꯦꯛꯁꯟ 358(6)ꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ ꯑꯄꯤꯂꯒꯤ ꯃꯃꯥꯡꯗ ꯅꯁꯥꯒꯤ ꯔꯤꯇꯔꯟꯒꯤ ꯇꯦꯛꯁ ꯄꯤꯒꯗꯕꯅꯤ: ꯃꯗꯨ ꯑꯍꯥꯅꯕ ꯑꯄꯤꯂꯗꯃꯛ ꯄꯤꯔꯦ꯫'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     'ꯐꯤ $1 ꯄꯤꯌꯨ ꯑꯃꯁꯨꯡ ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯦꯂꯗ Form 35 / 99 ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ꯫'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     'ꯐꯤ $1 ꯄꯤꯌꯨ ꯑꯃꯁꯨꯡ ꯇ꯭ꯔꯥꯏꯕ꯭ꯌꯨꯅꯥꯂꯗ Form 36 / 115 ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ꯫'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'ꯅꯣꯇꯤꯁ ꯃꯇꯝꯗ ꯂꯥꯀꯈꯤꯕꯔ?'})
# ---- END round-64 tax-time-limits-checker
