"""sat page sat/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ᱟᱹᱭᱟᱹᱛ ᱢᱟᱱᱟᱣ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱥᱮᱸᱫᱽᱨᱟ',
    title='ᱟᱫ ᱟᱠᱟᱱ ᱯᱷᱟᱭᱤᱞᱤᱝ ᱨᱮ ᱟᱭ ᱴᱮᱠᱥ ᱯᱷᱤ ᱟᱨ ᱡᱚᱨᱤᱢᱟᱱᱟ: ᱴᱟᱠᱟ ᱟᱨ ᱡᱟᱹᱥᱛᱤ ᱠᱷᱚᱱ ᱡᱟᱹᱥᱛᱤ ᱥᱤᱢᱟ' + " | " + C.SITE_NAME,
    desc='ᱨᱤᱴᱟᱨᱱ, TDS ᱤᱥᱴᱮᱴᱢᱮᱱᱴ, ᱴᱮᱠᱥ ᱚᱰᱤᱴ, SFT ᱥᱮ ᱱᱳᱴᱤᱥ ᱟᱫ ᱮᱱᱟ? ᱟᱭ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, 2025 ᱞᱮᱠᱟᱛᱮ ᱯᱷᱤ ᱥᱮ ᱡᱚᱨᱤᱢᱟᱱᱟ, ᱚᱱᱟᱜ ᱡᱟᱹᱥᱛᱤ ᱥᱤᱢᱟ ᱟᱨ ᱫᱷᱟᱨᱟ᱾',
    blurb='ᱨᱤᱴᱟᱨᱱ, TDS ᱤᱥᱴᱮᱴᱢᱮᱱᱴ, ᱴᱮᱠᱥ ᱚᱰᱤᱴ ᱥᱮ ᱱᱳᱴᱤᱥ ᱟᱫ ᱮᱱᱟ? ᱯᱷᱤ ᱥᱮ ᱡᱚᱨᱤᱢᱟᱱᱟ, ᱟᱨ ᱱᱚᱣᱟ ᱡᱟᱹᱥᱛᱤ ᱠᱷᱚᱱ ᱡᱟᱹᱥᱛᱤ ᱛᱤᱱᱟᱹᱜ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
    h1='ᱟᱹᱭᱟᱹᱛ ᱢᱟᱱᱟᱣ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱥᱮᱸᱫᱽᱨᱟ',
    lede='ᱪᱮᱫ ᱟᱫ ᱮᱱᱟ ᱟᱨ ᱛᱤᱱᱟᱹᱜ ᱰᱷᱮᱨ ᱮᱱᱟ ᱵᱟᱪᱷᱟᱣ ᱢᱮ᱾ ᱱᱚᱣᱟ ᱯᱷᱤ ᱥᱮ ᱡᱚᱨᱤᱢᱟᱱᱟ, ᱴᱟᱠᱟ, ᱡᱟᱹᱥᱛᱤ ᱥᱤᱢᱟ ᱟᱨ ᱫᱷᱟᱨᱟ ᱧᱮᱞᱚᱜᱼᱟ᱾ ᱡᱟᱦᱟᱸ ᱨᱮ ᱮᱴᱟᱜ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱯᱩᱨᱟᱹ ᱦᱤᱥᱟᱹᱵ ᱮ ᱠᱚᱨᱟ, ᱚᱱᱰᱮ ᱚᱱᱟᱜ ᱞᱤᱝᱠ ᱧᱟᱢᱚᱜᱼᱟ᱾',
    small='ᱴᱮᱠᱥ ᱚᱰᱤᱴ ᱟᱨ ᱫᱷᱟᱨᱟ 172 ᱨᱤᱯᱚᱴ ᱨᱮᱭᱟᱜ ᱯᱷᱤ ᱨᱮ 30 ᱫᱤᱱ ᱦᱟᱹᱵᱤᱡ ᱰᱷᱮᱨ ᱫᱚ “ᱢᱤᱫ ᱪᱟᱸᱫᱚ ᱦᱟᱹᱵᱤᱡ” ᱞᱮᱠᱟ ᱦᱟᱛᱟᱣ ᱟᱠᱟᱱᱟ᱾ ᱱᱚᱣᱟ ᱟᱹᱭᱤᱱ ᱨᱮᱭᱟᱜ ᱴᱟᱠᱟ ᱩᱫᱩᱜᱟ; ᱛᱤᱱᱟᱹᱜ ᱜᱟᱱ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱨᱮ ᱚᱯᱷᱤᱥᱟᱨ ᱠᱚᱢ ᱮ ᱞᱟᱜᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ, ᱥᱮ ᱴᱷᱤᱠ ᱠᱟᱨᱚᱬ ᱢᱮᱱᱟᱜ ᱠᱷᱟᱱ ᱪᱮᱫ ᱦᱚᱸ ᱵᱟᱝ᱾ ' + SHORT,
    secs=[
        ('ᱯᱷᱤ ᱟᱨ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱢᱤᱫ ᱧᱮᱞ ᱨᱮ', [
            'ᱰᱷᱮᱨ ᱨᱤᱴᱟᱨᱱ: ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ₹5,00,000 ᱦᱟᱹᱵᱤᱡ ᱠᱷᱟᱱ ᱯᱷᱤ ₹1,000, ᱵᱟᱝᱠᱷᱟᱱ ₹5,000 (ᱫᱷᱟᱨᱟ 428(a), ᱢᱟᱨᱮ 234F); ᱞᱟᱹᱭ ᱪᱟᱸᱫᱚ ᱛᱟᱭᱚᱢ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱦᱚᱸ ᱚᱱᱟ ᱜᱮ ᱯᱷᱤ (ᱫᱷᱟᱨᱟ 428(b))᱾ ᱰᱷᱮᱨ TDS ᱥᱮ TCS ᱤᱥᱴᱮᱴᱢᱮᱱᱴ: ᱫᱤᱱ ᱯᱤᱪᱷᱤ ₹200, ᱤᱥᱴᱮᱴᱢᱮᱱᱴ ᱨᱮᱭᱟᱜ TDS ᱦᱟᱹᱵᱤᱡ (ᱫᱷᱟᱨᱟ 427(1), ᱢᱟᱨᱮ 234E); ᱢᱤᱫ ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱰᱷᱮᱨ ᱠᱷᱟᱱ ₹10,000 ᱠᱷᱚᱱ ₹1,00,000 ᱦᱟᱹᱵᱤᱡ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱦᱚᱸ (ᱫᱷᱟᱨᱟ 461)᱾',
            'ᱴᱮᱠᱥ ᱚᱰᱤᱴ ᱨᱤᱯᱚᱴ: ᱢᱤᱫ ᱪᱟᱸᱫᱚ ᱦᱟᱹᱵᱤᱡ ᱰᱷᱮᱨ ᱨᱮ ₹75,000, ᱛᱟᱭᱚᱢ ₹1,50,000 (ᱫᱷᱟᱨᱟ 428(c), ᱢᱟᱨᱮ 271B)᱾ ᱫᱷᱟᱨᱟ 172 ᱨᱤᱯᱚᱴ: ₹50,000 ᱟᱨ ₹1,00,000 (ᱫᱷᱟᱨᱟ 428(d))᱾ SFT: ᱫᱤᱱ ᱯᱤᱪᱷᱤ ₹200, ᱡᱟᱹᱥᱛᱤ ₹1,00,000 (ᱫᱷᱟᱨᱟ 427(3)); ᱱᱳᱴᱤᱥ ᱛᱟᱭᱚᱢ ᱦᱚᱸ ᱵᱟᱝ ᱚᱞ ᱠᱷᱟᱱ ᱫᱤᱱ ᱯᱤᱪᱷᱤ ₹1,000, ᱡᱟᱹᱥᱛᱤ ₹1,00,000 (ᱫᱷᱟᱨᱟ 454)᱾',
            'ᱟᱫᱷᱟᱨ-PAN ᱰᱷᱮᱨ ᱛᱮ ᱡᱚᱲᱟᱣ: ₹1,000 (ᱫᱷᱟᱨᱟ 430, ᱱᱤᱭᱚᱢ 158(10))᱾ ᱦᱤᱥᱟᱹᱵ ᱠᱷᱟᱛᱟ ᱵᱟᱝ ᱫᱚᱦᱚ: ₹25,000 (ᱫᱷᱟᱨᱟ 441)᱾ ᱫᱷᱟᱨᱟ 268(1) ᱱᱳᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱛᱮᱞᱟ ᱵᱟᱝ ᱮᱢ: ᱡᱚᱛᱚ ᱵᱷᱩᱞ ᱨᱮ ₹10,000 (ᱫᱷᱟᱨᱟ 465(1)(d))᱾ TDS ᱵᱟᱝ ᱠᱟᱴᱟᱣ: ᱚᱱᱟ ᱴᱮᱠᱥ ᱥᱟᱢᱟᱝ (ᱫᱷᱟᱨᱟ 448)᱾ ᱥᱤᱢᱟ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱱᱚᱜᱚᱫ ᱠᱟᱹᱢᱤ: ᱚᱱᱟ ᱴᱟᱠᱟ ᱥᱟᱢᱟᱝ (ᱫᱷᱟᱨᱟ 450, 451, 453)᱾ ᱠᱚᱢ ᱟᱨᱡᱟᱣ ᱩᱫᱩᱜ: ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ 50%, ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ ᱨᱮ 200% (ᱫᱷᱟᱨᱟ 439)᱾',
        ]),
        ('ᱯᱷᱤ ᱥᱮ ᱡᱚᱨᱤᱢᱟᱱᱟ?', [
            'ᱯᱷᱤ (ᱫᱷᱟᱨᱟ 427 ᱠᱷᱚᱱ 430) ᱰᱷᱮᱨ ᱦᱩᱭ ᱥᱟᱶ ᱜᱮ ᱟᱹᱭᱤᱱ ᱛᱮ ᱞᱟᱜᱟᱜᱼᱟ, ᱚᱞ ᱞᱟᱦᱟ ᱜᱮ ᱮᱢ ᱞᱟᱹᱠᱛᱤᱭᱟ᱾ ᱫᱷᱟᱨᱟ 470 ᱨᱮᱭᱟᱜ ᱴᱷᱤᱠ ᱠᱟᱨᱚᱬ ᱪᱷᱟᱲ ᱫᱚ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱞᱟᱹᱜᱤᱫ, ᱯᱷᱤ ᱞᱟᱹᱜᱤᱫ ᱫᱚ ᱵᱟᱝ, ᱟᱹᱭᱤᱱ ᱯᱟᱲᱦᱟᱣ ᱛᱮ ᱟᱞᱮ ᱱᱚᱶᱟ ᱵᱩᱡᱷᱟᱹᱣ ᱮᱫᱟ᱾ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱥᱩᱱᱟᱣᱤ ᱛᱟᱭᱚᱢ ᱦᱩᱠᱩᱢ ᱛᱮ ᱞᱟᱜᱟᱣᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 471)᱾ ᱯᱩᱭᱥᱟᱹ ᱟᱹᱭᱤᱱ, 2026 ᱴᱮᱠᱥ ᱚᱰᱤᱴ, ᱫᱷᱟᱨᱟ 172 ᱨᱤᱯᱚᱴ ᱟᱨ ᱰᱷᱮᱨ SFT ᱨᱮᱭᱟᱜ ᱢᱟᱨᱮ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27 ᱠᱷᱚᱱ ᱛᱷᱤᱨ ᱯᱷᱤ ᱮ ᱵᱮᱱᱟᱣ ᱠᱮᱫᱟ᱾',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'ᱪᱮᱫ ᱦᱩᱭ ᱮᱱᱟ',
    'What did you miss?':
        'ᱪᱮᱫ ᱟᱫ ᱮᱱᱟ?',
    'Income tax return filed after the due date':
        'ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱛᱟᱭᱚᱢ ᱟᱭ ᱴᱮᱠᱥ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱮᱱᱟ',
    'Revised return filed more than nine months after the tax year':
        'ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱛᱟᱭᱚᱢ ᱞᱟᱹᱭ ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱛᱟᱭᱚᱢ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ',
    'TDS or TCS statement filed late':
        'TDS ᱥᱮ TCS ᱤᱥᱴᱮᱴᱢᱮᱱᱴ ᱰᱷᱮᱨ ᱛᱮ ᱚᱞ ᱮᱱᱟ',
    'TDS not deducted or not paid':
        'TDS ᱵᱟᱝ ᱠᱟᱴᱟᱣ ᱮᱱᱟ ᱥᱮ ᱵᱟᱝ ᱡᱚᱢᱟ ᱮᱱᱟ',
    'Tax audit report late or not filed':
        'ᱴᱮᱠᱥ ᱚᱰᱤᱴ ᱨᱤᱯᱚᱴ ᱰᱷᱮᱨ ᱥᱮ ᱵᱟᱝ ᱚᱞ ᱮᱱᱟ',
    'Section 172 accountant’s report late (transfer pricing)':
        'ᱫᱷᱟᱨᱟ 172 ᱮᱠᱟᱣᱩᱱᱴᱮᱱᱴ ᱨᱤᱯᱚᱴ ᱰᱷᱮᱨ (ᱴᱨᱟᱱᱥᱯᱷᱟᱨ ᱯᱨᱟᱭᱥᱤᱝ)',
    'Statement of financial transactions (SFT) filed late':
        'ᱯᱩᱭᱥᱟᱹ ᱠᱟᱹᱢᱤ ᱨᱮᱭᱟᱜ ᱤᱥᱴᱮᱴᱢᱮᱱᱴ (SFT) ᱰᱷᱮᱨ ᱛᱮ ᱚᱞ ᱮᱱᱟ',
    'SFT still not filed after a notice':
        'ᱱᱳᱴᱤᱥ ᱛᱟᱭᱚᱢ ᱦᱚᱸ SFT ᱵᱟᱝ ᱚᱞ ᱮᱱᱟ',
    'Aadhaar not linked to PAN in time':
        'ᱟᱫᱷᱟᱨ ᱚᱠᱛᱚ ᱨᱮ PAN ᱥᱟᱶ ᱵᱟᱝ ᱡᱚᱲᱟᱣ ᱮᱱᱟ',
    'Books of account not kept':
        'ᱦᱤᱥᱟᱹᱵ ᱠᱷᱟᱛᱟ ᱵᱟᱝ ᱫᱚᱦᱚ ᱮᱱᱟ',
    'Notice under section 268(1) not answered':
        'ᱫᱷᱟᱨᱟ 268(1) ᱱᱳᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱛᱮᱞᱟ ᱵᱟᱝ ᱮᱢ ᱮᱱᱟ',
    'Cash loan, receipt or repayment over the limit':
        'ᱥᱤᱢᱟ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱱᱚᱜᱚᱫ ᱫᱮᱱᱟ, ᱧᱟᱢ ᱥᱮ ᱨᱩᱣᱟᱹᱲ ᱮᱢ',
    'Income under-reported in the return':
        'ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱠᱚᱢ ᱟᱨᱡᱟᱣ ᱩᱫᱩᱜ ᱮᱱᱟ',
    'Days late':
        'ᱰᱷᱮᱨ ᱫᱤᱱ',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ᱴᱮᱠᱥ ᱚᱰᱤᱴ ᱨᱤᱯᱚᱴ, ᱫᱷᱟᱨᱟ 172 ᱨᱤᱯᱚᱴ ᱟᱨ SFT ᱞᱟᱹᱜᱤᱫ: ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ (ᱥᱮ ᱱᱳᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱢᱩᱪᱟᱹᱫ ᱠᱷᱚᱱ) ᱚᱞ ᱫᱤᱱ ᱦᱟᱹᱵᱤᱡ ᱫᱤᱱ',
    'Amount involved':
        'ᱥᱟᱹᱜᱟᱹᱭ ᱴᱟᱠᱟ',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'ᱰᱷᱮᱨ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱞᱟᱹᱜᱤᱫ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ; TDS ᱞᱟᱹᱜᱤᱫ ᱵᱟᱝ ᱠᱟᱴᱟᱣ ᱥᱮ ᱵᱟᱝ ᱡᱚᱢᱟ ᱴᱮᱠᱥ; ᱱᱚᱜᱚᱫ ᱫᱮᱱᱟ, ᱧᱟᱢ ᱥᱮ ᱨᱩᱣᱟᱹᱲ ᱮᱢ ᱞᱟᱹᱜᱤᱫ ᱱᱚᱜᱚᱫ ᱴᱟᱠᱟ',
    'Fee or penalty':
        'ᱯᱷᱤ ᱥᱮ ᱡᱚᱨᱤᱢᱟᱱᱟ',
    'Pick what you missed.':
        'ᱪᱮᱫ ᱟᱫ ᱮᱱᱟ ᱵᱟᱪᱷᱟᱣ ᱢᱮ᱾',
    'Days and amounts can’t be below zero.':
        'ᱫᱤᱱ ᱟᱨ ᱴᱟᱠᱟ ᱥᱩᱱᱩᱢ ᱠᱷᱚᱱ ᱠᱚᱢ ᱵᱟᱝ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
    'Enter the number of days late.':
        'ᱰᱷᱮᱨ ᱫᱤᱱ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱷᱟ ᱚᱞ ᱢᱮ᱾',
    'Enter your total income for the year.':
        'ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱚᱞ ᱢᱮ᱾',
    'Enter the tax not deducted or not paid.':
        'ᱵᱟᱝ ᱠᱟᱴᱟᱣ ᱥᱮ ᱵᱟᱝ ᱡᱚᱢᱟ ᱴᱮᱠᱥ ᱚᱞ ᱢᱮ᱾',
    'Enter the cash amount.':
        'ᱱᱚᱜᱚᱫ ᱴᱟᱠᱟ ᱚᱞ ᱢᱮ᱾',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'ᱢᱤᱫ ᱪᱟᱸᱫᱚ ᱥᱟᱢᱟᱝ: ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ 30 ᱫᱤᱱ ᱦᱟᱹᱵᱤᱡ ᱢᱤᱫ ᱪᱟᱸᱫᱚ ᱞᱮᱠᱟ ᱦᱟᱛᱟᱣᱟ᱾ 28 ᱠᱷᱚᱱ 31 ᱫᱤᱱ ᱰᱷᱮᱨ ᱪᱟᱸᱫᱚ ᱞᱮᱠᱟᱛᱮ ᱡᱟᱦᱟᱸ ᱯᱟᱦᱴᱟ ᱦᱚᱸ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
    'Fixed amount':
        'ᱛᱷᱤᱨ ᱴᱟᱠᱟ',
    'The TDS or TCS in the statement':
        'ᱤᱥᱴᱮᱴᱢᱮᱱᱴ ᱨᱮᱭᱟᱜ TDS ᱥᱮ TCS',
    'The tax not deducted or not paid':
        'ᱵᱟᱝ ᱠᱟᱴᱟᱣ ᱥᱮ ᱵᱟᱝ ᱡᱚᱢᱟ ᱴᱮᱠᱥ',
    'Fixed amount for each default':
        'ᱡᱚᱛᱚ ᱵᱷᱩᱞ ᱨᱮ ᱛᱷᱤᱨ ᱴᱟᱠᱟ',
    'The amount in cash':
        'ᱱᱚᱜᱚᱫ ᱴᱟᱠᱟ',
    'Set by the tax on the under-reported income':
        'ᱠᱚᱢ ᱩᱫᱩᱜ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱞᱮᱠᱟᱛᱮ',
    'Equal to the tax not deducted or not paid':
        'ᱵᱟᱝ ᱠᱟᱴᱟᱣ ᱥᱮ ᱵᱟᱝ ᱡᱚᱢᱟ ᱴᱮᱠᱥ ᱥᱟᱢᱟᱝ',
    'Equal to the amount taken, received or repaid in cash':
        'ᱱᱚᱜᱚᱫ ᱛᱮ ᱤᱫᱤ, ᱧᱟᱢ ᱥᱮ ᱨᱩᱣᱟᱹᱲ ᱮᱢ ᱴᱟᱠᱟ ᱥᱟᱢᱟᱝ',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'ᱟᱢ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱞᱟᱹᱠᱛᱤ ᱜᱮ ᱵᱟᱝ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ ᱯᱷᱤ ᱵᱟᱹᱱᱩᱜᱼᱟ᱾ ᱵᱟᱹᱠᱤ ᱴᱮᱠᱥ ᱨᱮ ᱪᱟᱸᱫᱚ ᱯᱤᱪᱷᱤ 1% ᱥᱩᱫ ᱮᱴᱟᱜ (ᱫᱷᱟᱨᱟ 423)᱾',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱪᱟᱵᱟ ᱛᱟᱭᱚᱢ ᱞᱟᱹᱭ ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱛᱟᱭᱚᱢ ᱚᱞ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱞᱟᱜᱟᱜᱼᱟ᱾ ᱫᱷᱟᱨᱟ 263(5) ᱜᱮᱞᱵᱟᱨ ᱪᱟᱸᱫᱚ ᱦᱟᱹᱵᱤᱡ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱮ ᱦᱩᱠᱩᱢᱟ᱾',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'ᱵᱟᱝ ᱠᱟᱴᱟᱣ ᱥᱮ ᱰᱷᱮᱨ ᱛᱮ ᱡᱚᱢᱟ TDS ᱨᱮ ᱥᱩᱫ ᱦᱚᱸ ᱞᱟᱜᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 398(3))᱾',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'ᱯᱩᱭᱥᱟᱹ ᱟᱹᱭᱤᱱ, 2026 ᱱᱚᱣᱟ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27 ᱠᱷᱚᱱ ᱛᱷᱤᱨ ᱯᱷᱤ ᱮ ᱵᱮᱱᱟᱣ ᱠᱮᱫᱟ᱾',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'ᱫᱷᱟᱨᱟ 508(7) ᱱᱳᱴᱤᱥ ᱛᱟᱭᱚᱢ ᱦᱚᱸ ᱵᱟᱝ ᱚᱞ ᱠᱷᱟᱱ ᱫᱷᱟᱨᱟ 454 ᱡᱚᱨᱤᱢᱟᱱᱟ ᱦᱚᱸ ᱞᱟᱜᱟᱜ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ: ᱚᱱᱟ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱚᱱᱟ ᱵᱟᱪᱷᱟᱣ ᱵᱟᱪᱷᱟᱣ ᱢᱮ᱾',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'ᱟᱭ ᱴᱮᱠᱥ ᱱᱤᱭᱚᱢ, 2026 ᱨᱮᱭᱟᱜ ᱱᱤᱭᱚᱢ 158(10) ᱱᱚᱣᱟ ᱯᱷᱤ ᱛᱷᱤᱨ ᱮᱫᱟ᱾ ᱯᱷᱤ ᱮᱢ ᱛᱟᱭᱚᱢ ᱟᱫᱷᱟᱨ ᱡᱚᱲᱟᱣ ᱦᱟᱹᱵᱤᱡ ᱟᱢᱟᱜ PAN ᱵᱟᱝ ᱠᱟᱹᱢᱤᱭᱟ (ᱱᱤᱭᱚᱢ 162)᱾',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'ᱰᱷᱮᱨ ᱦᱩᱭ ᱮᱱ ᱠᱷᱟᱱ ᱦᱚᱸ ᱱᱳᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱛᱮᱞᱟ ᱮᱢ ᱢᱮ, ᱟᱨ ᱛᱮᱞᱟ ᱨᱮᱭᱟᱜ ᱥᱟᱵᱩᱫ ᱫᱚᱦᱚ ᱢᱮ᱾',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'ᱱᱚᱜᱚᱫ ᱥᱤᱢᱟ ᱞᱟᱜᱟᱜᱼᱟ ᱥᱮ ᱵᱟᱝ, ᱱᱚᱣᱟ ᱴᱟᱠᱟ, ᱦᱚᱲ ᱟᱨ ᱴᱟᱠᱟ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱟ ᱨᱮ ᱟᱹᱰᱟᱹᱨ ᱢᱮᱱᱟᱜᱼᱟ: ᱞᱟᱦᱟ ᱪᱟᱞᱟᱜ ᱞᱟᱦᱟ ᱧᱮᱞ ᱢᱮ᱾',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'ᱴᱮᱠᱥ, ᱥᱩᱫ ᱟᱨ ᱵᱟᱹᱲᱛᱤ ᱟᱭ ᱴᱮᱠᱥ ᱮᱢ ᱛᱟᱭᱚᱢ ᱟᱯᱤᱞ ᱵᱟᱝ ᱠᱷᱟᱱ ᱢᱟᱯᱷ ᱦᱚᱨ ᱡᱷᱤᱡ ᱢᱮᱱᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 440)᱾',
    'Fee':
        'ᱯᱷᱤ',
    'Penalty':
        'ᱡᱚᱨᱤᱢᱟᱱᱟ',
    'Penalty that can be imposed':
        'ᱞᱟᱜᱟᱣ ᱫᱟᱲᱮᱭᱟᱜ ᱡᱚᱨᱤᱢᱟᱱᱟ',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'ᱞᱟᱛᱟᱨ ᱞᱤᱝᱠ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱯᱩᱨᱟᱹ ᱦᱤᱥᱟᱹᱵ ᱮ ᱠᱚᱨᱟ, ᱡᱟᱦᱟᱸ ᱨᱮ ᱞᱟᱜᱟᱜᱼᱟ ᱚᱱᱰᱮ ᱥᱩᱫ ᱥᱟᱶ᱾',
    'A fee is due by law once you are late, and is paid before you file.':
        'ᱰᱷᱮᱨ ᱦᱩᱭ ᱥᱟᱶ ᱜᱮ ᱯᱷᱤ ᱟᱹᱭᱤᱱ ᱛᱮ ᱞᱟᱜᱟᱜᱼᱟ, ᱚᱞ ᱞᱟᱦᱟ ᱜᱮ ᱮᱢ ᱞᱟᱹᱠᱛᱤᱭᱟ᱾',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'ᱡᱚᱨᱤᱢᱟᱱᱟ ᱥᱩᱱᱟᱣᱤ ᱛᱟᱭᱚᱢ ᱦᱩᱠᱩᱢ ᱛᱮ ᱞᱟᱜᱟᱣᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 471)᱾ ᱴᱷᱤᱠ ᱠᱟᱨᱚᱬ ᱩᱫᱩᱜ ᱠᱷᱟᱱ ᱵᱟᱝ ᱞᱟᱜᱟᱣᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 470)᱾',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'ᱡᱚᱨᱤᱢᱟᱱᱟ ᱥᱩᱱᱟᱣᱤ ᱛᱟᱭᱚᱢ ᱦᱩᱠᱩᱢ ᱛᱮ ᱞᱟᱜᱟᱣᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 471)᱾ ᱫᱷᱟᱨᱟ 470 ᱨᱮᱭᱟᱜ ᱴᱷᱤᱠ ᱠᱟᱨᱚᱬ ᱪᱷᱟᱲ ᱱᱚᱣᱟ ᱨᱮ ᱵᱟᱝ ᱞᱟᱜᱟᱜᱼᱟ᱾',
    'Section (Income-tax Act, 2025)':
        'ᱫᱷᱟᱨᱟ (ᱟᱭ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, 2025)',
    'Old section (1961 Act)':
        'ᱢᱟᱨᱮ ᱫᱷᱟᱨᱟ (1961 ᱟᱹᱭᱤᱱ)',
    'Rule':
        'ᱱᱤᱭᱚᱢ',
    'Most it can be':
        'ᱡᱟᱹᱥᱛᱤ ᱠᱷᱚᱱ ᱡᱟᱹᱥᱛᱤ',
    'Total income':
        'ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ',
    'Amount':
        'ᱴᱟᱠᱟ',
    'Worked out on another calculator':
        'ᱦᱤᱥᱟᱹᱵ ᱮᱴᱟᱜ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱨᱮ',
    'Work out the full sum:':
        'ᱯᱩᱨᱟᱹ ᱦᱤᱥᱟᱹᱵ ᱢᱮ:',
    'Late filing fee and interest calculator':
        'ᱰᱷᱮᱨ ᱨᱤᱴᱟᱨᱱ ᱯᱷᱤ ᱟᱨ ᱥᱩᱫ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    'Revised return checker':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱧᱮᱞ',
    'TDS late interest and fee calculator':
        'TDS ᱰᱷᱮᱨ ᱥᱩᱫ ᱟᱨ ᱯᱷᱤ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    'Tax audit checker':
        'ᱴᱮᱠᱥ ᱚᱰᱤᱴ ᱧᱮᱞ',
    'Books of account checker':
        'ᱦᱤᱥᱟᱹᱵ ᱠᱷᱟᱛᱟ ᱧᱮᱞ',
    'Cash rules checker':
        'ᱱᱚᱜᱚᱫ ᱱᱤᱭᱚᱢ ᱧᱮᱞ',
    'Penalty and waiver calculator':
        'ᱡᱚᱨᱤᱢᱟᱱᱟ ᱟᱨ ᱢᱟᱯᱷ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    'Item':
        'ᱡᱤᱱᱤᱥ',
    'Value':
        'ᱜᱚᱱᱚᱝ',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ $2 ᱦᱟᱹᱵᱤᱡ ᱠᱷᱟᱱ $1, ᱵᱟᱝᱠᱷᱟᱱ $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'ᱤᱥᱴᱮᱴᱢᱮᱱᱴ ᱰᱷᱮᱨ ᱨᱮᱭᱟᱜ ᱫᱤᱱ ᱯᱤᱪᱷᱤ $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'ᱢᱤᱫ ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱰᱷᱮᱨ ᱥᱮ ᱵᱟᱝ ᱚᱞ ᱠᱷᱟᱱ $1 ᱠᱷᱚᱱ $2 ᱦᱟᱹᱵᱤᱡ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱦᱚᱸ ᱞᱟᱜᱟᱜ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 461)᱾'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'ᱢᱤᱫ ᱪᱟᱸᱫᱚ ᱦᱟᱹᱵᱤᱡ ᱰᱷᱮᱨ ᱨᱮ $1, ᱛᱟᱭᱚᱢ $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'ᱱᱳᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱢᱩᱪᱟᱹᱫ ᱛᱟᱭᱚᱢ ᱫᱤᱱ ᱯᱤᱪᱷᱤ $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'ᱛᱷᱤᱨ $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'ᱡᱚᱛᱚ ᱵᱷᱩᱞ ᱨᱮ $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'ᱠᱚᱢ ᱩᱫᱩᱜ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ $1, ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ ᱠᱷᱟᱱ $2'),
    ('^(\\d+) days?$',
     '$1 ᱫᱤᱱ'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
