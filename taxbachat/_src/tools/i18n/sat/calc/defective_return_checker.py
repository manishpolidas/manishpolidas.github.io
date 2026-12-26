"""sat page sat/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ᱵᱷᱩᱞ ᱢᱮᱱᱟᱜ ᱨᱤᱴᱟᱨᱱ (defective return) ᱧᱮᱞ',
    title='ᱵᱷᱩᱞ ᱢᱮᱱᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱧᱮᱞ: ᱫᱷᱟᱨᱟ 263(7) ᱟᱨ ᱱᱤᱭᱚᱢ 166, ᱪᱮᱫ ᱞᱮᱠᱟ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱦᱩᱭᱩᱜ' + " | " + C.SITE_NAME,
    desc='ᱱᱤᱭᱚᱢ 166 ᱨᱮᱭᱟᱜ ᱯᱩᱱ ᱵᱷᱩᱞ ᱛᱮ ᱡᱟᱦᱟᱸᱭ ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱞᱟᱹᱜᱩᱜᱼᱟ, ᱪᱮᱫ ᱞᱮᱠᱟ ᱥᱩᱫᱷᱨᱟᱹᱣ, ᱱᱚᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱛᱮᱞᱟ ᱞᱟᱹᱜᱤᱫ 15 ᱫᱤᱱ ᱟᱨ ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱢᱮᱱᱮᱛ᱾',
    blurb='ᱵᱷᱩᱞ ᱢᱮᱱᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ ᱧᱟᱢ ᱟᱠᱟᱫᱟ? ᱯᱩᱱ ᱥᱚᱨᱛᱚ ᱛᱮ ᱡᱟᱦᱟᱸ ᱞᱟᱹᱜᱩᱜᱼᱟ, ᱪᱮᱫ ᱞᱮᱠᱟ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱟᱨ ᱡᱟᱦᱟᱸ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱵᱤᱪ ᱧᱮᱞ ᱢᱮ᱾',
    h1='ᱵᱷᱩᱞ ᱢᱮᱱᱟᱜ ᱨᱤᱴᱟᱨᱱ (defective return) ᱧᱮᱞ',
    lede='ᱟᱢᱟᱜ ᱤᱱᱠᱟᱢ ᱴᱮᱠᱥ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱵᱷᱩᱞ ᱢᱮᱱᱟᱜᱼᱟ ᱢᱮᱱᱛᱮ ᱱᱚᱴᱤᱥ ᱦᱮᱡ ᱟᱠᱟᱱᱟ, ᱥᱮ ᱚᱱᱟ ᱠᱷᱚᱱ ᱵᱟᱧᱪᱟᱣ ᱥᱟᱱᱟᱢ ᱠᱟᱱᱟ? ᱛᱤᱱᱟᱹᱜ ᱠᱩᱠᱞᱤ ᱨᱮᱭᱟᱜ ᱛᱮᱞᱟ ᱮᱢ ᱢᱮ᱾ ᱱᱤᱭᱚᱢ 166 ᱨᱮᱭᱟᱜ ᱡᱟᱦᱟᱸ ᱥᱚᱨᱛᱚ ᱞᱟᱹᱜᱩᱜᱼᱟ, ᱪᱮᱫ ᱞᱮᱠᱟ ᱥᱩᱫᱷᱨᱟᱹᱣ, ᱱᱚᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱛᱮᱞᱟ ᱮᱢ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ, ᱟᱨ ᱵᱟᱝ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱠᱷᱟᱱ ᱪᱮᱫ ᱦᱩᱭᱩᱜᱼᱟ, ᱧᱮᱞᱚᱜᱼᱟ᱾',
    small='ᱯᱮᱞᱮᱫᱽᱨᱚᱭ ᱫᱤᱱ ᱱᱚᱴᱤᱥ ᱢᱟᱹᱦᱤᱛ ᱛᱟᱭᱚᱢ ᱫᱤᱱ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ, ᱟᱨ ᱪᱷᱩᱴᱤ ᱫᱤᱱ ᱨᱮ ᱯᱟᱲᱟᱣ ᱢᱩᱪᱟᱹᱫ ᱫᱤᱱ ᱵᱟᱝ ᱥᱮᱞᱮᱫᱚᱜᱼᱟ᱾ ᱟᱢᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱱᱚᱴᱤᱥ ᱜᱮ ᱴᱷᱤᱠᱼᱟᱭ᱾ ᱱᱚᱣᱟ ᱫᱚ ᱦᱚᱨ ᱩᱫᱩᱜ, ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱥᱤᱫᱽᱫᱷᱟᱱᱛ ᱵᱟᱝ᱾ ' + SHORT,
    secs=[
        ('ᱱᱤᱭᱚᱢ 166 ᱨᱮᱭᱟᱜ ᱯᱩᱱ ᱥᱚᱨᱛᱚ', [
            'ᱤᱱᱠᱟᱢ ᱴᱮᱠᱥ ᱱᱤᱭᱚᱢ, 2026 ᱨᱮᱭᱟᱜ ᱱᱤᱭᱚᱢ 166(1) ᱞᱮᱠᱟᱛᱮ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱵᱷᱩᱞ ᱢᱮᱱᱟᱜᱼᱟ ᱡᱚᱠᱷᱚᱱ: (a) ᱟᱢ ᱞᱟᱹᱜᱤᱫ ᱞᱟᱹᱜᱩ ᱡᱟᱦᱟᱱ ᱦᱟᱹᱴᱤᱧ, ᱥᱤᱰᱭᱩᱞ ᱥᱮ ᱠᱚᱞᱟᱢ ᱯᱷᱟᱸᱠᱟ ᱛᱟᱦᱮᱱᱟ, ᱡᱚᱛᱚ ᱦᱮᱰ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ, ᱡᱚᱛᱚ ᱜᱽᱨᱚᱥ ᱟᱨᱡᱟᱣ ᱟᱨ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱥᱟᱶ; (b) ᱦᱤᱥᱟᱹᱵ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱚᱰᱤᱴ ᱞᱟᱹᱠᱛᱤᱭᱟ (ᱫᱷᱟᱨᱟ 63, ᱢᱟᱨᱮ 44AB) ᱢᱮᱱᱠᱷᱟᱱ ᱚᱰᱤᱴ ᱨᱤᱯᱚᱨᱴ ᱨᱤᱴᱟᱨᱱ ᱞᱟᱦᱟ ᱵᱟᱝ ᱮᱢᱟᱠᱟᱱᱟ; (c) ᱟᱯᱰᱮᱴ ᱨᱤᱴᱟᱨᱱ ᱨᱮ (ᱫᱷᱟᱨᱟ 263(6)) ᱫᱷᱟᱨᱟ 267 ᱞᱟᱛᱟᱨ ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱵᱤᱵᱨᱚᱬ ᱵᱟᱹᱱᱩᱜᱼᱟ; (d) ᱢᱟᱲᱟᱝ ᱥᱮᱨᱢᱟ ᱠᱷᱚᱱ ᱟᱹᱜᱩ MAT ᱥᱮ AMT ᱠᱨᱮᱰᱤᱴ ᱟᱢᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱢᱟᱲᱟᱝ ᱟᱹᱜᱩ ᱟᱨ ᱢᱟᱱᱟᱣ ᱠᱨᱮᱰᱤᱴ ᱥᱟᱶ ᱵᱟᱝ ᱢᱤᱞᱚᱜᱼᱟ᱾',
            'ᱥᱮᱱᱴᱨᱟᱞ ᱵᱚᱨᱰ ᱚᱯᱷ ᱰᱟᱭᱨᱮᱠᱴ ᱴᱮᱠᱥᱮᱥ ᱛᱤᱱᱟᱹᱜ ᱦᱚᱲ ᱞᱟᱹᱜᱤᱫ ᱢᱤᱫ ᱥᱚᱨᱛᱚ ᱚᱪᱚᱜ ᱥᱮ ᱵᱚᱫᱚᱞ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ (ᱱᱤᱭᱚᱢ 166(2))᱾ ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱱᱚᱶᱟ ᱞᱮᱠᱟᱱ ᱡᱟᱱᱟᱣ ᱵᱟᱝ ᱧᱮᱞᱟ᱾',
        ]),
        ('ᱫᱷᱟᱨᱟ 263(7) ᱪᱮᱫ ᱢᱮᱱᱟᱜᱼᱟ', [
            'ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱟᱨ ᱵᱷᱩᱞ ᱞᱟᱹᱭ ᱠᱟᱛᱮ ᱚᱱᱟ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱞᱟᱹᱜᱤᱫ ᱱᱚᱴᱤᱥ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱯᱮᱞᱮᱫᱽᱨᱚᱭ ᱫᱤᱱ ᱮᱢ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ, ᱟᱨ ᱟᱨᱡᱤ ᱮᱢ ᱠᱷᱟᱱ ᱵᱟᱹᱲᱛᱤ ᱚᱠᱛᱚ (ᱫᱷᱟᱨᱟ 263(7)(a), ᱢᱟᱨᱮ 139(9))᱾ ᱚᱠᱛᱚ ᱨᱮ ᱵᱟᱝ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱠᱷᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱞᱮᱠᱟ ᱦᱟᱛᱟᱣᱚᱜᱼᱟ, ᱡᱮᱢᱚᱱ ᱵᱟᱝ ᱮᱢᱟᱠᱟᱱᱟ (ᱫᱷᱟᱨᱟ 263(7)(b))᱾ ᱟᱵᱚᱣᱟᱜ ᱵᱩᱡᱷᱟᱹᱣ ᱛᱮ ᱚᱱ ᱫᱚ ᱰᱷᱮᱨ ᱛᱮ ᱥᱮ ᱵᱟᱝ ᱮᱢᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱥᱩᱫᱽ (ᱫᱷᱟᱨᱟ 423, ᱢᱟᱨᱮ 234A) ᱞᱟᱹᱜᱩ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ ᱟᱨ ᱚᱱᱟ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱦᱟᱹᱱᱤ ᱢᱟᱲᱟᱝ ᱵᱟᱝ ᱤᱫᱤ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 121, ᱢᱟᱨᱮ 80)᱾',
            'ᱰᱷᱮᱨ ᱛᱮ ᱢᱮᱱᱠᱷᱟᱱ ᱮᱥᱮᱥᱢᱮᱱᱴ ᱞᱟᱦᱟ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱠᱷᱟᱱ ᱚᱯᱷᱤᱥᱟᱨ ᱰᱷᱮᱨ ᱪᱷᱟᱲ ᱠᱟᱛᱮ ᱨᱤᱴᱟᱨᱱ ᱢᱟᱱᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ (ᱫᱷᱟᱨᱟ 263(7)(c))᱾ ᱯᱚᱨᱴᱟᱞ ᱨᱮᱭᱟᱜ e-Proceedings FAQ ᱨᱮ ᱱᱚᱴᱤᱥ ᱧᱟᱢ ᱠᱷᱚᱱ 15 ᱫᱤᱱ ᱚᱞ ᱢᱮᱱᱟᱜᱼᱟ; ᱱᱚᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱢᱟᱱᱟᱣ ᱢᱮ ᱟᱨ ᱞᱚᱜᱚᱱ ᱛᱮᱞᱟ ᱮᱢ ᱢᱮ᱾',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ',
    'Which return is it?':
        'ᱱᱚᱣᱟ ᱚᱠᱟ ᱨᱤᱴᱟᱨᱱ ᱠᱟᱱᱟ?',
    'Original, late or revised':
        'ᱢᱩᱞ, ᱰᱷᱮᱨ ᱛᱮ ᱮᱢᱟᱠᱟᱱ ᱥᱮ ᱥᱩᱫᱷᱨᱟᱹᱣ',
    'Updated return':
        'ᱟᱯᱰᱮᱴ ᱨᱤᱴᱟᱨᱱ',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'ᱟᱯᱰᱮᱴ ᱨᱤᱴᱟᱨᱱ ᱫᱚ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱥᱟᱶ ᱫᱷᱟᱨᱟ 263(6) (ᱢᱟᱨᱮ 139(8A)) ᱞᱟᱛᱟᱨ ᱮᱢᱚᱜ ᱨᱤᱴᱟᱨᱱ ᱠᱟᱱᱟ',
    'Is any part of the return that applies to you left blank?':
        'ᱟᱢ ᱞᱟᱹᱜᱤᱫ ᱞᱟᱹᱜᱩ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱡᱟᱦᱟᱱ ᱦᱟᱹᱴᱤᱧ ᱯᱷᱟᱸᱠᱟ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ ᱥᱮ?',
    'Not sure':
        'ᱴᱷᱤᱠ ᱵᱟᱝ ᱵᱟᱰᱟᱭᱟ',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'ᱡᱟᱦᱟᱱ ᱥᱤᱰᱭᱩᱞ, ᱦᱟᱹᱴᱤᱧ, ᱵᱤᱵᱨᱚᱬ ᱥᱮ ᱠᱚᱞᱟᱢ, ᱡᱚᱛᱚ ᱦᱮᱰ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ, ᱡᱚᱛᱚ ᱜᱽᱨᱚᱥ ᱟᱨᱡᱟᱣ ᱟᱨ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱥᱟᱶ',
    'Audit, tax paid and MAT credit':
        'ᱚᱰᱤᱴ, ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱟᱨ MAT ᱠᱨᱮᱰᱤᱴ',
    'Do your accounts need a tax audit under section 63?':
        'ᱟᱢᱟᱜ ᱦᱤᱥᱟᱹᱵ ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 63 ᱞᱟᱛᱟᱨ ᱴᱮᱠᱥ ᱚᱰᱤᱴ ᱞᱟᱹᱠᱛᱤᱭᱟ ᱥᱮ?',
    'Old section 44AB':
        'ᱢᱟᱨᱮ ᱫᱷᱟᱨᱟ 44AB',
    'Was the audit report filed before the return?':
        'ᱚᱰᱤᱴ ᱨᱤᱯᱚᱨᱴ ᱨᱤᱴᱟᱨᱱ ᱞᱟᱦᱟ ᱮᱢᱟᱠᱟᱱ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ ᱥᱮ?',
    'Only if your accounts are audited':
        'ᱟᱢᱟᱜ ᱦᱤᱥᱟᱹᱵ ᱨᱮᱭᱟᱜ ᱚᱰᱤᱴ ᱦᱩᱭᱩᱜ ᱠᱷᱟᱱ ᱜᱮᱭᱮ',
    'Are the details of the tax you paid filled in?':
        'ᱟᱢ ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱵᱤᱵᱨᱚᱬ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱯᱮᱨᱮᱡ ᱢᱮᱱᱟᱜᱼᱟ ᱥᱮ?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'ᱟᱯᱰᱮᱴ ᱨᱤᱴᱟᱨᱱ ᱞᱟᱹᱜᱤᱫ ᱜᱮ: ᱫᱷᱟᱨᱟ 267 (ᱢᱟᱨᱮ 140B) ᱞᱟᱛᱟᱨ ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ, ᱥᱩᱫᱽ, ᱯᱷᱤ ᱟᱨ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ',
    'Do you claim MAT or AMT credit brought forward?':
        'ᱟᱢ ᱢᱟᱲᱟᱝ ᱥᱮᱨᱢᱟ ᱠᱚᱣᱟᱜ MAT ᱥᱮ AMT ᱠᱨᱮᱰᱤᱴ ᱫᱟᱵᱤ ᱮᱫᱟᱢ ᱥᱮ?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'ᱢᱟᱲᱟᱝ ᱥᱮᱨᱢᱟ ᱠᱚ ᱨᱮ ᱮᱢᱟᱠᱟᱱ ᱠᱚᱢ ᱠᱷᱚᱱ ᱠᱚᱢ ᱵᱚᱫᱚᱞ ᱴᱮᱠᱥ (MAT) ᱥᱮ ᱵᱚᱫᱚᱞ ᱠᱚᱢ ᱠᱷᱚᱱ ᱠᱚᱢ ᱴᱮᱠᱥ (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'ᱱᱚᱣᱟ ᱟᱢᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱢᱟᱲᱟᱝ ᱟᱹᱜᱩ ᱟᱨ ᱢᱟᱱᱟᱣ ᱠᱨᱮᱰᱤᱴ ᱥᱟᱶ ᱢᱤᱞᱚᱜᱼᱟ ᱥᱮ?',
    'Only if you claim MAT or AMT credit':
        'ᱟᱢ MAT ᱥᱮ AMT ᱠᱨᱮᱰᱤᱴ ᱫᱟᱵᱤ ᱠᱷᱟᱱ ᱜᱮᱭᱮ',
    'The defect notice':
        'ᱵᱷᱩᱞ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ',
    'Date of the defect notice':
        'ᱵᱷᱩᱞ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ ᱢᱟᱹᱦᱤᱛ',
    'Blank if you have not had one':
        'ᱱᱚᱴᱤᱥ ᱵᱟᱝ ᱦᱮᱡ ᱠᱷᱟᱱ ᱯᱷᱟᱸᱠᱟ ᱵᱟᱹᱜᱤ ᱢᱮ',
    'Check as on':
        'ᱱᱚᱣᱟ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱧᱮᱞ ᱢᱮ',
    'Blank is today':
        'ᱯᱷᱟᱸᱠᱟ ᱠᱷᱟᱱ ᱛᱮᱦᱮᱧ',
    'Answer the questions to see the result.':
        'ᱚᱨᱡᱚ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱠᱩᱠᱞᱤ ᱠᱚᱣᱟᱜ ᱛᱮᱞᱟ ᱮᱢ ᱢᱮ᱾',
    'Check the dates.':
        'ᱢᱟᱹᱦᱤᱛ ᱠᱚ ᱧᱮᱞ ᱢᱮ᱾',
    'Parts left blank (rule 166(1)(a))':
        'ᱯᱷᱟᱸᱠᱟ ᱦᱟᱹᱴᱤᱧ (ᱱᱤᱭᱚᱢ 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'ᱨᱤᱴᱟᱨᱱ ᱛᱟᱭᱚᱢ ᱚᱰᱤᱴ ᱨᱤᱯᱚᱨᱴ (ᱱᱤᱭᱚᱢ 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱵᱤᱵᱨᱚᱬ ᱵᱮᱜᱚᱨ ᱟᱯᱰᱮᱴ ᱨᱤᱴᱟᱨᱱ (ᱱᱤᱭᱚᱢ 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT ᱥᱮ AMT ᱠᱨᱮᱰᱤᱴ ᱵᱟᱝ ᱢᱤᱞᱚᱜᱼᱟ (ᱱᱤᱭᱚᱢ 166(1)(d))',
    'Parts of the return left blank':
        'ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱸᱠᱟ ᱛᱟᱦᱮᱸ ᱦᱟᱹᱴᱤᱧ ᱠᱚ',
    'Audit report not filed before the return':
        'ᱚᱰᱤᱴ ᱨᱤᱯᱚᱨᱴ ᱨᱤᱴᱟᱨᱱ ᱞᱟᱦᱟ ᱵᱟᱝ ᱮᱢᱟᱠᱟᱱᱟ',
    'Tax paid details missing in the updated return':
        'ᱟᱯᱰᱮᱴ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱵᱤᱵᱨᱚᱬ ᱵᱟᱹᱱᱩᱜᱼᱟ',
    'MAT or AMT credit does not match':
        'MAT ᱥᱮ AMT ᱠᱨᱮᱰᱤᱴ ᱵᱟᱝ ᱢᱤᱞᱚᱜᱼᱟ',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'ᱯᱷᱚᱨᱢ ᱨᱮ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱞᱟᱹᱜᱤᱫ ᱧᱮᱞᱚᱜ ᱡᱚᱛᱚ ᱥᱤᱰᱭᱩᱞ, ᱦᱟᱹᱴᱤᱧ ᱟᱨ ᱠᱚᱞᱟᱢ ᱯᱮᱨᱮᱡ ᱢᱮ, ᱡᱚᱛᱚ ᱦᱮᱰ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ, ᱡᱚᱛᱚ ᱜᱽᱨᱚᱥ ᱟᱨᱡᱟᱣ ᱟᱨ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱥᱟᱶ᱾ ᱚᱱᱟ ᱛᱟᱭᱚᱢ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱟᱯᱞᱚᱰ ᱢᱮ᱾',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'ᱯᱩᱭᱞᱩ ᱟᱢᱟᱜ ᱪᱟᱨᱴᱟᱨᱰ ᱮᱠᱟᱣᱩᱱᱴᱮᱱᱴ ᱦᱚᱛᱮᱛᱮ ᱯᱚᱨᱴᱟᱞ ᱨᱮ ᱴᱮᱠᱥ ᱚᱰᱤᱴ ᱨᱤᱯᱚᱨᱴ ᱮᱢ ᱦᱚᱪᱚ ᱢᱮ᱾ ᱚᱱᱟ ᱛᱟᱭᱚᱢ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱟᱯᱞᱚᱰ ᱢᱮ, ᱡᱮᱢᱚᱱ ᱚᱱᱟ ᱨᱤᱯᱚᱨᱴ ᱛᱟᱭᱚᱢ ᱦᱮᱡᱩᱜ᱾',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'ᱟᱯᱰᱮᱴ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱴᱮᱠᱥ, ᱥᱩᱫᱽ, ᱯᱷᱤ ᱟᱨ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱪᱟᱞᱟᱱ ᱚᱞ ᱢᱮ᱾ ᱱᱚᱣᱟ ᱠᱚ ᱫᱚ ᱟᱯᱰᱮᱴ ᱨᱤᱴᱟᱨᱱ ᱮᱢ ᱞᱟᱦᱟ ᱜᱮ ᱮᱢ ᱞᱟᱹᱠᱛᱤᱭᱟ (ᱫᱷᱟᱨᱟ 267(1))᱾',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'ᱟᱢᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱢᱟᱲᱟᱝ ᱟᱹᱜᱩ ᱟᱨ ᱵᱤᱵᱷᱟᱜ ᱨᱮᱭᱟᱜ ᱡᱟᱦᱟᱱ ᱵᱚᱫᱚᱞ ᱛᱟᱭᱚᱢ ᱢᱟᱱᱟᱣ ᱠᱨᱮᱰᱤᱴ ᱜᱮ ᱫᱟᱵᱤ ᱢᱮ, ᱟᱨ ᱴᱟᱠᱟ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱢᱮ᱾',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'ᱴᱷᱤᱠ ᱵᱟᱝ ᱵᱟᱰᱟᱭᱟ: ᱯᱷᱚᱨᱢ ᱨᱮ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱞᱟᱹᱜᱤᱫ ᱧᱮᱞᱚᱜ ᱡᱚᱛᱚ ᱥᱤᱰᱭᱩᱞ ᱧᱮᱞ ᱢᱮ, ᱟᱨ ᱡᱚᱛᱚ ᱜᱽᱨᱚᱥ ᱟᱨᱡᱟᱣ ᱟᱨ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ ᱯᱮᱨᱮᱡ ᱢᱮᱱᱟᱜᱼᱟ ᱥᱮ ᱵᱟᱝ ᱧᱮᱞ ᱢᱮ᱾',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'ᱴᱷᱤᱠ ᱵᱟᱝ ᱵᱟᱰᱟᱭᱟ: ᱟᱢ ᱫᱟᱵᱤ ᱠᱟᱱ ᱠᱨᱮᱰᱤᱴ ᱢᱩᱪᱟᱹᱫ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱢᱟᱲᱟᱝ ᱟᱹᱜᱩ ᱠᱨᱮᱰᱤᱴ ᱥᱟᱶ ᱢᱤᱞᱟᱹᱣ ᱢᱮ, ᱵᱤᱵᱷᱟᱜ ᱨᱮᱭᱟᱜ ᱡᱟᱦᱟᱱ ᱵᱚᱫᱚᱞ ᱛᱟᱭᱚᱢ᱾',
    'Applies':
        'ᱞᱟᱹᱜᱩᱜᱼᱟ',
    'Does not apply':
        'ᱵᱟᱝ ᱞᱟᱹᱜᱩᱜᱼᱟ',
    'Not relevant':
        'ᱥᱟᱹᱜᱟᱹᱭ ᱵᱟᱹᱱᱩᱜᱼᱟ',
    'Last date to fix (15 days, section 263(7)(a))':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ (15 ᱫᱤᱱ, ᱫᱷᱟᱨᱟ 263(7)(a))',
    'Days left':
        'ᱵᱟᱠᱤ ᱫᱤᱱ',
    'Days late':
        'ᱰᱷᱮᱨ ᱫᱤᱱ',
    'If not fixed in time':
        'ᱚᱠᱛᱚ ᱨᱮ ᱵᱟᱝ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱠᱷᱟᱱ',
    'Invalid return':
        'ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱨᱤᱴᱟᱨᱱ',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱱᱤᱛ ᱦᱚᱸ ᱡᱷᱤᱡᱽ ᱢᱮᱱᱟᱜ ᱠᱷᱟᱱ ᱱᱤᱛᱚᱜ ᱜᱮ ᱚᱱᱟ ᱛᱮ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱢᱮ, ᱵᱟᱝᱠᱷᱟᱱ ᱵᱷᱩᱞ ᱨᱮᱭᱟᱜ ᱱᱚᱴᱤᱥ ᱦᱮᱡ ᱛᱟᱭᱚᱢ ᱯᱮᱞᱮᱫᱽᱨᱚᱭ ᱫᱤᱱ ᱵᱷᱤᱛᱨᱤ (ᱫᱷᱟᱨᱟ 263(7)(a))᱾',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱵᱷᱩᱞ ᱫᱚ ᱱᱤᱭᱚᱢ 166(1) ᱨᱮᱭᱟᱜ ᱯᱩᱱ ᱥᱚᱨᱛᱚ ᱛᱮ ᱜᱮ ᱦᱩᱭᱩᱜᱼᱟ᱾ ᱞᱟᱛᱟᱨ ᱪᱤᱱᱦᱟᱹ ᱢᱮᱱᱟᱜ ᱠᱚ ᱧᱮᱞ ᱢᱮ᱾',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'ᱮᱱᱦᱚᱸ ᱱᱚᱴᱤᱥ ᱦᱮᱡ ᱠᱷᱟᱱ, ᱚᱱᱟ ᱨᱮ ᱚᱞ ᱢᱮᱱᱟᱜ ᱵᱷᱩᱞ ᱯᱟᱲᱦᱟᱣ ᱢᱮ ᱟᱨ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱚᱱᱟ ᱦᱟᱹᱴᱤᱧ ᱧᱮᱞ ᱢᱮ: ᱱᱤᱭᱚᱢ 166(1) ᱨᱮ ᱱᱚᱣᱟ ᱯᱩᱱ ᱥᱚᱨᱛᱚ ᱜᱮ ᱢᱮᱱᱟᱜᱼᱟ᱾',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'ᱚᱠᱛᱚ ᱨᱮ ᱵᱷᱩᱞ ᱵᱟᱝ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱠᱷᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱵᱟᱝ ᱢᱟᱱᱟᱣ ᱞᱮᱠᱟ ᱦᱟᱛᱟᱣᱚᱜᱼᱟ, ᱡᱮᱢᱚᱱ ᱟᱢ ᱵᱟᱝ ᱮᱢᱟᱠᱟᱫᱟ (ᱫᱷᱟᱨᱟ 263(7)(b))᱾ ᱟᱵᱚᱣᱟᱜ ᱵᱩᱡᱷᱟᱹᱣ ᱛᱮ ᱚᱱ ᱫᱚ ᱰᱷᱮᱨ ᱛᱮ ᱥᱮ ᱵᱟᱝ ᱮᱢᱟᱠᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱥᱩᱫᱽ ᱞᱟᱹᱜᱩ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 423), ᱟᱨ ᱚᱱᱟ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱦᱟᱹᱱᱤ ᱢᱟᱲᱟᱝ ᱵᱟᱝ ᱤᱫᱤ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 121)᱾',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'ᱯᱮᱞᱮᱫᱽᱨᱚᱭ ᱫᱤᱱ ᱛᱟᱭᱚᱢ ᱢᱮᱱᱠᱷᱟᱱ ᱮᱥᱮᱥᱢᱮᱱᱴ ᱞᱟᱦᱟ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱠᱷᱟᱱ ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱟᱨ ᱰᱷᱮᱨ ᱪᱷᱟᱲ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ (ᱫᱷᱟᱨᱟ 263(7)(c))᱾',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'ᱯᱮᱞᱮᱫᱽᱨᱚᱭ ᱫᱤᱱ ᱱᱚᱴᱤᱥ ᱢᱟᱹᱦᱤᱛ ᱛᱟᱭᱚᱢ ᱫᱤᱱ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟ ᱮᱱᱟ᱾ ᱯᱚᱨᱴᱟᱞ ᱨᱮᱭᱟᱜ FAQ ᱫᱚ ᱱᱚᱴᱤᱥ ᱧᱟᱢ ᱫᱤᱱ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱭᱟ: ᱟᱢᱟᱜ ᱱᱚᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱢᱟᱱᱟᱣ ᱢᱮ, ᱟᱨ ᱞᱟᱹᱠᱛᱤ ᱠᱷᱟᱱ ᱚᱠᱛᱚ ᱪᱟᱵᱟ ᱞᱟᱦᱟ ᱵᱟᱹᱲᱛᱤ ᱚᱠᱛᱚ ᱠᱩᱞᱤ ᱢᱮ᱾',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'ᱵᱚᱨᱰ ᱛᱤᱱᱟᱹᱜ ᱦᱚᱲ ᱞᱟᱹᱜᱤᱫ ᱢᱤᱫ ᱥᱚᱨᱛᱚ ᱚᱪᱚᱜ ᱥᱮ ᱵᱚᱫᱚᱞ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ (ᱱᱤᱭᱚᱢ 166(2))᱾ ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱱᱚᱶᱟ ᱞᱮᱠᱟᱱ ᱡᱟᱱᱟᱣ ᱵᱟᱝ ᱧᱮᱞᱟ᱾',
    'How to answer the notice':
        'ᱱᱚᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱛᱮᱞᱟ ᱪᱮᱫ ᱞᱮᱠᱟ ᱮᱢ ᱦᱩᱭᱩᱜ',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ᱤ-ᱯᱷᱟᱭᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ ᱨᱮ: Pending Actions, ᱚᱱᱟ ᱛᱟᱭᱚᱢ e-Proceedings, ᱚᱱᱟ ᱛᱟᱭᱚᱢ View Notice᱾',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree ᱵᱟᱪᱷᱟᱣ ᱠᱟᱛᱮ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱟᱯᱞᱚᱰ ᱢᱮ, ᱥᱮ Disagree ᱵᱟᱪᱷᱟᱣ ᱠᱟᱛᱮ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱪᱮᱫᱟᱜ ᱵᱷᱩᱞ ᱵᱟᱹᱱᱩᱜᱼᱟ ᱚᱞ ᱢᱮ᱾',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID ᱫᱚᱦᱚ ᱢᱮ, ᱟᱨ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱤ-ᱣᱮᱨᱤᱯᱷᱟᱭ ᱢᱮ᱾',
    'Value':
        'ᱜᱚᱱᱚᱝ',
    'Notice explainer':
        'ᱱᱚᱴᱤᱥ ᱵᱩᱡᱷᱟᱹᱣ',
    'Revised return checker':
        'ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱧᱮᱞ',
    'Tax audit checker':
        'ᱴᱮᱠᱥ ᱚᱰᱤᱴ ᱧᱮᱞ',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮ $1ᱵᱷᱩᱞ$2 ᱢᱮᱱᱟᱜ ᱞᱮᱠᱟ ᱧᱮᱞᱚᱜᱼᱟ'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮ $3 ᱴᱷᱟᱶ ᱨᱮ $1ᱵᱷᱩᱞ$2 ᱢᱮᱱᱟᱜ ᱞᱮᱠᱟ ᱧᱮᱞᱚᱜᱼᱟ'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'ᱡᱟᱦᱟᱸ ᱦᱟᱹᱴᱤᱧ ᱵᱟᱵᱚᱫ $1ᱴᱷᱤᱠ ᱵᱟᱝ ᱵᱟᱰᱟᱭᱟ$2, ᱚᱱᱟ ᱠᱚ ᱧᱮᱞ ᱢᱮ'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'ᱯᱩᱱ ᱥᱚᱨᱛᱚ ᱛᱮ ᱢᱤᱫᱴᱟᱦᱮᱸ ᱦᱚᱸ $1ᱵᱟᱝ ᱞᱟᱹᱜᱩᱜᱼᱟ$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 ᱦᱟᱵᱤᱪ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱢᱮ: ᱤ-ᱯᱷᱟᱭᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ ᱨᱮ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱨᱤᱴᱟᱨᱱ ᱥᱟᱶ ᱱᱚᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱛᱮᱞᱟ ᱮᱢ ᱢᱮ᱾'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'ᱯᱮᱞᱮᱫᱽᱨᱚᱭ ᱫᱤᱱ $1 ᱨᱮ ᱪᱟᱵᱟ ᱮᱱᱟ᱾ ᱮᱱᱦᱚᱸ ᱥᱩᱫᱷᱨᱟᱹᱣ ᱢᱮ: ᱮᱥᱮᱥᱢᱮᱱᱴ ᱞᱟᱦᱟ ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱟᱨ ᱨᱤᱴᱟᱨᱱ ᱢᱟᱱᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ (ᱫᱷᱟᱨᱟ 263(7)(c))᱾'),
    ('^(\\d+) days?$',
     '$1 ᱫᱤᱱ'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
