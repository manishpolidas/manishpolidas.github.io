"""Santali page sat/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'ᱡᱚᱨᱤᱢᱟᱱᱟ ᱟᱨ ᱚᱱᱟᱜ ᱢᱟᱯᱷ',
    title=f'ᱠᱚᱢ ᱥᱮ ᱵᱷᱩᱞ ᱟᱨᱡᱟᱣ ᱩᱫᱩᱜ ᱞᱟᱹᱜᱤᱫ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱟᱨ ᱚᱱᱟᱜ ᱢᱟᱯᱷ, ᱵᱟᱨᱭᱟ ᱟᱤᱱ ᱨᱮ' + ' | ' + C.SITE_NAME,
    desc=f'ᱮᱥᱮᱥᱢᱮᱱᱴ ᱦᱩᱠᱩᱢ ᱨᱮ ᱟᱨᱡᱟᱣ ᱵᱟᱹᱲᱛᱤᱭᱮᱱᱟ? ᱠᱚᱢ ᱥᱮ ᱵᱷᱩᱞ ᱟᱨᱡᱟᱣ ᱩᱫᱩᱜ ᱞᱟᱹᱜᱤᱫ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱛᱤᱢᱤᱱ, ᱢᱟᱯᱷ ᱦᱚᱨ ᱡᱷᱤᱡᱽ ᱢᱮᱱᱟᱜ ᱥᱮ ᱵᱟᱝ, ᱚᱱᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱟᱨᱡᱤ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱧᱮᱞ ᱢᱮ᱾',
    blurb=f'ᱠᱚᱢ ᱥᱮ ᱵᱷᱩᱞ ᱟᱨᱡᱟᱣ ᱩᱫᱩᱜ ᱞᱟᱹᱜᱤᱫ ᱡᱚᱨᱤᱢᱟᱱᱟ, ᱟᱨ ᱟᱯᱤᱞ ᱵᱚᱫᱚᱞ ᱴᱮᱠᱥ ᱮᱢᱟᱛᱮ ᱚᱱᱟᱜ ᱢᱟᱯᱷ, ᱵᱟᱨᱭᱟ ᱟᱤᱱ ᱨᱮ᱾',
    h1=f'ᱡᱚᱨᱤᱢᱟᱱᱟ ᱟᱨ ᱚᱱᱟᱜ ᱢᱟᱯᱷ',
    lede=f'ᱮᱥᱮᱥᱢᱮᱱᱴ ᱦᱩᱠᱩᱢ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱵᱟᱹᱲᱛᱤᱭᱟᱠᱟᱫᱟ ᱟᱨ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱨᱮᱭᱟᱜ ᱱᱳᱴᱤᱥ ᱦᱤᱡᱩᱜ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾ ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱟᱨ ᱦᱩᱠᱩᱢ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱷᱟ ᱚᱞ ᱢᱮ: ᱠᱚᱢ ᱥᱮ ᱵᱷᱩᱞ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱡᱚᱨᱤᱢᱟᱱᱟ, ᱢᱟᱯᱷ ᱦᱚᱨ ᱡᱷᱤᱡᱽ ᱢᱮᱱᱟᱜ ᱥᱮ ᱵᱟᱝ, ᱚᱱᱟ ᱨᱮ ᱛᱤᱢᱤᱱ ᱞᱟᱜᱟᱜᱼᱟ ᱟᱨ ᱟᱨᱡᱤ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ᱾',
    small=f'ᱥᱤᱱᱤᱭᱚᱨ ᱥᱤᱴᱤᱡᱮᱱ ᱵᱟᱝ ᱦᱚᱲ ᱨᱮᱥᱤᱰᱮᱱᱴ ᱢᱤᱫ ᱦᱚᱲ ᱞᱟᱹᱜᱤᱫ, ᱥᱞᱮᱵ ᱫᱚᱨ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮ (ᱫᱷᱟᱨᱟ 195 ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱟᱡᱟᱜ ᱫᱚᱨ ᱛᱮ)᱾ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱡᱚᱛᱚ ᱯᱷᱟᱨᱟᱠ ᱨᱮ ᱞᱮᱠᱷᱟ ᱟᱠᱟᱱᱟ; ᱛᱤᱢᱤᱱ ᱟᱨᱡᱟᱣ ᱠᱚᱢ ᱩᱫᱩᱜ ᱟᱠᱟᱱᱟ, ᱱᱚᱣᱟ ᱦᱩᱠᱩᱢ ᱛᱷᱤᱠ ᱮᱫᱟ᱾ ᱥᱩᱫ ᱵᱟᱝ ᱞᱮᱠᱷᱟ ᱟᱠᱟᱱᱟ᱾' + ' ' + SHORT,
    secs=[
        (f'ᱱᱚᱣᱟ ᱪᱮᱫ ᱞᱮᱠᱟ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ', [
            f'ᱮᱥᱮᱥᱢᱮᱱᱴ ᱨᱮ ᱨᱤᱴᱟᱨᱱ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱟᱨᱡᱟᱣ ᱧᱟᱢᱚᱜ ᱠᱷᱟᱱ ᱚᱱᱟ ᱯᱷᱟᱨᱟᱠ ᱜᱮ ᱠᱚᱢ ᱩᱫᱩᱜ ᱟᱨᱡᱟᱣ ᱠᱟᱱᱟ᱾ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ {p50}, ᱟᱨ ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ (misreporting) ᱠᱷᱟᱱ {p200}: ᱥᱟᱹᱨᱤ ᱠᱟᱛᱷᱟ ᱩᱠᱩ, ᱞᱟᱜᱟᱣ ᱥᱮ ᱧᱟᱢ ᱴᱟᱠᱟ ᱵᱟᱝ ᱚᱞ, ᱮᱲᱮ ᱚᱞ, ᱥᱟᱵᱩᱛ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱚᱨᱚᱪ, ᱟᱨ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27 ᱠᱷᱚᱱ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱵᱟᱹᱱᱩᱜ ᱫᱷᱟᱨᱟ 195 ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ (ᱟᱭ ᱴᱮᱠᱥ ᱟᱤᱱ, 2025 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 439; ᱞᱟᱦᱟ ᱨᱮ 1961 ᱟᱤᱱ ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 270A)᱾',
            f'ᱡᱚᱨᱤᱢᱟᱱᱟ ᱵᱚᱫᱚᱞ ᱟᱢ ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱚᱨ ᱴᱷᱮᱱ ᱟᱨᱡᱤ ᱮᱢ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱢ, ᱡᱩᱫᱤ ᱦᱩᱠᱩᱢ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱟᱨ ᱥᱩᱫ ᱰᱤᱢᱟᱱᱰ ᱱᱳᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱵᱤᱡ ᱮᱢ ᱠᱟᱫᱟ ᱟᱨ ᱟᱯᱤᱞ ᱵᱟᱝ ᱮᱢ ᱠᱟᱫᱟ᱾ ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ ᱨᱮᱭᱟᱜ ᱢᱟᱢᱞᱟ ᱨᱮ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱵᱚᱫᱚᱞ ᱠᱚᱢ ᱩᱫᱩᱜ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ {p100} ᱵᱟᱹᱲᱛᱤ ᱟᱭ ᱴᱮᱠᱥ ᱦᱚᱸ ᱮᱢᱚᱜ ᱠᱟᱱᱟ (ᱫᱷᱟᱨᱟ 195 ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮ {p120})᱾ ᱯᱷᱤᱱᱟᱱᱥ ᱟᱤᱱ, 2026 ᱱᱚᱣᱟ ᱦᱚᱨ ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ ᱨᱮᱭᱟᱜ ᱢᱟᱢᱞᱟ ᱞᱟᱹᱜᱤᱫ ᱦᱚᱸ ᱡᱷᱤᱡᱽ ᱠᱮᱫᱟ: 2025 ᱟᱤᱱ ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 440, ᱟᱨ 1961 ᱟᱤᱱ ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 270AA᱾',
            f'ᱡᱟᱦᱟᱸ ᱪᱟᱸᱫᱚ ᱨᱮ ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱞᱮᱫᱟ ᱚᱱᱟ ᱪᱟᱸᱫᱚ ᱪᱟᱵᱟ ᱛᱟᱭᱚᱢ ᱢᱤᱫ ᱪᱟᱸᱫᱚ ᱵᱷᱤᱛᱨᱤ ᱨᱮ ᱟᱨᱡᱤ ᱮᱢᱚᱜ ᱠᱟᱱᱟ᱾ ᱟᱨᱡᱤ ᱧᱟᱢ ᱪᱟᱸᱫᱚ ᱪᱟᱵᱟ ᱛᱟᱭᱚᱢ ᱯᱮ ᱪᱟᱸᱫᱚ ᱵᱷᱤᱛᱨᱤ ᱨᱮ ᱚᱯᱷᱤᱥᱚᱨ ᱯᱷᱮᱥᱞᱟ ᱮᱫᱟᱭ᱾',
        ]),
        (f'ᱯᱷᱮᱥᱞᱟ ᱞᱟᱦᱟ ᱨᱮ', [
            f'ᱢᱟᱯᱷ ᱦᱚᱨ ᱦᱟᱛᱟᱣ ᱢᱮᱱᱮᱫ ᱫᱚ ᱟᱯᱤᱞ ᱵᱟᱹᱜᱤ᱾ ᱥᱟᱹᱨᱤ ᱠᱟᱛᱷᱟ ᱥᱮ ᱟᱤᱱ ᱞᱮᱠᱟᱛᱮ ᱟᱨᱡᱟᱣ ᱵᱷᱩᱞ ᱛᱮ ᱥᱮᱞᱮᱫ ᱟᱠᱟᱱ ᱠᱷᱟᱱ, ᱵᱟᱧᱪᱟᱣ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱠᱷᱚᱱ ᱟᱯᱤᱞ ᱵᱟᱹᱲᱛᱤ ᱠᱟᱹᱢᱤ ᱨᱮᱭᱟᱜ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾ ᱢᱤᱫ ᱪᱟᱨᱴᱟᱨᱰ ᱮᱠᱟᱣᱩᱱᱴᱮᱱᱴ ᱥᱮ ᱴᱮᱠᱥ ᱩᱠᱤᱞ ᱥᱟᱶ ᱦᱩᱠᱩᱢ ᱯᱟᱲᱦᱟᱣ ᱢᱮ᱾',
            f'ᱦᱟᱹᱴᱤᱧ XXII ᱞᱟᱛᱟᱨ ᱨᱮ ᱢᱚᱠᱚᱫᱚᱢᱟ (prosecution) ᱮᱦᱚᱵ ᱮᱱ ᱠᱷᱟᱱ ᱢᱟᱯᱷ ᱵᱟᱝ ᱧᱟᱢᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 440(4); 1961 ᱟᱤᱱ ᱨᱮ ᱫᱷᱟᱨᱟ 270AA(3A))᱾',
            f'ᱟᱨᱡᱤ ᱵᱟᱹᱛᱤᱞ ᱠᱷᱟᱱ, ᱚᱱᱟ ᱨᱮ ᱞᱟᱜᱟᱣ ᱚᱠᱛᱚ ᱟᱯᱤᱞ ᱨᱮᱭᱟᱜ ᱚᱠᱛᱚ ᱥᱤᱢᱟᱹ ᱨᱮ ᱵᱟᱝ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 358(4))᱾',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ᱦᱩᱠᱩᱢ',
    'Tax year of the order':
        'ᱦᱩᱠᱩᱢ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ',
    'What the order says':
        'ᱦᱩᱠᱩᱢ ᱨᱮ ᱪᱮᱫ ᱢᱮᱱ ᱟᱠᱟᱱᱟ',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ (misreporting) ᱫᱷᱟᱨᱟ 439(11) ᱨᱮᱭᱟᱜ ᱢᱟᱢᱞᱟ ᱠᱚ ᱢᱩᱫᱽ ᱨᱮ ᱢᱤᱫ, ᱡᱮᱢᱚᱱ ᱥᱟᱹᱨᱤ ᱠᱟᱛᱷᱟ ᱩᱠᱩ ᱥᱮ ᱠᱷᱟᱛᱟ ᱨᱮ ᱮᱲᱮ ᱚᱞ᱾',
    'Under-reporting':
        'ᱠᱚᱢ ᱟᱨᱡᱟᱣ ᱩᱫᱩᱜ',
    'Misreporting':
        'ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ ᱮᱢ',
    'Unexplained income (section 195)':
        'ᱥᱨᱚᱛ ᱵᱟᱹᱱᱩᱜ ᱟᱨᱡᱟᱣ (ᱫᱷᱟᱨᱟ 195)',
    'Date you received the order':
        'ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ',
    'The assessment or reassessment order with its demand notice':
        'ᱮᱥᱮᱥᱢᱮᱱᱴ ᱥᱮ ᱨᱤᱮᱥᱮᱥᱢᱮᱱᱴ ᱦᱩᱠᱩᱢ, ᱰᱤᱢᱟᱱᱰ ᱱᱳᱴᱤᱥ ᱥᱟᱶ',
    'Tax and interest in the order':
        'ᱦᱩᱠᱩᱢ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱟᱨ ᱥᱩᱫ',
    'Paid in time, or still in time':
        'ᱚᱠᱛᱚ ᱨᱮ ᱮᱢ ᱮᱱᱟ, ᱥᱮ ᱱᱤᱛᱦᱚᱸ ᱚᱠᱛᱚ ᱢᱮᱱᱟᱜᱼᱟ',
    'Not paid in time':
        'ᱚᱠᱛᱚ ᱨᱮ ᱵᱟᱝ ᱮᱢ ᱮᱱᱟ',
    'Appeal against the order':
        'ᱦᱩᱠᱩᱢ ᱵᱤᱨᱩᱫᱽ ᱟᱯᱤᱞ',
    'No appeal':
        'ᱟᱯᱤᱞ ᱵᱟᱝ ᱦᱩᱭ ᱟᱠᱟᱱᱟ',
    'Appeal filed':
        'ᱟᱯᱤᱞ ᱦᱩᱭ ᱟᱠᱟᱱᱟ',
    'Income':
        'ᱟᱨᱡᱟᱣ',
    'Did you file a return?':
        'ᱟᱢ ᱨᱤᱴᱟᱨᱱ ᱮᱢ ᱞᱮᱫᱟ ᱥᱮ?',
    'Answer No also if you filed only after a reassessment notice.':
        'ᱨᱤᱮᱥᱮᱥᱢᱮᱱᱴ ᱱᱳᱴᱤᱥ ᱛᱟᱭᱚᱢ ᱜᱮ ᱨᱤᱴᱟᱨᱱ ᱮᱢ ᱞᱮᱫᱟ ᱠᱷᱟᱱ ᱦᱚᱸ ᱵᱟᱝ ᱵᱟᱪᱷᱟᱣ ᱢᱮ᱾',
    'Income in your return':
        'ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ',
    'Total income as processed, in the intimation':
        'ᱠᱷᱚᱵᱚᱨ (intimation) ᱨᱮ ᱯᱨᱚᱥᱮᱥ ᱟᱠᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ',
    'Income in the order':
        'ᱦᱩᱠᱩᱢ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ',
    'Total income assessed or reassessed':
        'ᱮᱥᱮᱥ ᱥᱮ ᱨᱤᱮᱥᱮᱥ ᱟᱠᱟᱱ ᱡᱚᱛᱚ ᱟᱨᱡᱟᱣ',
    'Tax regime':
        'ᱴᱮᱠᱥ ᱨᱤᱡᱤᱢ',
    'Penalty and waiver':
        'ᱡᱚᱨᱤᱢᱟᱱᱟ ᱟᱨ ᱢᱟᱯᱷ',
    'Enter the income in the order to see the penalty.':
        'ᱡᱚᱨᱤᱢᱟᱱᱟ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱦᱩᱠᱩᱢ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱚᱞ ᱢᱮ᱾',
    'No under-reported income on these figures':
        'ᱱᱚᱣᱟ ᱞᱮᱠᱷᱟ ᱨᱮ ᱡᱟᱦᱟᱸᱱ ᱠᱚᱢ ᱩᱫᱩᱜ ᱟᱨᱡᱟᱣ ᱵᱟᱹᱱᱩᱜᱼᱟ',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'ᱦᱩᱠᱩᱢ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱵᱟᱝ ᱠᱟᱱᱟ (ᱨᱤᱴᱟᱨᱱ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ ᱵᱮᱥᱤᱠ ᱪᱷᱩᱴ ᱥᱤᱢᱟᱹ ᱠᱷᱚᱱ)᱾',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'ᱱᱚᱣᱟ ᱠᱷᱚᱵᱚᱨ ᱠᱟᱱᱟ, ᱥᱟᱞᱦᱟ ᱵᱟᱝ᱾ ᱴᱮᱠᱥ ᱮᱢᱟᱛᱮ ᱟᱨᱡᱤ ᱮᱢ ᱥᱮ ᱟᱯᱤᱞ, ᱱᱚᱣᱟ ᱦᱩᱠᱩᱢ ᱨᱮᱭᱟᱜ ᱵᱮᱥ ᱵᱟᱝ ᱨᱮ ᱯᱷᱟᱹᱫᱤᱜ ᱠᱟᱱᱟ: ᱢᱤᱫ ᱪᱟᱨᱴᱟᱨᱰ ᱮᱠᱟᱣᱩᱱᱴᱮᱱᱴ ᱥᱮ ᱴᱮᱠᱥ ᱩᱠᱤᱞ ᱟᱢ ᱥᱟᱶ ᱚᱱᱟ ᱯᱟᱲᱦᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ᱾',
    'An appeal has been filed; the waiver needs no appeal.':
        'ᱟᱯᱤᱞ ᱦᱩᱭ ᱟᱠᱟᱱᱟ; ᱢᱟᱯᱷ ᱞᱟᱹᱜᱤᱫ ᱟᱯᱤᱞ ᱵᱟᱹᱱᱩᱜ ᱞᱟᱹᱠᱛᱤ ᱠᱟᱱᱟ᱾',
    'The tax and interest were not paid in time.':
        'ᱴᱮᱠᱥ ᱟᱨ ᱥᱩᱫ ᱚᱠᱛᱚ ᱨᱮ ᱵᱟᱝ ᱮᱢ ᱮᱱᱟ᱾',
    'Enter the date you received the order to see the last day to apply.':
        'ᱟᱨᱡᱤ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾',
    'Under-reported income':
        'ᱠᱚᱢ ᱩᱫᱩᱜ ᱟᱨᱡᱟᱣ',
    'Tax on under-reported income':
        'ᱠᱚᱢ ᱩᱫᱩᱜ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ',
    'Additional income-tax in lieu':
        'ᱡᱚᱨᱤᱢᱟᱱᱟ ᱵᱚᱫᱚᱞ ᱵᱟᱹᱲᱛᱤ ᱟᱭ ᱴᱮᱠᱥ',
    'Saved by the waiver route':
        'ᱢᱟᱯᱷ ᱦᱚᱨ ᱛᱮ ᱵᱟᱧᱪᱟᱣ',
    'Last day to apply':
        'ᱟᱨᱡᱤ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'ᱱᱚᱣᱟ ᱞᱮᱠᱷᱟ ᱫᱚ ᱟᱱᱫᱟᱡᱽ ᱠᱟᱱᱟ; ᱥᱟᱹᱨᱤ ᱴᱟᱠᱟ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱦᱩᱠᱩᱢ ᱟᱨ ᱰᱤᱢᱟᱱᱰ ᱱᱳᱴᱤᱥ ᱛᱷᱤᱠ ᱮᱫᱟ᱾',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'ᱫᱷᱟᱨᱟ 440, ᱯᱷᱤᱱᱟᱱᱥ ᱟᱤᱱ, 2026 ᱛᱮ ᱵᱚᱫᱚᱞ ᱟᱠᱟᱱ: ᱴᱮᱠᱥ ᱟᱨ ᱥᱩᱫ ᱰᱤᱢᱟᱱᱰ ᱱᱳᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱵᱤᱡ ᱮᱢ ᱢᱮ, ᱡᱚᱨᱤᱢᱟᱱᱟ ᱵᱚᱫᱚᱞ ᱵᱟᱹᱲᱛᱤ ᱟᱭ ᱴᱮᱠᱥ ᱢᱮᱱᱟᱜ ᱠᱷᱟᱱ ᱚᱱᱟ ᱦᱚᱸ ᱚᱱᱟ ᱚᱠᱛᱚ ᱨᱮ ᱮᱢ ᱢᱮ, ᱟᱯᱤᱞ ᱟᱞᱚᱢ ᱮᱢᱟ, ᱟᱨ ᱦᱩᱠᱩᱢ ᱧᱟᱢ ᱪᱟᱸᱫᱚ ᱪᱟᱵᱟ ᱛᱟᱭᱚᱢ ᱢᱤᱫ ᱪᱟᱸᱫᱚ ᱵᱷᱤᱛᱨᱤ ᱨᱮ ᱟᱨᱡᱤ ᱮᱢ ᱢᱮ᱾',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'ᱱᱚᱣᱟ ᱫᱷᱟᱨᱟ 270(10) ᱨᱮᱭᱟᱜ ᱮᱥᱮᱥᱢᱮᱱᱴ ᱥᱮ ᱫᱷᱟᱨᱟ 279 ᱨᱮᱭᱟᱜ ᱨᱤᱮᱥᱮᱥᱢᱮᱱᱴ ᱨᱮ ᱞᱟᱹᱜᱩ ᱦᱩᱭᱩᱜᱼᱟ᱾ ᱫᱷᱟᱨᱟ 271 ᱨᱮᱭᱟᱜ ᱵᱮᱥᱴ ᱡᱚᱡᱽᱢᱮᱱᱴ (best judgment) ᱮᱥᱮᱥᱢᱮᱱᱴ ᱱᱚᱣᱟ ᱨᱮ ᱧᱩᱛᱩᱢ ᱵᱟᱹᱱᱩᱜᱼᱟ᱾',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'ᱱᱚᱣᱟ ᱫᱷᱟᱨᱟ 143(3) ᱨᱮᱭᱟᱜ ᱮᱥᱮᱥᱢᱮᱱᱴ ᱥᱮ ᱫᱷᱟᱨᱟ 147 ᱨᱮᱭᱟᱜ ᱨᱤᱮᱥᱮᱥᱢᱮᱱᱴ ᱨᱮ ᱞᱟᱹᱜᱩ ᱦᱩᱭᱩᱜᱼᱟ᱾ ᱫᱷᱟᱨᱟ 144 ᱨᱮᱭᱟᱜ ᱵᱮᱥᱴ ᱡᱚᱡᱽᱢᱮᱱᱴ (best judgment) ᱮᱥᱮᱥᱢᱮᱱᱴ ᱱᱚᱣᱟ ᱨᱮ ᱧᱩᱛᱩᱢ ᱵᱟᱹᱱᱩᱜᱼᱟ᱾',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'ᱠᱞᱚᱡᱽ (g) ᱫᱚ 2025 ᱟᱤᱱ ᱨᱮ ᱜᱮ ᱢᱮᱱᱟᱜᱼᱟ, ᱚᱱᱟᱛᱮ 1961 ᱟᱤᱱ ᱨᱮᱭᱟᱜ ᱥᱮᱨᱢᱟ ᱞᱟᱹᱜᱤᱫ ᱱᱚᱣᱟ ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ ᱨᱮᱭᱟᱜ ᱢᱟᱢᱞᱟ ᱞᱮᱠᱟ ᱞᱮᱠᱷᱟ ᱟᱠᱟᱱᱟ᱾',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'ᱦᱟᱹᱴᱤᱧ XXII ᱞᱟᱛᱟᱨ ᱨᱮ ᱢᱚᱠᱚᱫᱚᱢᱟ ᱮᱦᱚᱵ ᱮᱱ ᱠᱷᱟᱱ ᱢᱟᱯᱷ ᱵᱟᱝ ᱧᱟᱢᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 440(4); 1961 ᱟᱤᱱ ᱨᱮ ᱫᱷᱟᱨᱟ 270AA(3A))᱾',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'ᱠᱚᱢ ᱩᱫᱩᱜ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱫᱷᱟᱨᱟ 439(12) ᱞᱮᱠᱟᱛᱮ: ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱟᱨ ᱠᱚᱢ ᱩᱫᱩᱜ ᱟᱨᱡᱟᱣ ᱢᱤᱫ ᱛᱮ ᱴᱮᱠᱥ, ᱚᱱᱟ ᱠᱷᱚᱱ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱦᱚᱨᱚᱥ; ᱨᱤᱴᱟᱨᱱ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ ᱨᱤᱴᱟᱨᱱ ᱟᱨᱡᱟᱣ ᱡᱟᱭᱜᱟ ᱨᱮ ᱵᱮᱥᱤᱠ ᱪᱷᱩᱴ ᱥᱤᱢᱟᱹ᱾ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱥᱞᱮᱵ ᱫᱚᱨ ᱟᱨ ᱥᱮᱥ ᱥᱟᱶ, ᱥᱤᱱᱤᱭᱚᱨ ᱥᱤᱴᱤᱡᱮᱱ ᱵᱟᱝ ᱦᱚᱲ ᱨᱮᱥᱤᱰᱮᱱᱴ ᱢᱤᱫ ᱦᱚᱲ ᱞᱟᱹᱜᱤᱫ᱾',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'ᱚᱯᱷᱤᱥᱚᱨ ᱡᱟᱦᱟᱸ ᱴᱟᱠᱟ ᱠᱚ ᱥᱚᱫᱚᱨ ᱢᱚᱱ ᱛᱮ ᱵᱩᱡᱷᱟᱹᱣ ᱟᱠᱟᱱ ᱢᱟᱱᱟᱣ ᱮᱫᱟᱭ, ᱛᱤᱱᱟᱹᱜ ᱟᱱᱫᱟᱡᱽ ᱟᱨ ᱴᱨᱟᱱᱥᱯᱷᱟᱨ ᱯᱨᱟᱭᱥᱤᱝ ᱨᱮᱭᱟᱜ ᱛᱤᱱᱟᱹᱜ ᱥᱮᱞᱮᱫ ᱱᱚᱣᱟ ᱨᱮ ᱵᱟᱝ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 439(8))᱾ ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱡᱚᱛᱚ ᱯᱷᱟᱨᱟᱠ ᱦᱟᱛᱟᱣ ᱮᱫᱟ; ᱥᱟᱹᱨᱤ ᱴᱟᱠᱟ ᱦᱩᱠᱩᱢ ᱛᱷᱤᱠ ᱮᱫᱟ᱾',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (ᱟᱭ ᱴᱮᱠᱥ ᱟᱤᱱ, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $1 ᱠᱷᱚᱱ ᱟᱭ ᱴᱮᱠᱥ ᱟᱤᱱ, 2025 ᱞᱟᱹᱜᱩ ᱦᱩᱭᱩᱜᱼᱟ; ᱚᱱᱟ ᱞᱟᱦᱟ ᱨᱮᱭᱟᱜ ᱥᱮᱨᱢᱟ ᱠᱚ ᱟᱭ ᱴᱮᱠᱥ ᱟᱤᱱ, 1961 ᱞᱟᱛᱟᱨ ᱨᱮ ᱜᱮ ᱛᱟᱦᱮᱸᱱᱟ᱾'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'ᱡᱚᱨᱤᱢᱟᱱᱟ: $1$2$3᱾ ᱢᱟᱯᱷ ᱦᱚᱨ: ᱚᱱᱟ ᱵᱚᱫᱚᱞ $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'ᱡᱚᱨᱤᱢᱟᱱᱟ: $1$2$3᱾ ᱢᱟᱯᱷ ᱦᱚᱨ: ᱡᱟᱦᱟᱸᱱ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜᱼᱟ'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'ᱡᱚᱨᱤᱢᱟᱱᱟ: $1$2$3᱾ ᱢᱟᱯᱷ ᱦᱚᱨ ᱵᱚᱸᱫᱚ'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 ᱦᱟᱵᱤᱡ ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱚᱨ ᱴᱷᱮᱱ ᱟᱨᱡᱤ ᱮᱢ ᱢᱮ (ᱟᱭ ᱴᱮᱠᱥ ᱟᱤᱱ, $3 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ $2)᱾'),
    (r"^The last day to apply was " + D + r"\.$",
     'ᱟᱨᱡᱤ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ $1 ᱛᱟᱦᱮᱸᱠᱟᱱᱟ᱾'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'ᱡᱚᱨᱤᱢᱟᱱᱟ, ᱚᱱᱟ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'ᱡᱚᱨᱤᱢᱟᱱᱟ ᱵᱚᱫᱚᱞ ᱵᱟᱹᱲᱛᱤ ᱟᱭ ᱴᱮᱠᱥ, ᱚᱱᱟ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ $1'),
    (r"^Last day to apply: " + D + r"$",
     'ᱟᱨᱡᱤ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'ᱟᱭ ᱴᱮᱠᱥ ᱟᱤᱱ, 2025 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 439: ᱡᱚᱨᱤᱢᱟᱱᱟ ᱠᱚᱢ ᱩᱫᱩᱜ ᱟᱨᱡᱟᱣ ᱨᱮ ᱮᱢᱚᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ $1 (ᱩᱯᱫᱷᱟᱨᱟ (9)), ᱟᱨ ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ ᱠᱷᱟᱱ $2 (ᱩᱯᱫᱷᱟᱨᱟ (10) ᱟᱨ (11))᱾'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'ᱫᱷᱟᱨᱟ 195(1)(b) ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱫᱷᱟᱨᱟ 439(11)(g) ᱞᱮᱠᱟᱛᱮ ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ ᱠᱟᱱᱟ, ᱚᱱᱟ ᱯᱷᱤᱱᱟᱱᱥ ᱟᱤᱱ, 2026 ᱥᱮᱞᱮᱫ ᱠᱮᱫᱟ: ᱵᱟᱹᱲᱛᱤ ᱟᱭ ᱴᱮᱠᱥ $1᱾ ᱱᱚᱸᱰᱮ ᱚᱱᱟᱜ ᱴᱮᱠᱥ ᱫᱷᱟᱨᱟ 195 ᱨᱮᱭᱟᱜ ᱫᱚᱨ ᱛᱮ, ᱚᱱᱟᱜ ᱥᱟᱨᱪᱟᱨᱡ ᱟᱨ ᱥᱮᱥ ᱥᱟᱶ᱾'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'ᱟᱭ ᱴᱮᱠᱥ ᱟᱤᱱ, 1961 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 270A ᱨᱮ ᱦᱚᱸ ᱱᱚᱣᱟ ᱜᱮ $1 ᱟᱨ $2 ᱫᱚᱨ ᱢᱮᱱᱟᱜᱼᱟ᱾ ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱚᱱᱟ ᱚᱞ ᱵᱟᱝ ᱧᱮᱞ ᱫᱟᱲᱮᱭᱟᱫᱟ; ᱫᱚᱨ ᱟᱢᱟᱜ ᱡᱚᱨᱤᱢᱟᱱᱟ ᱱᱳᱴᱤᱥ ᱥᱟᱶ ᱢᱤᱞᱟᱹᱣ ᱢᱮ᱾'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'ᱫᱷᱟᱨᱟ 270AA, ᱯᱷᱤᱱᱟᱱᱥ ᱟᱤᱱ, 2026 ᱛᱮ $1 ᱠᱷᱚᱱ ᱵᱚᱫᱚᱞ ᱟᱠᱟᱱ: ᱚᱱᱟ ᱜᱮ ᱥᱚᱨᱛᱚ, ᱟᱨ ᱫᱷᱟᱨᱟ 270A(9) ᱨᱮᱭᱟᱜ ᱵᱷᱩᱞ ᱠᱷᱚᱵᱚᱨ ᱨᱮ $2 ᱵᱟᱹᱲᱛᱤ ᱟᱭ ᱴᱮᱠᱥ᱾'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'ᱱᱟᱣᱟ ᱫᱷᱟᱨᱟ 270AA $1 ᱠᱷᱚᱱ ᱞᱟᱹᱜᱩ ᱦᱩᱭᱩᱜᱼᱟ᱾ ᱚᱱᱟ ᱞᱟᱦᱟ ᱧᱟᱢ ᱦᱩᱠᱩᱢ ᱨᱮ ᱡᱟᱦᱟᱸ ᱚᱞ ᱞᱟᱹᱜᱩ ᱦᱩᱭᱩᱜᱼᱟ, ᱚᱱᱟ ᱢᱤᱫ ᱴᱮᱠᱥ ᱵᱤᱥᱮᱥᱚᱜᱽ ᱴᱷᱮᱱ ᱠᱩᱞᱤ ᱢᱮ᱾'),
]
