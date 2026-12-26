"""mni page mni/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯂꯩꯕ ꯃꯤꯒꯤ ꯇꯦꯛꯁ ꯆꯦꯛꯂꯤꯁ꯭ꯠ',
    title='ꯌꯨꯝ ꯂꯩꯕ ꯃꯇꯃꯗ ꯇꯦꯛꯁꯀꯤ ꯆꯦꯛꯂꯤꯁ꯭ꯠ: TDS, ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯀ꯭ꯌꯥꯁ' + " | " + C.SITE_NAME,
    desc='ꯌꯨꯝ, ꯐ꯭ꯂꯥꯠ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯂꯣꯠ ꯂꯩꯔꯤꯕꯔ? ꯀꯛꯀꯗꯕ TDS, ꯁꯤꯟꯅꯕ ꯇꯔꯤꯛ, ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜꯒꯤ ꯈꯦꯟꯅꯕ, ꯀ꯭ꯌꯥꯁꯀꯤ ꯉꯝꯈꯩ ꯑꯃꯁꯨꯡ NRI ꯌꯣꯟꯕ ꯃꯤꯒꯤ ꯅꯤꯌꯝ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    blurb='ꯌꯨꯝ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯂꯣꯠ ꯂꯩꯔꯤꯕꯗ: ꯀꯛꯀꯗꯕ TDS, ꯁꯤꯟꯅꯕ ꯇꯔꯤꯛ, ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜꯒꯤ ꯈꯦꯟꯅꯕ, ꯀ꯭ꯌꯥꯁꯀꯤ ꯉꯝꯈꯩ ꯑꯃꯁꯨꯡ NRI ꯌꯣꯟꯕ ꯃꯤꯒꯤ ꯅꯤꯌꯝ꯫',
    h1='ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯂꯩꯕ ꯃꯤꯒꯤ ꯇꯦꯛꯁ ꯆꯦꯛꯂꯤꯁ꯭ꯠ',
    lede='ꯌꯨꯝ, ꯐ꯭ꯂꯥꯠ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯂꯣꯠ ꯂꯩꯔꯤꯕꯔ? ꯃꯃꯜ, ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯄꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ TDS ꯀꯌꯥ ꯀꯛꯀꯗꯒꯦ ꯑꯃꯁꯨꯡ ꯀꯗꯥꯏꯐꯥꯑꯣꯕ ꯁꯤꯟꯒꯗꯒꯦ, ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜꯒꯤ ꯈꯦꯟꯅꯕ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯀꯥꯟꯅꯕꯅꯤ ꯅꯠꯔꯥ, ꯀ꯭ꯌꯥꯁ ꯆꯠꯀꯗ꯭ꯔꯥ, ꯑꯃꯁꯨꯡ ꯌꯣꯟꯕ ꯃꯤ ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯔꯕꯗꯤ ꯀꯔꯤ ꯍꯣꯡꯒꯅꯤ ꯍꯥꯌꯕ ꯎꯒꯅꯤ꯫',
    small='1 ꯑꯦꯞꯔꯤꯜ 2026ꯗꯒꯤ ꯑꯇꯣꯞꯄ ꯃꯤꯑꯣꯏ ꯑꯃꯗꯒꯤ ꯂꯝ ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯝ (ꯂꯧꯕꯨꯛꯀꯤ ꯂꯝ ꯅꯠꯇꯕ) ꯂꯩꯕ ꯃꯤꯑꯣꯏꯒꯤꯗꯃꯛ꯫ TDS, ꯈꯦꯟꯅꯕ ꯑꯃꯁꯨꯡ ꯀ꯭ꯌꯥꯁꯀꯤ ꯅꯤꯌꯝ ꯑꯁꯤ ꯁꯥꯏꯠ ꯑꯁꯤꯒꯤ ꯄ꯭ꯔꯣꯄꯔꯇꯤ TDS, NRI ꯄ꯭ꯔꯣꯄꯔꯇꯤ TDS, ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯈꯦꯟꯅꯕ ꯑꯃꯁꯨꯡ ꯀ꯭ꯌꯥꯁ ꯅꯤꯌꯝ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔꯁꯤꯡꯅ ꯍꯤꯁꯥꯕ ꯇꯧꯏ꯫' + ' ' + SHORT,
    secs=[
        ('ꯆꯦꯛꯂꯤꯁ꯭ꯠ ꯑꯁꯤ ꯀꯔꯝꯅ ꯁꯦꯝꯕꯒꯦ', [
            'ꯑꯍꯥꯅꯕꯗ ꯌꯣꯟꯕ ꯃꯤꯒꯤ PAN ꯂꯧꯕꯤꯌꯨ꯫ PAN ꯂꯩꯇ꯭ꯔꯕꯗꯤ TDS ꯈꯛꯇꯗꯒꯤ 20% (ꯁꯦꯛꯁꯟ 397(2))꯫ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯌꯣꯟꯕ ꯃꯤ: ꯃꯃꯜ ꯅꯠꯇ꯭ꯔꯒ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜꯒꯤ ꯃꯔꯛꯇ ꯍꯦꯟꯕ ꯑꯗꯨꯒꯤ 1%, ꯃꯈꯣꯌꯒꯤ ꯃꯅꯨꯡꯗ ꯑꯃꯃꯛ ₹50 ꯂꯥꯈ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯑꯣꯏꯔꯕꯗꯤ (ꯁꯦꯛꯁꯟ 393(1), ꯇꯦꯕꯜ ꯃꯁꯤꯡ 3(i), ꯑꯔꯤꯕ 194-IA; Note 3, ꯐꯥꯏꯅꯥꯟꯁ ꯑꯦꯛꯠ, 2026ꯅ ꯍꯣꯡꯗꯣꯀꯈꯤꯕ)꯫',
            'ꯀꯛꯈꯤꯕ ꯊꯥ ꯂꯣꯏꯔꯕ ꯃꯇꯨꯡꯗ ꯅꯨꯃꯤꯠ ꯇꯔꯥꯅꯤꯊꯣꯏꯒꯤ ꯃꯅꯨꯡꯗ ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯦꯂꯗ Form 141ꯅ TDS ꯁꯤꯟꯕꯤꯌꯨ (ꯅꯤꯌꯝ 218(3)), ꯑꯃꯁꯨꯡ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ ꯅꯨꯃꯤꯠ ꯇꯔꯥꯃꯉꯥꯒꯤ ꯃꯅꯨꯡꯗ ꯌꯣꯟꯕ ꯃꯤꯗ Form 132 ꯄꯤꯕꯤꯌꯨ꯫ TAN ꯃꯊꯧ ꯇꯥꯗꯦ꯫ ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯌꯣꯟꯕ ꯃꯤ: ꯃꯃꯜ ꯄꯨꯝꯅꯃꯛꯇ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟꯀꯤ ꯔꯦꯠ, ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯁꯦꯁ ꯌꯥꯎꯅ, ₹50 ꯂꯥꯈꯀꯤ ꯉꯝꯈꯩ ꯂꯩꯇꯦ (ꯁꯦꯛꯁꯟ 393(2), ꯑꯔꯤꯕ 195)꯫',
        ]),
        ('ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜꯒꯤ ꯈꯦꯟꯅꯕ ꯑꯃꯁꯨꯡ ꯀ꯭ꯌꯥꯁ', [
            'ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯑꯁꯤ ꯃꯃꯜꯗꯒꯤ, ₹50,000 ꯑꯃꯁꯨꯡ ꯃꯃꯜꯒꯤ 10% ꯃꯔꯛꯇ ꯍꯦꯟꯕ ꯑꯗꯨꯗꯒꯤꯁꯨ ꯍꯦꯟꯂꯕꯗꯤ, ꯈꯦꯟꯅꯕ ꯄꯨꯝꯅꯃꯛ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯍꯧꯔꯀꯐꯃꯗꯒꯤ ꯀꯥꯟꯅꯕꯅꯤ (ꯁꯦꯛꯁꯟ 92(2)(m), ꯑꯔꯤꯕ 56(2)(x))꯫ ꯃꯔꯤ ꯂꯩꯅꯕ ꯃꯤꯗꯒꯤ ꯂꯩꯔꯕꯗꯤ ꯅꯤꯌꯝ ꯑꯁꯤ ꯆꯠꯇꯦ꯫',
            'ꯌꯣꯟꯕ ꯃꯤꯅ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤꯗꯃꯛ ₹20,000 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯀ꯭ꯌꯥꯁꯇ ꯂꯧꯕ ꯌꯥꯔꯣꯏ, ꯑꯦꯗꯚꯥꯟꯁꯁꯨ (ꯁꯦꯛꯁꯟ 185; ꯁꯦꯛꯁꯟ 189(c)ꯗ “specified sum”), ꯅꯠꯇꯔꯕꯗꯤ ꯃꯍꯥꯛꯇ ꯃꯗꯨꯒꯤ ꯃꯥꯟꯅꯕ ꯆꯩꯔꯥꯛ ꯄꯤꯕ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 450)꯫ ꯑꯦꯀꯥꯎꯟꯠ ꯄꯦꯌꯤ ꯆꯦꯛ, ꯗ꯭ꯔꯥꯐꯠ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯡꯛ ꯇ꯭ꯔꯥꯟꯁꯐꯔꯅ ꯄꯤꯕꯤꯌꯨ꯫',
        ]),
        ('ꯈꯨꯗꯝ', [
            'ꯑꯥꯁꯥꯅ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯃꯗꯒꯤ ₹80,00,000ꯗ ꯐ꯭ꯂꯥꯠ ꯂꯩꯏ ꯑꯃꯁꯨꯡ 20 ꯑꯒꯁ꯭ꯠ 2026ꯗ ꯔꯦꯖꯤꯁ꯭ꯠꯔꯤ ꯇꯧꯏ꯫ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ₹92,00,000꯫ TDS ꯍꯦꯟꯕ ꯁꯦꯜ ꯑꯗꯨꯒꯤ 1%: ₹92,000; ꯌꯣꯟꯕ ꯃꯤꯅ ₹79,08,000 ꯐꯪꯏ꯫ Form 141ꯅ 30 ꯁꯦꯞꯇꯦꯝꯕꯔ 2026 ꯐꯥꯑꯣꯕ ꯁꯤꯟꯕ, Form 132 15 ꯑꯛꯇꯣꯕꯔ 2026 ꯐꯥꯑꯣꯕ꯫ ꯈꯦꯟꯅꯕ ₹12,00,000, ₹8,00,000ꯗꯒꯤ ꯍꯦꯟꯏ: ꯃꯁꯤ 2026-27ꯗ ꯃꯍꯥꯛꯀꯤ ꯀꯥꯟꯅꯕꯅꯤ꯫',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'ꯌꯣꯜꯂꯧꯅꯕ',
    'The seller is':
        'ꯌꯣꯟꯕ ꯃꯤ',
    'Resident in India':
        'ꯏꯟꯗꯤꯌꯥꯒꯤ ꯔꯦꯁꯤꯗꯦꯟꯠ',
    'Non-resident (NRI)':
        'ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'ꯇꯦꯛꯁꯀꯤꯗꯃꯛ, ꯁꯤꯇꯤꯖꯦꯅꯁꯤꯞ ꯅꯠꯇꯦ꯫ ꯌꯣꯟꯕ ꯃꯤ ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯔꯕꯗꯤ TDS ꯇꯣꯉꯥꯟꯏ',
    'Price you pay':
        'ꯅꯍꯥꯛꯅ ꯄꯤꯕ ꯃꯃꯜ',
    'All of it: the token, the advances and the rest':
        'ꯄꯨꯝꯅꯃꯛ: ꯇꯣꯀꯦꯟ, ꯑꯦꯗꯚꯥꯟꯁ ꯑꯃꯁꯨꯡ ꯑꯔꯦꯝꯕ',
    'Stamp duty value':
        'ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'ꯔꯦꯖꯤꯁ꯭ꯠꯔꯥꯔꯅ ꯂꯧꯕ ꯁꯔꯀꯥꯔꯒꯤ ꯃꯃꯜ꯫ ꯃꯃꯜꯒ ꯃꯥꯟꯅꯔꯕꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ',
    'Date you pay':
        'ꯄꯤꯕ ꯇꯔꯤꯛ',
    'The registration date, or the day you pay most of the price':
        'ꯔꯦꯖꯤꯁ꯭ꯠꯔꯤꯒꯤ ꯇꯔꯤꯛ, ꯅꯠꯇ꯭ꯔꯒ ꯃꯃꯜꯒꯤ ꯍꯦꯟꯕ ꯁꯔꯨꯛ ꯄꯤꯕ ꯅꯨꯃꯤꯠ',
    'The seller has not given me a PAN':
        'ꯌꯣꯟꯕ ꯃꯤꯅ ꯑꯩꯉꯣꯟꯗ PAN ꯄꯤꯗ꯭ꯔꯤ',
    'Paid in cash':
        'ꯀ꯭ꯌꯥꯁꯇ ꯄꯤꯕ',
    'Any part of the price, the token or an advance, in cash':
        'ꯃꯃꯜ, ꯇꯣꯀꯦꯟ ꯅꯠꯇ꯭ꯔꯒ ꯑꯦꯗꯚꯥꯟꯁꯀꯤ ꯁꯔꯨꯛ ꯑꯃꯠꯇ, ꯀ꯭ꯌꯥꯁꯇ',
    'Agreement signed before registration':
        'ꯔꯦꯖꯤꯁ꯭ꯠꯔꯤꯒꯤ ꯃꯃꯥꯡꯗ ꯇꯧꯈꯤꯕ ꯑꯦꯒ꯭ꯔꯤꯃꯦꯟꯠ',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'ꯃꯃꯜ ꯂꯦꯞꯈꯤꯕ ꯑꯦꯒ꯭ꯔꯤꯃꯦꯟꯠ ꯑꯗꯨ ꯔꯦꯖꯤꯁ꯭ꯠꯔꯤꯗꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯇꯔꯤꯛꯇ ꯁꯥꯏꯟ ꯇꯧꯈꯤ',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'ꯃꯃꯜꯒꯤ ꯁꯔꯨꯛ ꯈꯔ ꯑꯦꯒ꯭ꯔꯤꯃꯦꯟꯠꯀꯤ ꯇꯔꯤꯛꯇ ꯅꯠꯇ꯭ꯔꯒ ꯃꯃꯥꯡꯗ ꯑꯦꯀꯥꯎꯟꯠ ꯄꯦꯌꯤ ꯆꯦꯛ, ꯗ꯭ꯔꯥꯐꯠ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯡꯛ ꯇ꯭ꯔꯥꯟꯁꯐꯔꯅ ꯄꯤꯈꯤ',
    'Stamp duty value on the agreement date':
        'ꯑꯦꯒ꯭ꯔꯤꯃꯦꯟꯠꯀꯤ ꯇꯔꯤꯛꯇ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ',
    'Used instead of the value above when both boxes are ticked':
        'ꯕꯛꯁ ꯑꯅꯤꯃꯛꯇ ꯇꯤꯛ ꯂꯩꯔꯕꯗꯤ ꯃꯊꯛꯀꯤ ꯃꯃꯜꯒꯤ ꯃꯍꯨꯠꯇ ꯃꯁꯤ ꯂꯧꯏ',
    'You and the seller':
        'ꯅꯍꯥꯛ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯕ ꯃꯤ',
    'I am buying from a relative':
        'ꯑꯩꯅ ꯃꯔꯤ ꯂꯩꯅꯕ ꯃꯤ ꯑꯃꯗꯒꯤ ꯂꯩꯔꯤ',
    'Your other taxable income this year':
        'ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯇꯦꯛꯁ ꯀꯛꯀꯗꯕ ꯀꯥꯟꯅꯕ',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'ꯗꯤꯗꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯗ꯫ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜꯒꯤ ꯈꯦꯟꯅꯕꯗ ꯇꯦꯛꯁ ꯈꯟꯅꯅꯕꯒꯤꯗꯃꯛ ꯈꯛ',
    'A non-resident seller has owned it':
        'ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯌꯣꯟꯕ ꯃꯤꯒꯤ ꯃꯐꯃꯗ ꯃꯁꯤ ꯀꯌꯥ ꯃꯇꯝ ꯂꯩꯔꯕꯒꯦ',
    'More than 24 months':
        'ꯊꯥ 24ꯗꯒꯤ ꯍꯦꯟꯅ',
    '24 months or less':
        'ꯊꯥ 24 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯅ',
    'Your purchase':
        'ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ',
    'Enter the price you pay to see your checklist.':
        'ꯅꯍꯥꯛꯀꯤ ꯆꯦꯛꯂꯤꯁ꯭ꯠ ꯌꯦꯡꯅꯕ ꯅꯍꯥꯛꯅ ꯄꯤꯕ ꯃꯃꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'TDS on each payment, with joint buyers or sellers':
        'ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛꯇ TDS, ꯂꯣꯏꯅꯅ ꯂꯩꯕ ꯅꯠꯇ꯭ꯔꯒ ꯌꯣꯟꯕ ꯃꯤꯁꯤꯡ ꯌꯥꯎꯅ',
    'Check the date you pay.':
        'ꯄꯤꯕ ꯇꯔꯤꯛ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'Seller':
        'ꯌꯣꯟꯕ ꯃꯤ',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'ꯌꯣꯟꯕ ꯃꯤꯅ PAN ꯄꯤꯗ꯭ꯔꯤ: ꯅꯤꯌꯝ 217ꯒꯤ ꯃꯔꯣꯜ ꯄꯤꯗ꯭ꯔꯕꯗꯤ ꯍꯦꯟꯕ ꯔꯦꯠ ꯆꯠꯄ ꯌꯥꯏ꯫ ꯏꯔꯛꯇ ꯍꯥꯏꯖꯕꯤꯌꯨ꯫',
    'Check the seller’s PAN before the first payment.':
        'ꯑꯍꯥꯅꯕ ꯄꯤꯕꯒꯤ ꯃꯃꯥꯡꯗ ꯌꯣꯟꯕ ꯃꯤꯒꯤ PAN ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS ꯑꯁꯤ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜꯗꯅꯤ, ꯃꯔꯃꯗꯤ ꯃꯗꯨ ꯃꯃꯜꯗꯒꯤ ꯍꯦꯟꯏ꯫',
    'TDS rate':
        'TDSꯒꯤ ꯔꯦꯠ',
    'TDS to deduct':
        'ꯀꯛꯀꯗꯕ TDS',
    'You pay the seller':
        'ꯅꯍꯥꯛꯅ ꯌꯣꯟꯕ ꯃꯤꯗ ꯄꯤꯕ',
    'Deposit the TDS by':
        'TDS ꯁꯤꯟꯅꯕ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ',
    'Give the seller Form 132 by':
        'ꯌꯣꯟꯕ ꯃꯤꯗ Form 132 ꯄꯤꯅꯕ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ',
    'File Form 144 by':
        'Form 144 ꯐꯥꯏꯜ ꯇꯧꯅꯕ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ',
    'Give the seller Form 131 by':
        'ꯌꯣꯟꯕ ꯃꯤꯗ Form 131 ꯄꯤꯅꯕ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ',
    'Enter the date you pay to see the deposit dates.':
        'ꯁꯤꯟꯅꯕ ꯇꯔꯤꯛꯁꯤꯡ ꯌꯦꯡꯅꯕ ꯄꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'ꯃꯔꯤ ꯂꯩꯅꯕ ꯃꯤꯗꯒꯤ ꯂꯩꯕ: ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜꯒꯤ ꯈꯦꯟꯅꯕ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯀꯥꯟꯅꯕ ꯅꯠꯇꯦ (ꯁꯦꯛꯁꯟ 92(3))꯫',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'ꯔꯦꯖꯤꯁ꯭ꯠꯔꯥꯔꯗ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯍꯪꯕꯤꯌꯨ: ꯃꯗꯨ ꯃꯃꯜꯗꯒꯤ ꯉꯝꯈꯩꯗꯒꯤ ꯍꯦꯟꯅ ꯋꯥꯡꯂꯕꯗꯤ, ꯈꯦꯟꯅꯕ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯀꯥꯟꯅꯕꯅꯤ꯫',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'ꯑꯦꯒ꯭ꯔꯤꯃꯦꯟꯠꯀꯤ ꯇꯔꯤꯛꯀꯤ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯂꯧꯔꯦ: ꯑꯦꯒ꯭ꯔꯤꯃꯦꯟꯠ ꯃꯃꯥꯡꯗ ꯇꯧꯈꯤ ꯑꯃꯁꯨꯡ ꯁꯔꯨꯛ ꯈꯔ ꯕ꯭ꯌꯥꯡꯀꯅ ꯄꯤꯈꯤ꯫',
    'The stamp duty value is not above the price: no income to declare.':
        'ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯃꯃꯜꯗꯒꯤ ꯍꯦꯟꯗꯦ: ꯇꯥꯛꯀꯗꯕ ꯀꯥꯟꯅꯕ ꯂꯩꯇꯦ꯫',
    'Stamp duty value above the price':
        'ꯃꯃꯜꯗꯒꯤ ꯍꯦꯟꯕ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ',
    'Limit for the gap':
        'ꯈꯦꯟꯅꯕꯒꯤ ꯉꯝꯈꯩ',
    'Income to declare':
        'ꯇꯥꯛꯀꯗꯕ ꯀꯥꯟꯅꯕ',
    'Estimated extra tax, with cess':
        'ꯈꯟꯅꯕ ꯍꯦꯟꯅ ꯇꯦꯛꯁ, ꯁꯦꯁ ꯌꯥꯎꯅ',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'ꯍꯦꯟꯅ ꯇꯦꯛꯁ ꯑꯁꯤ ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯈꯤꯕ ꯑꯇꯣꯞꯄ ꯀꯥꯟꯅꯕꯗꯒꯤ ꯁ꯭ꯂꯦꯕ ꯔꯦꯠꯇ ꯈꯟꯅꯕ ꯑꯃꯅꯤ꯫',
    'Cash limit (section 185)':
        'ꯀ꯭ꯌꯥꯁꯀꯤ ꯉꯝꯈꯩ (ꯁꯦꯛꯁꯟ 185)',
    'The cash is more than the price: check the figures.':
        'ꯀ꯭ꯌꯥꯁ ꯑꯁꯤ ꯃꯃꯜꯗꯒꯤ ꯍꯦꯟꯏ: ꯃꯁꯤꯡꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛꯇꯒꯤ TDS ꯀꯛꯏ꯫ ꯃꯊꯛꯀꯤ ꯇꯔꯤꯛꯁꯤꯡ ꯑꯁꯤ ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯈꯤꯕ ꯇꯔꯤꯛꯀꯤ ꯄꯤꯕꯒꯤꯗꯃꯛꯅꯤ; ꯑꯇꯣꯞꯄ ꯊꯥꯗ ꯄꯤꯈꯤꯕ ꯇꯣꯀꯦꯟ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠꯀꯤ ꯃꯁꯥꯒꯤ ꯇꯔꯤꯛ ꯂꯩ꯫',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'ꯌꯣꯟꯕ ꯃꯤꯅ ꯌꯣꯟꯕꯒꯤ ꯃꯃꯥꯡꯗ ꯍꯟꯅ ꯀꯛꯄꯒꯤ ꯁꯔꯇꯤꯐꯤꯀꯦꯠ (Form 128) ꯂꯧꯔꯕꯗꯤ TDS ꯑꯁꯤ ꯍꯟꯊꯕ ꯌꯥꯏ꯫',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'ꯃꯁꯤꯡꯁꯤꯡ ꯑꯁꯤ ꯁꯥꯏꯠ ꯑꯁꯤꯒꯤ TDS, ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯀ꯭ꯌꯥꯁ ꯅꯤꯌꯝ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔꯁꯤꯡꯅ ꯍꯤꯁꯥꯕ ꯇꯧꯈꯤꯕꯅꯤ꯫ ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ꯫',
    'Your checklist':
        'ꯅꯍꯥꯛꯀꯤ ꯆꯦꯛꯂꯤꯁ꯭ꯠ',
    'Download calendar file (.ics)':
        'ꯀꯦꯂꯦꯟꯗꯔ ꯐꯥꯏꯜ (.ics) ꯗꯥꯎꯅꯂꯣꯗ ꯇꯧꯕꯤꯌꯨ',
    'No TDS to deduct':
        'ꯀꯛꯀꯗꯕ TDS ꯂꯩꯇꯦ',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'ꯀꯛꯀꯗꯕ TDS: $1$2$3, $4 ꯐꯥꯑꯣꯕ ꯁꯤꯟꯕꯤꯌꯨ'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ꯀꯛꯀꯗꯕ TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'ꯅꯍꯥꯛꯅ ꯌꯣꯟꯕ ꯃꯤꯗ $1 ꯄꯤꯏ꯫'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'ꯅꯍꯥꯛꯅ ꯌꯣꯟꯕ ꯃꯤꯗ $1 ꯄꯤꯏ꯫ ꯑꯇꯣꯞꯄ ꯋꯥꯐꯝ ꯑꯃꯗ ꯊꯕꯛ ꯃꯊꯧ ꯇꯥꯏ: ꯆꯦꯛꯂꯤꯁ꯭ꯠ ꯌꯦꯡꯕꯤꯌꯨ꯫'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'ꯅꯍꯥꯛꯅ ꯌꯣꯟꯕ ꯃꯤꯗ $1 ꯄꯤꯏ꯫ ꯑꯇꯣꯞꯄ ꯋꯥꯐꯝ ꯑꯅꯤꯗ ꯊꯕꯛ ꯃꯊꯧ ꯇꯥꯏ: ꯆꯦꯛꯂꯤꯁ꯭ꯠ ꯌꯦꯡꯕꯤꯌꯨ꯫'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ꯆꯦꯛꯂꯤꯁ꯭ꯠ ꯑꯁꯤ Income-tax Act, 2025ꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ $1ꯗꯒꯤ ꯄꯤꯕꯁꯤꯡꯒꯤꯗꯃꯛꯅꯤ꯫'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'ꯌꯣꯟꯕ ꯃꯤꯅ PAN ꯄꯤꯗ꯭ꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ TDS $1 (ꯁꯦꯛꯁꯟ 397(2))꯫ ꯄꯤꯗ꯭ꯔꯤꯉꯩꯗ PAN ꯍꯥꯏꯖꯕꯤꯌꯨ꯫'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'ꯅꯍꯥꯛꯅ ꯄꯤꯕꯗꯒꯤ $1 TDS ꯀꯛꯄꯤꯌꯨ, ꯇꯣꯀꯦꯟ ꯑꯃꯁꯨꯡ ꯑꯦꯗꯚꯥꯟꯁ ꯌꯥꯎꯅ꯫'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS ꯂꯩꯇꯦ: ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯑꯅꯤꯃꯛ $1ꯗꯒꯤ ꯍꯟꯊꯔꯤ꯫'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS ꯀꯛꯄꯤꯌꯨ (ꯃꯃꯜ ꯄꯨꯝꯅꯃꯛꯀꯤ $2): ꯌꯣꯟꯕ ꯃꯤ ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯅꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ $3 ꯅꯠꯇꯦ, ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟꯀꯤ ꯔꯦꯠ ꯆꯠꯂꯤ꯫'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯦꯂꯗ Form 141 (Schedule E)ꯅ $1 ꯐꯥꯑꯣꯕ TDS ꯁꯤꯟꯕꯤꯌꯨ꯫'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯦꯂꯗ Form 141ꯅ $1 ꯐꯥꯑꯣꯕ TDS ꯁꯤꯟꯕꯤꯌꯨ꯫ TAN ꯃꯊꯧ ꯇꯥꯗꯦ꯫'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ꯐꯥꯑꯣꯕ ꯌꯣꯟꯕ ꯃꯤꯗ Form 132 ꯄꯤꯕꯤꯌꯨ꯫'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN ꯂꯧꯕꯤꯌꯨ, $1 ꯐꯥꯑꯣꯕ TDS ꯁꯤꯟꯕꯤꯌꯨ ꯑꯃꯁꯨꯡ $2 ꯐꯥꯑꯣꯕ Form 144 ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ꯫'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ꯐꯥꯑꯣꯕ ꯌꯣꯟꯕ ꯃꯤꯗ Form 131 ꯄꯤꯕꯤꯌꯨ꯫'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯃꯃꯜꯗꯒꯤ $1 ꯍꯦꯟꯏ, $2ꯒꯤ ꯉꯝꯈꯩꯗꯒꯤ ꯍꯦꯟꯏ: $4ꯒꯤ ꯔꯤꯇꯔꯟꯗ $3 ꯑꯁꯤ ꯑꯇꯣꯞꯄ ꯍꯧꯔꯀꯐꯃꯗꯒꯤ ꯀꯥꯟꯅꯕ ꯑꯣꯏꯅ ꯇꯥꯛꯄꯤꯌꯨ (ꯁꯦꯛꯁꯟ 92(2)(m))꯫'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'ꯌꯣꯟꯕ ꯃꯇꯃꯗ ꯅꯍꯥꯛꯀꯤ ꯃꯃꯜ ꯊꯤꯕ ꯑꯁꯤ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯑꯣꯏꯒꯅꯤ, $1꯫'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'ꯔꯤꯇꯔꯟꯒꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ $1: ꯈꯦꯟꯅꯕ ꯑꯗꯨ ꯑꯇꯣꯞꯄ ꯍꯧꯔꯀꯐꯃꯗꯒꯤ ꯀꯥꯟꯅꯕ ꯑꯣꯏꯅ ꯇꯥꯛꯄꯤꯌꯨ꯫'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ꯃꯃꯜꯗꯒꯤ $1 ꯍꯦꯟꯏ, $2ꯒꯤ ꯉꯝꯈꯩꯒꯤ ꯃꯅꯨꯡꯗ: ꯇꯥꯛꯀꯗꯕ ꯀꯥꯟꯅꯕ ꯂꯩꯇꯦ꯫'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 ꯀ꯭ꯌꯥꯁ, $2ꯗꯒꯤ ꯍꯟꯊꯔꯤ (ꯁꯦꯛꯁꯟ 185)꯫ ꯑꯔꯦꯝꯕ ꯑꯗꯨ ꯑꯦꯀꯥꯎꯟꯠ ꯄꯦꯌꯤ ꯆꯦꯛ, ꯗ꯭ꯔꯥꯐꯠ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯡꯛ ꯇ꯭ꯔꯥꯟꯁꯐꯔꯅ ꯄꯤꯕꯤꯌꯨ꯫'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 ꯀ꯭ꯌꯥꯁ ꯌꯥꯗꯦ: ꯌꯣꯟꯕ ꯃꯤꯅ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤꯗꯃꯛ $2 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯀ꯭ꯌꯥꯁꯇ ꯂꯧꯕ ꯌꯥꯔꯣꯏ, ꯑꯦꯗꯚꯥꯟꯁꯁꯨ (ꯁꯦꯛꯁꯟ 185)꯫ ꯑꯦꯀꯥꯎꯟꯠ ꯄꯦꯌꯤ ꯆꯦꯛ, ꯗ꯭ꯔꯥꯐꯠ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯡꯛ ꯇ꯭ꯔꯥꯟꯁꯐꯔꯅ ꯄꯤꯕꯤꯌꯨ꯫'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'ꯑꯦꯀꯥꯎꯟꯠ ꯄꯦꯌꯤ ꯆꯦꯛ, ꯗ꯭ꯔꯥꯐꯠ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯡꯛ ꯇ꯭ꯔꯥꯟꯁꯐꯔꯅ ꯄꯤꯕꯤꯌꯨ: ꯌꯣꯟꯕ ꯃꯤꯅ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤꯗꯃꯛ $1 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯀ꯭ꯌꯥꯁꯇ ꯂꯧꯕ ꯌꯥꯔꯣꯏ (ꯁꯦꯛꯁꯟ 185)꯫'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
