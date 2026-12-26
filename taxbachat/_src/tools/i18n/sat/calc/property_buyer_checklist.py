"""sat page sat/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ᱥᱚᱢᱯᱚᱛᱤ ᱠᱤᱨᱤᱧ ᱦᱚᱲ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱪᱮᱠᱞᱤᱥᱴ',
    title='ᱚᱲᱟᱜ ᱠᱤᱨᱤᱧ ᱚᱠᱛᱚ ᱴᱮᱠᱥ ᱪᱮᱠᱞᱤᱥᱴ: TDS, ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱟᱨ ᱱᱟᱜᱟᱫ' + " | " + C.SITE_NAME,
    desc='ᱚᱲᱟᱜ, ᱯᱷᱞᱟᱴ ᱥᱮ ᱯᱞᱚᱴ ᱠᱤᱨᱤᱧ ᱠᱟᱱᱟᱢ? ᱠᱟᱴᱟᱣ ᱞᱟᱹᱠᱛᱤ TDS ᱟᱨ ᱡᱚᱢᱟ ᱢᱟᱹᱦᱤᱛ, ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ, ᱱᱟᱜᱟᱫ ᱥᱤᱢᱟ ᱟᱨ NRI ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱱᱤᱭᱚᱢ ᱧᱮᱞ ᱢᱮ᱾',
    blurb='ᱚᱲᱟᱜ ᱥᱮ ᱯᱞᱚᱴ ᱠᱤᱨᱤᱧ: ᱠᱟᱴᱟᱣ ᱞᱟᱹᱠᱛᱤ TDS ᱟᱨ ᱡᱚᱢᱟ ᱢᱟᱹᱦᱤᱛ, ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ, ᱱᱟᱜᱟᱫ ᱥᱤᱢᱟ ᱟᱨ NRI ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱱᱤᱭᱚᱢ᱾',
    h1='ᱥᱚᱢᱯᱚᱛᱤ ᱠᱤᱨᱤᱧ ᱦᱚᱲ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱪᱮᱠᱞᱤᱥᱴ',
    lede='ᱚᱲᱟᱜ, ᱯᱷᱞᱟᱴ ᱥᱮ ᱯᱞᱚᱴ ᱠᱤᱨᱤᱧ ᱠᱟᱱᱟᱢ? ᱫᱟᱢ, ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱟᱨ ᱮᱢ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾ ᱛᱤᱱᱟᱹ TDS ᱠᱟᱴᱟᱣ ᱞᱟᱹᱠᱛᱤ ᱟᱨ ᱛᱤᱥ ᱦᱟᱹᱵᱤᱡ ᱡᱚᱢᱟ ᱞᱟᱹᱠᱛᱤ, ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱥᱮ ᱵᱟᱝ, ᱱᱟᱜᱟᱫ ᱪᱟᱞᱟᱜ-ᱟ ᱥᱮ ᱵᱟᱝ, ᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱠᱷᱟᱱ ᱪᱮᱫ ᱵᱚᱫᱚᱞᱚᱜ-ᱟ, ᱧᱮᱞ ᱧᱟᱢᱟᱢ᱾',
    small='ᱡᱟᱦᱟᱸ ᱦᱚᱲ 1 ᱮᱯᱨᱤᱞ 2026 ᱠᱷᱚᱱ ᱮᱴᱟᱜ ᱦᱚᱲ ᱠᱷᱚᱱ ᱚᱛ ᱥᱮ ᱚᱲᱟᱜ (ᱪᱟᱥᱟ ᱚᱛ ᱵᱟᱝ) ᱠᱤᱨᱤᱧ ᱮᱫᱟ, ᱩᱱᱤ ᱞᱟᱹᱜᱤᱫ᱾ TDS, ᱯᱷᱟᱨᱟᱠ ᱟᱨ ᱱᱟᱜᱟᱫ ᱱᱤᱭᱚᱢ ᱱᱚᱶᱟ ᱥᱟᱭᱤᱴ ᱨᱮᱭᱟᱜ ᱥᱚᱢᱯᱚᱛᱤ TDS, NRI ᱥᱚᱢᱯᱚᱛᱤ TDS, ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱯᱷᱟᱨᱟᱠ ᱟᱨ ᱱᱟᱜᱟᱫ ᱱᱤᱭᱚᱢ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱛᱮ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ᱾' + ' ' + SHORT,
    secs=[
        ('ᱪᱮᱠᱞᱤᱥᱴ ᱪᱮᱫ ᱞᱮᱠᱟ ᱛᱮᱭᱟᱨᱚᱜᱼᱟ', [
            'ᱯᱟᱹᱦᱤᱞ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱨᱮᱭᱟᱜ PAN ᱦᱟᱛᱟᱣ ᱢᱮ᱾ PAN ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ TDS ᱠᱚᱢ ᱠᱷᱚᱱ ᱠᱚᱢ 20% (ᱫᱷᱟᱨᱟ 397(2))᱾ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ: ᱫᱟᱢ ᱥᱮ ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱨᱮ ᱡᱟᱦᱟᱸ ᱵᱟᱹᱲᱛᱤ ᱚᱱᱟ ᱨᱮᱭᱟᱜ 1%, ᱡᱚᱠᱷᱚᱱ ᱵᱟᱨᱭᱟ ᱨᱮᱭᱟᱜ ᱢᱤᱫ ₹50 ᱞᱟᱠᱷ ᱥᱮ ᱵᱟᱹᱲᱛᱤ (ᱫᱷᱟᱨᱟ 393(1), ᱴᱮᱵᱩᱞ ᱞᱮᱠᱷᱟ 3(i), ᱢᱟᱨᱮ 194-IA; Note 3, ᱯᱷᱟᱭᱤᱱᱟᱱᱥ ᱮᱠᱴ, 2026 ᱞᱮᱠᱟᱛᱮ ᱵᱚᱫᱚᱞᱟᱠᱟᱱ)᱾',
            'ᱠᱟᱴᱟᱣ ᱪᱟᱸᱫᱚ ᱪᱟᱵᱟ ᱠᱷᱚᱱ ᱯᱮᱠᱚᱭ ᱫᱤᱱ ᱵᱷᱤᱛᱨᱤ ᱤ-ᱯᱷᱟᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ ᱨᱮ Form 141 ᱦᱚᱛᱮᱛᱮ TDS ᱡᱚᱢᱟ ᱢᱮ (ᱱᱤᱭᱚᱢ 218(3)), ᱟᱨ ᱚᱱᱟ ᱛᱟᱭᱚᱢ ᱜᱮᱞ ᱢᱚᱬᱮ ᱫᱤᱱ ᱵᱷᱤᱛᱨᱤ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱠᱮ Form 132 ᱮᱢ ᱢᱮ᱾ TAN ᱵᱟᱝ ᱞᱟᱹᱠᱛᱤᱭᱟ᱾ ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ: ᱡᱚᱛᱚ ᱫᱟᱢ ᱨᱮ ᱠᱮᱯᱤᱴᱟᱞ ᱜᱮᱱ ᱨᱮᱴ, ᱥᱟᱨᱪᱟᱨᱡ ᱟᱨ ᱥᱮᱥ ᱥᱟᱶ, ₹50 ᱞᱟᱠᱷ ᱨᱮᱭᱟᱜ ᱥᱤᱢᱟ ᱵᱟᱹᱱᱩᱜ (ᱫᱷᱟᱨᱟ 393(2), ᱢᱟᱨᱮ 195)᱾',
        ]),
        ('ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ ᱟᱨ ᱱᱟᱜᱟᱫ', [
            'ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱫᱟᱢ ᱠᱷᱚᱱ, ₹50,000 ᱟᱨ ᱫᱟᱢ ᱨᱮᱭᱟᱜ 10% ᱨᱮ ᱡᱟᱦᱟᱸ ᱵᱟᱹᱲᱛᱤ ᱚᱱᱟ ᱠᱷᱚᱱ ᱦᱚᱸ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ, ᱡᱚᱛᱚ ᱯᱷᱟᱨᱟᱠ ᱟᱢᱟᱜ ᱮᱴᱟᱜ ᱥᱨᱚᱛ ᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ ᱠᱟᱱᱟ (ᱫᱷᱟᱨᱟ 92(2)(m), ᱢᱟᱨᱮ 56(2)(x))᱾ ᱥᱟᱜᱟᱭ ᱦᱚᱲ ᱠᱷᱚᱱ ᱠᱤᱨᱤᱧ ᱨᱮ ᱱᱚᱶᱟ ᱱᱤᱭᱚᱢ ᱵᱟᱝ ᱞᱟᱜᱟᱣᱚᱜᱼᱟ᱾',
            'ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱥᱚᱢᱯᱚᱛᱤ ᱞᱟᱹᱜᱤᱫ ₹20,000 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱱᱟᱜᱟᱫ ᱵᱟᱝ ᱦᱟᱛᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ, ᱞᱟᱦᱟ ᱴᱟᱠᱟ ᱦᱚᱸ (ᱫᱷᱟᱨᱟ 185; ᱫᱷᱟᱨᱟ 189(c) ᱨᱮ “specified sum”), ᱵᱟᱝᱠᱷᱟᱱ ᱩᱱᱤ ᱪᱮᱛᱟᱱ ᱨᱮ ᱚᱛᱠᱟ ᱜᱮ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 450)᱾ ᱮᱠᱟᱩᱱᱴ ᱯᱮᱭᱤ ᱪᱮᱠ, ᱰᱨᱟᱯᱴ ᱥᱮ ᱵᱮᱸᱠ ᱴᱨᱟᱱᱥᱯᱷᱟᱨ ᱛᱮ ᱮᱢ ᱢᱮ᱾',
        ]),
        ('ᱧᱮᱞ ᱞᱮᱠᱟ', [
            'ᱟᱥᱟ ᱢᱤᱫ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱠᱷᱚᱱ ₹80,00,000 ᱨᱮ ᱯᱷᱞᱟᱴ ᱠᱤᱨᱤᱧ ᱮᱫᱟᱭ ᱟᱨ 20 ᱟᱜᱟᱥᱴ 2026 ᱨᱮ ᱨᱮᱡᱤᱥᱴᱨᱤ ᱮᱫᱟᱭ᱾ ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ₹92,00,000᱾ TDS ᱵᱟᱹᱲᱛᱤ ᱴᱟᱠᱟ ᱨᱮᱭᱟᱜ 1%: ₹92,000; ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ₹79,08,000 ᱧᱟᱢᱟᱭ᱾ Form 141 ᱛᱮ 30 ᱥᱮᱯᱴᱮᱢᱵᱚᱨ 2026 ᱦᱟᱹᱵᱤᱡ ᱡᱚᱢᱟ, Form 132 15 ᱚᱠᱴᱚᱵᱚᱨ 2026 ᱦᱟᱹᱵᱤᱡ᱾ ᱯᱷᱟᱨᱟᱠ ₹12,00,000, ₹8,00,000 ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ: ᱱᱚᱶᱟ 2026-27 ᱨᱮ ᱩᱱᱤᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱠᱟᱱᱟ᱾',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'ᱠᱤᱨᱤᱧ ᱟᱠᱷᱨᱤᱧ',
    'The seller is':
        'ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ',
    'Resident in India':
        'ᱥᱤᱧᱚᱛ ᱨᱮᱭᱟᱜ ᱨᱮᱡᱤᱰᱮᱱᱴ',
    'Non-resident (NRI)':
        'ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'ᱴᱮᱠᱥ ᱞᱮᱠᱷᱟ ᱛᱮ, ᱱᱟᱜᱟᱨᱤᱠᱛᱟ ᱵᱟᱝ᱾ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱠᱷᱟᱱ TDS ᱮᱴᱟᱜ',
    'Price you pay':
        'ᱟᱢ ᱮᱢᱟᱜ ᱫᱟᱢ',
    'All of it: the token, the advances and the rest':
        'ᱡᱚᱛᱚ: ᱴᱳᱠᱮᱱ, ᱞᱟᱦᱟ ᱴᱟᱠᱟ ᱟᱨ ᱵᱟᱠᱤ',
    'Stamp duty value':
        'ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'ᱨᱮᱡᱤᱥᱴᱨᱟᱨ ᱦᱟᱛᱟᱣᱟᱜ ᱥᱚᱨᱠᱟᱨᱤ ᱫᱟᱢ᱾ ᱫᱟᱢ ᱥᱟᱶ ᱥᱚᱢᱟᱱ ᱠᱷᱟᱱ ᱠᱷᱟᱹᱞᱤ ᱵᱟᱹᱜᱤ ᱢᱮ',
    'Date you pay':
        'ᱮᱢ ᱢᱟᱹᱦᱤᱛ',
    'The registration date, or the day you pay most of the price':
        'ᱨᱮᱡᱤᱥᱴᱨᱤ ᱢᱟᱹᱦᱤᱛ, ᱥᱮ ᱡᱟᱦᱟᱸ ᱫᱤᱱ ᱫᱟᱢ ᱨᱮᱭᱟᱜ ᱟᱹᱰᱤ ᱦᱟᱹᱴᱤᱧ ᱮᱢᱟᱢ',
    'The seller has not given me a PAN':
        'ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱤᱧ ᱵᱟᱝ PAN ᱮᱢᱟᱧᱟᱭ',
    'Paid in cash':
        'ᱱᱟᱜᱟᱫ ᱮᱢᱟᱠᱟᱱ',
    'Any part of the price, the token or an advance, in cash':
        'ᱫᱟᱢ, ᱴᱳᱠᱮᱱ ᱥᱮ ᱞᱟᱦᱟ ᱴᱟᱠᱟ ᱨᱮᱭᱟᱜ ᱡᱟᱦᱟᱱ ᱦᱟᱹᱴᱤᱧ, ᱱᱟᱜᱟᱫ ᱛᱮ',
    'Agreement signed before registration':
        'ᱨᱮᱡᱤᱥᱴᱨᱤ ᱞᱟᱦᱟ ᱨᱮ ᱦᱩᱭ ᱟᱠᱟᱱ ᱮᱜᱨᱤᱢᱮᱱᱴ',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'ᱫᱟᱢ ᱛᱷᱤᱠᱟᱹᱣ ᱮᱜᱨᱤᱢᱮᱱᱴ ᱨᱮᱡᱤᱥᱴᱨᱤ ᱠᱷᱚᱱ ᱞᱟᱦᱟ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱥᱩᱦᱤ ᱦᱩᱭ ᱞᱮᱱᱟ',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'ᱫᱟᱢ ᱨᱮᱭᱟᱜ ᱛᱤᱡᱩ ᱦᱟᱹᱴᱤᱧ ᱮᱜᱨᱤᱢᱮᱱᱴ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱥᱮ ᱞᱟᱦᱟ ᱨᱮ ᱮᱠᱟᱩᱱᱴ ᱯᱮᱭᱤ ᱪᱮᱠ, ᱰᱨᱟᱯᱴ ᱥᱮ ᱵᱮᱸᱠ ᱴᱨᱟᱱᱥᱯᱷᱟᱨ ᱛᱮ ᱮᱢ ᱞᱮᱱᱟ',
    'Stamp duty value on the agreement date':
        'ᱮᱜᱨᱤᱢᱮᱱᱴ ᱢᱟᱹᱦᱤᱛ ᱨᱮᱭᱟᱜ ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ',
    'Used instead of the value above when both boxes are ticked':
        'ᱵᱟᱨᱭᱟ ᱵᱟᱠᱥ ᱨᱮ ᱴᱤᱠ ᱠᱷᱟᱱ ᱪᱮᱛᱟᱱ ᱨᱮᱭᱟᱜ ᱫᱟᱢ ᱵᱚᱫᱚᱞ ᱨᱮ ᱱᱚᱶᱟ ᱦᱟᱛᱟᱣᱚᱜᱼᱟ',
    'You and the seller':
        'ᱟᱢ ᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ',
    'I am buying from a relative':
        'ᱤᱧ ᱢᱤᱫ ᱥᱟᱜᱟᱭ ᱦᱚᱲ ᱠᱷᱚᱱ ᱠᱤᱨᱤᱧ ᱠᱟᱱᱟᱹᱧ',
    'Your other taxable income this year':
        'ᱱᱚᱶᱟ ᱥᱮᱨᱢᱟ ᱟᱢᱟᱜ ᱮᱴᱟᱜ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱟᱨᱡᱟᱣ',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ᱾ ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱯᱷᱟᱨᱟᱠ ᱨᱮ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱟᱸᱫᱟᱡ ᱞᱟᱹᱜᱤᱫ ᱜᱮ',
    'A non-resident seller has owned it':
        'ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱴᱷᱮᱱ ᱱᱚᱶᱟ ᱛᱤᱱᱟᱹ ᱚᱠᱛᱚ ᱠᱷᱚᱱ ᱢᱮᱱᱟᱜᱼᱟ',
    'More than 24 months':
        '24 ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ',
    '24 months or less':
        '24 ᱪᱟᱸᱫᱚ ᱥᱮ ᱠᱟᱹᱢ',
    'Your purchase':
        'ᱟᱢᱟᱜ ᱠᱤᱨᱤᱧ',
    'Enter the price you pay to see your checklist.':
        'ᱟᱢᱟᱜ ᱪᱮᱠᱞᱤᱥᱴ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱟᱢ ᱮᱢᱟᱜ ᱫᱟᱢ ᱚᱞ ᱢᱮ᱾',
    'TDS on each payment, with joint buyers or sellers':
        'ᱯᱚᱨᱛᱤ ᱮᱢ ᱨᱮ TDS, ᱥᱟᱡᱷᱟ ᱠᱤᱨᱤᱧ ᱦᱚᱲ ᱥᱮ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱥᱟᱶ',
    'Check the date you pay.':
        'ᱮᱢ ᱢᱟᱹᱦᱤᱛ ᱧᱮᱞ ᱢᱮ᱾',
    'Seller':
        'ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ PAN ᱵᱟᱝ ᱮᱢ ᱟᱠᱟᱫᱟᱭ: ᱱᱤᱭᱚᱢ 217 ᱨᱮᱭᱟᱜ ᱵᱤᱵᱨᱚᱬ ᱵᱟᱝ ᱮᱢ ᱠᱷᱟᱱ ᱵᱟᱹᱲᱛᱤ ᱨᱮᱴ ᱞᱟᱜᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾ ᱚᱞ ᱛᱮ ᱠᱟᱹᱫᱟᱹᱭ ᱢᱮ᱾',
    'Check the seller’s PAN before the first payment.':
        'ᱯᱩᱭᱞᱩ ᱮᱢ ᱞᱟᱦᱟ ᱨᱮ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱨᱮᱭᱟᱜ PAN ᱧᱮᱞ ᱢᱮ᱾',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱨᱮ ᱢᱮᱱᱟᱜᱼᱟ, ᱪᱮᱫᱟᱜ ᱥᱮ ᱚᱱᱟ ᱫᱟᱢ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ᱾',
    'TDS rate':
        'TDS ᱨᱮᱴ',
    'TDS to deduct':
        'ᱠᱟᱴᱟᱣ ᱞᱟᱹᱠᱛᱤ TDS',
    'You pay the seller':
        'ᱟᱢ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱮᱢᱟᱢ',
    'Deposit the TDS by':
        'TDS ᱡᱚᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ',
    'Give the seller Form 132 by':
        'ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱠᱮ Form 132 ᱮᱢ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ',
    'File Form 144 by':
        'Form 144 ᱫᱟᱠᱷᱤᱞ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ',
    'Give the seller Form 131 by':
        'ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱠᱮ Form 131 ᱮᱢ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ',
    'Enter the date you pay to see the deposit dates.':
        'ᱡᱚᱢᱟ ᱢᱟᱹᱦᱤᱛ ᱠᱚ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱮᱢ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'ᱥᱟᱜᱟᱭ ᱦᱚᱲ ᱠᱷᱚᱱ ᱠᱤᱨᱤᱧ: ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱵᱟᱝ (ᱫᱷᱟᱨᱟ 92(3))᱾',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'ᱨᱮᱡᱤᱥᱴᱨᱟᱨ ᱴᱷᱮᱱ ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱠᱩᱞᱤ ᱢᱮ: ᱚᱱᱟ ᱫᱟᱢ ᱠᱷᱚᱱ ᱥᱤᱢᱟ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱪᱮᱛᱟᱱ ᱠᱷᱟᱱ, ᱯᱷᱟᱨᱟᱠ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱠᱟᱱᱟ᱾',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'ᱮᱜᱨᱤᱢᱮᱱᱴ ᱢᱟᱹᱦᱤᱛ ᱨᱮᱭᱟᱜ ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱦᱟᱛᱟᱣ ᱟᱠᱟᱱᱟ: ᱮᱜᱨᱤᱢᱮᱱᱴ ᱞᱟᱦᱟ ᱨᱮ ᱦᱩᱭ ᱞᱮᱱᱟ ᱟᱨ ᱛᱤᱡᱩ ᱴᱟᱠᱟ ᱵᱮᱸᱠ ᱛᱮ ᱮᱢ ᱞᱮᱱᱟ᱾',
    'The stamp duty value is not above the price: no income to declare.':
        'ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱫᱟᱢ ᱠᱷᱚᱱ ᱵᱟᱝ ᱵᱟᱹᱲᱛᱤᱭᱟ: ᱩᱫᱩᱜ ᱞᱟᱹᱠᱛᱤ ᱟᱨᱡᱟᱣ ᱵᱟᱹᱱᱩᱜᱼᱟ᱾',
    'Stamp duty value above the price':
        'ᱫᱟᱢ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ',
    'Limit for the gap':
        'ᱯᱷᱟᱨᱟᱠ ᱨᱮᱭᱟᱜ ᱥᱤᱢᱟ',
    'Income to declare':
        'ᱩᱫᱩᱜ ᱞᱟᱹᱠᱛᱤ ᱟᱨᱡᱟᱣ',
    'Estimated extra tax, with cess':
        'ᱟᱸᱫᱟᱡ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ, ᱥᱮᱥ ᱥᱟᱶ',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱟᱢ ᱚᱞ ᱟᱠᱟᱫ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ ᱠᱷᱚᱱ ᱥᱞᱮᱵ ᱨᱮᱴ ᱨᱮ ᱢᱤᱫ ᱟᱸᱫᱟᱡ ᱠᱟᱱᱟ᱾',
    'Cash limit (section 185)':
        'ᱱᱟᱜᱟᱫ ᱥᱤᱢᱟ (ᱫᱷᱟᱨᱟ 185)',
    'The cash is more than the price: check the figures.':
        'ᱱᱟᱜᱟᱫ ᱫᱟᱢ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ: ᱞᱮᱠᱷᱟ ᱠᱚ ᱧᱮᱞ ᱢᱮ᱾',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'ᱯᱚᱨᱛᱤ ᱮᱢ ᱠᱷᱚᱱ TDS ᱠᱟᱴᱟᱣᱚᱜᱼᱟ᱾ ᱪᱮᱛᱟᱱ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱠᱚ ᱟᱢ ᱚᱞ ᱟᱠᱟᱫ ᱢᱟᱹᱦᱤᱛ ᱨᱮᱭᱟᱜ ᱮᱢ ᱞᱟᱹᱜᱤᱫ; ᱮᱴᱟᱜ ᱪᱟᱸᱫᱚ ᱨᱮ ᱮᱢ ᱟᱠᱟᱱ ᱴᱳᱠᱮᱱ ᱥᱮ ᱠᱤᱥᱛᱤ ᱨᱮᱭᱟᱜ ᱟᱡᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱢᱮᱱᱟᱜᱼᱟ᱾',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱟᱠᱷᱨᱤᱧ ᱞᱟᱦᱟ ᱨᱮ ᱠᱟᱹᱢ ᱠᱟᱴᱟᱣ ᱨᱮᱭᱟᱜ ᱥᱟᱹᱴᱤᱯᱷᱤᱠᱮᱴ (Form 128) ᱦᱟᱛᱟᱣ ᱠᱷᱟᱱ ᱱᱚᱶᱟ TDS ᱠᱟᱹᱢᱚᱜ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'ᱞᱮᱠᱷᱟ ᱠᱚ ᱱᱚᱶᱟ ᱥᱟᱭᱤᱴ ᱨᱮᱭᱟᱜ TDS, ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱟᱨ ᱱᱟᱜᱟᱫ ᱱᱤᱭᱚᱢ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱛᱮ ᱞᱮᱠᱷᱟ ᱟᱠᱟᱱᱟ᱾ ᱱᱚᱣᱟ ᱠᱷᱚᱵᱚᱨ ᱠᱟᱱᱟ, ᱥᱟᱞᱦᱟ ᱵᱟᱝ᱾',
    'Your checklist':
        'ᱟᱢᱟᱜ ᱪᱮᱠᱞᱤᱥᱴ',
    'Download calendar file (.ics)':
        'ᱠᱮᱞᱮᱱᱰᱚᱨ ᱯᱷᱟᱭᱤᱞ (.ics) ᱰᱟᱩᱱᱞᱚᱰ ᱢᱮ',
    'No TDS to deduct':
        'ᱠᱟᱴᱟᱣ ᱞᱟᱹᱠᱛᱤ TDS ᱵᱟᱹᱱᱩᱜᱼᱟ',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'ᱠᱟᱴᱟᱣ ᱞᱟᱹᱠᱛᱤ TDS: $1$2$3, $4 ᱦᱟᱹᱵᱤᱡ ᱡᱚᱢᱟ ᱢᱮ'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ᱠᱟᱴᱟᱣ ᱞᱟᱹᱠᱛᱤ TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'ᱟᱢ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱠᱮ $1 ᱮᱢᱟᱢ᱾'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'ᱟᱢ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱠᱮ $1 ᱮᱢᱟᱢ᱾ ᱟᱨᱦᱚᱸ ᱢᱤᱫ ᱠᱟᱛᱷᱟ ᱨᱮ ᱠᱟᱹᱢᱤ ᱞᱟᱹᱠᱛᱤ: ᱪᱮᱠᱞᱤᱥᱴ ᱧᱮᱞ ᱢᱮ᱾'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'ᱟᱢ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱠᱮ $1 ᱮᱢᱟᱢ᱾ ᱟᱨᱦᱚᱸ ᱵᱟᱨ ᱠᱟᱛᱷᱟ ᱨᱮ ᱠᱟᱹᱢᱤ ᱞᱟᱹᱠᱛᱤ: ᱪᱮᱠᱞᱤᱥᱴ ᱧᱮᱞ ᱢᱮ᱾'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ᱱᱚᱶᱟ ᱪᱮᱠᱞᱤᱥᱴ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱮᱠᱴ, 2025 ᱞᱮᱠᱟᱛᱮ $1 ᱠᱷᱚᱱ ᱮᱢ ᱠᱚ ᱞᱟᱹᱜᱤᱫ ᱠᱟᱱᱟ᱾'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ PAN ᱵᱟᱝ ᱮᱢ ᱟᱠᱟᱫᱟᱭ, ᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ TDS $1 (ᱫᱷᱟᱨᱟ 397(2))᱾ ᱮᱢ ᱞᱟᱦᱟ ᱨᱮ PAN ᱠᱟᱹᱫᱟᱹᱭ ᱢᱮ᱾'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'ᱟᱢ ᱮᱢᱟᱜ ᱴᱟᱠᱟ ᱠᱷᱚᱱ $1 TDS ᱠᱟᱴᱟᱣ ᱢᱮ, ᱴᱳᱠᱮᱱ ᱟᱨ ᱞᱟᱦᱟ ᱴᱟᱠᱟ ᱥᱟᱶ᱾'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS ᱵᱟᱹᱱᱩᱜ: ᱫᱟᱢ ᱟᱨ ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱵᱟᱨᱭᱟ ᱜᱮ $1 ᱠᱷᱚᱱ ᱠᱟᱹᱢ᱾'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS ᱠᱟᱴᱟᱣ ᱢᱮ (ᱡᱚᱛᱚ ᱫᱟᱢ ᱨᱮᱭᱟᱜ $2): ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱠᱟᱱᱟᱭ, ᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ $3 ᱵᱟᱝ, ᱠᱮᱯᱤᱴᱟᱞ ᱜᱮᱱ ᱨᱮᱴ ᱞᱟᱜᱟᱣᱚᱜᱼᱟ᱾'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ᱤ-ᱯᱷᱟᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ ᱨᱮ Form 141 (Schedule E) ᱛᱮ $1 ᱦᱟᱹᱵᱤᱡ TDS ᱡᱚᱢᱟ ᱢᱮ᱾'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ᱤ-ᱯᱷᱟᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ ᱨᱮ Form 141 ᱛᱮ $1 ᱦᱟᱹᱵᱤᱡ TDS ᱡᱚᱢᱟ ᱢᱮ᱾ TAN ᱵᱟᱝ ᱞᱟᱹᱠᱛᱤᱭᱟ᱾'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ᱦᱟᱹᱵᱤᱡ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱠᱮ Form 132 ᱮᱢ ᱢᱮ᱾'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN ᱦᱟᱛᱟᱣ ᱢᱮ, $1 ᱦᱟᱹᱵᱤᱡ TDS ᱡᱚᱢᱟ ᱢᱮ ᱟᱨ $2 ᱦᱟᱹᱵᱤᱡ Form 144 ᱫᱟᱠᱷᱤᱞ ᱢᱮ᱾'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ᱦᱟᱹᱵᱤᱡ ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱠᱮ Form 131 ᱮᱢ ᱢᱮ᱾'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱫᱟᱢ ᱠᱷᱚᱱ $1 ᱵᱟᱹᱲᱛᱤ, $2 ᱥᱤᱢᱟ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ: $4 ᱨᱤᱴᱟᱨᱱ ᱨᱮ $3 ᱮᱴᱟᱜ ᱥᱨᱚᱛ ᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟ ᱩᱫᱩᱜ ᱢᱮ (ᱫᱷᱟᱨᱟ 92(2)(m))᱾'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'ᱟᱠᱷᱨᱤᱧ ᱚᱠᱛᱚ ᱟᱢᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱦᱩᱭᱩᱜᱼᱟ, $1᱾'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ $1: ᱯᱷᱟᱨᱟᱠ ᱮᱴᱟᱜ ᱥᱨᱚᱛ ᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟ ᱩᱫᱩᱜ ᱢᱮ᱾'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'ᱤᱥᱴᱟᱢᱯ ᱰᱤᱩᱴᱤ ᱫᱟᱢ ᱫᱟᱢ ᱠᱷᱚᱱ $1 ᱵᱟᱹᱲᱛᱤ, $2 ᱥᱤᱢᱟ ᱵᱷᱤᱛᱨᱤ: ᱩᱫᱩᱜ ᱞᱟᱹᱠᱛᱤ ᱟᱨᱡᱟᱣ ᱵᱟᱹᱱᱩᱜᱼᱟ᱾'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 ᱱᱟᱜᱟᱫ, $2 ᱠᱷᱚᱱ ᱠᱟᱹᱢ (ᱫᱷᱟᱨᱟ 185)᱾ ᱵᱟᱠᱤ ᱮᱠᱟᱩᱱᱴ ᱯᱮᱭᱤ ᱪᱮᱠ, ᱰᱨᱟᱯᱴ ᱥᱮ ᱵᱮᱸᱠ ᱴᱨᱟᱱᱥᱯᱷᱟᱨ ᱛᱮ ᱮᱢ ᱢᱮ᱾'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 ᱱᱟᱜᱟᱫ ᱵᱟᱝ ᱪᱟᱞᱟᱜᱼᱟ: ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱥᱚᱢᱯᱚᱛᱤ ᱞᱟᱹᱜᱤᱫ $2 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱱᱟᱜᱟᱫ ᱵᱟᱝ ᱦᱟᱛᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ, ᱞᱟᱦᱟ ᱴᱟᱠᱟ ᱦᱚᱸ (ᱫᱷᱟᱨᱟ 185)᱾ ᱮᱠᱟᱩᱱᱴ ᱯᱮᱭᱤ ᱪᱮᱠ, ᱰᱨᱟᱯᱴ ᱥᱮ ᱵᱮᱸᱠ ᱴᱨᱟᱱᱥᱯᱷᱟᱨ ᱛᱮ ᱮᱢ ᱢᱮ᱾'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'ᱮᱠᱟᱩᱱᱴ ᱯᱮᱭᱤ ᱪᱮᱠ, ᱰᱨᱟᱯᱴ ᱥᱮ ᱵᱮᱸᱠ ᱴᱨᱟᱱᱥᱯᱷᱟᱨ ᱛᱮ ᱮᱢ ᱢᱮ: ᱟᱠᱷᱨᱤᱧ ᱦᱚᱲ ᱥᱚᱢᱯᱚᱛᱤ ᱞᱟᱹᱜᱤᱫ $1 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱱᱟᱜᱟᱫ ᱵᱟᱝ ᱦᱟᱛᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ (ᱫᱷᱟᱨᱟ 185)᱾'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
