"""sat page sat/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' ᱞᱟᱠᱷ')

PAGE = dict(
    name='ᱥᱮᱭᱟᱨ ᱟᱨ ᱢᱤᱭᱩᱪᱩᱭᱟᱞ ᱯᱷᱟᱱᱰ ᱨᱮ NRI ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ',
    title='ᱵᱷᱟᱨᱚᱛ ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ ᱟᱨ ᱢᱤᱭᱩᱪᱩᱭᱟᱞ ᱯᱷᱟᱱᱰ ᱨᱮ NRI ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ: ᱴᱮᱠᱥ, TDS ᱟᱨ ᱨᱤᱯᱷᱟᱱᱰ' + " | " + C.SITE_NAME,
    desc='NRI ᱞᱮᱠᱟᱛᱮ ᱵᱷᱟᱨᱚᱛ ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ ᱥᱮ ᱢᱤᱭᱩᱪᱩᱭᱟᱞ ᱯᱷᱟᱱᱰ ᱟᱠᱷᱨᱤᱧ ᱠᱟᱫᱟᱢ? ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ, ᱢᱩᱞ ᱪᱷᱩᱴ ᱥᱮ ᱨᱤᱵᱮᱴ ᱪᱮᱫᱟᱜ ᱵᱟᱹᱱᱩᱜ, ᱟᱨ TDS ᱨᱤᱯᱷᱟᱱᱰ ᱧᱮᱞ ᱢᱮ᱾',
    blurb='ᱵᱷᱟᱨᱚᱛ ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ ᱟᱨ ᱢᱤᱭᱩᱪᱩᱭᱟᱞ ᱯᱷᱟᱱᱰ ᱞᱟᱵᱷ ᱨᱮ ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ, ᱞᱟᱵᱷ ᱨᱮ ᱢᱩᱞ ᱪᱷᱩᱴ ᱥᱤᱢᱟ ᱟᱨ ᱨᱤᱵᱮᱴ ᱵᱟᱦᱨᱮ, TDS ᱥᱟᱶ ᱢᱤᱞᱟᱹᱣ ᱠᱟᱛᱮ: ᱟᱢᱟᱜ ᱨᱤᱯᱷᱟᱱᱰ ᱥᱮ ᱵᱟᱠᱤ ᱴᱮᱠᱥ᱾',
    h1='ᱵᱷᱟᱨᱚᱛ ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ ᱟᱨ ᱢᱤᱭᱩᱪᱩᱭᱟᱞ ᱯᱷᱟᱱᱰ ᱨᱮ NRI ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ: ᱴᱮᱠᱥ, TDS ᱟᱨ ᱨᱤᱯᱷᱟᱱᱰ',
    lede='ᱡᱩᱫᱤ ᱥᱮᱨᱢᱟ ᱯᱩᱨᱟᱹ ᱟᱢ ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ (non-resident) ᱛᱟᱦᱮᱸ ᱠᱟᱛᱮ ᱵᱷᱟᱨᱚᱛ ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ ᱥᱮ ᱢᱤᱭᱩᱪᱩᱭᱟᱞ ᱯᱷᱟᱱᱰ ᱭᱩᱱᱤᱴ ᱟᱠᱷᱨᱤᱧ ᱠᱟᱫᱟᱢ, ᱞᱮᱠᱟᱱ ᱞᱮᱠᱟᱛᱮ ᱟᱢᱟᱜ ᱞᱟᱵᱷ, ᱮᱴᱟᱜ ᱵᱷᱟᱨᱚᱛ ᱟᱨᱡᱟᱣ ᱟᱨ TDS ᱥᱮᱞᱮᱫ ᱢᱮ᱾ ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱮᱠᱟᱛᱮ ᱴᱮᱠᱥ, ᱚᱛᱠᱟ ᱜᱮ ᱟᱨᱡᱟᱣ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ, ᱟᱨ ᱨᱤᱯᱷᱟᱱᱰ ᱧᱟᱢᱚᱜ ᱥᱮ ᱴᱮᱠᱥ ᱵᱟᱠᱤ ᱢᱮᱱᱟᱜ ᱚᱱᱟ ᱧᱮᱞᱚᱜᱼᱟ᱾',
    small=('ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ {ty}, ᱥᱮᱨᱢᱟ ᱯᱩᱨᱟᱹ ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱛᱟᱦᱮᱸᱠᱟᱱ ᱦᱚᱲ, ᱞᱟᱵᱷ ᱢᱟᱲᱟᱝ ᱜᱮ ᱴᱟᱠᱟ ᱨᱮ ᱦᱤᱥᱟᱹᱵᱽ ᱟᱠᱟᱱ, ᱟᱨ ᱴᱮᱠᱥ ᱪᱩᱠᱛᱤ (treaty) ᱨᱮᱭᱟᱜ ᱪᱮᱫ ᱦᱚᱸ ᱨᱟᱦᱟᱛ ᱵᱟᱹᱱᱩᱜ᱾ ᱥᱚᱨᱪᱟᱨᱡ (surcharge) ᱟᱨ 4% ᱥᱮᱥ (cess) ᱥᱮᱞᱮᱫ ᱢᱮᱱᱟᱜᱼᱟ᱾ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱷᱟ ᱫᱚ 60 ᱥᱮᱨᱢᱟ ᱠᱷᱚᱱ ᱠᱚᱢ ᱩᱢᱮᱨ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱨᱮᱭᱟᱜ᱾').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱪᱮᱛ ᱞᱮᱠᱟ ᱦᱤᱥᱟᱹᱵᱽ ᱦᱩᱭᱩᱜᱼᱟ', [
            ('ᱨᱮᱴ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱮᱠᱟ ᱜᱮ: ᱞᱤᱥᱴᱮᱰ ᱥᱮᱭᱟᱨ ᱟᱨ ᱤᱠᱣᱤᱴᱤ ᱯᱷᱟᱱᱰ ᱨᱮᱭᱟᱜ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ {st} (ᱫᱷᱟᱨᱟ 196); ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ ᱨᱮ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ {ex} ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱦᱟᱹᱴᱤᱧ ᱨᱮ {lt} (ᱫᱷᱟᱨᱟ 198); ᱮᱴᱟᱜ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ {lt} (ᱫᱷᱟᱨᱟ 197); ᱵᱟᱠᱤ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ ᱥᱞᱟᱵ ᱨᱮᱴ ᱨᱮ᱾').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ᱞᱟᱵᱷ ᱨᱮ ᱢᱩᱞ ᱪᱷᱩᱴ ᱵᱟᱹᱱᱩᱜ: ᱫᱷᱟᱨᱟ 196(2), 197(2) ᱟᱨ 198(3) ᱵᱟᱝ ᱵᱮᱵᱷᱟᱨᱟᱠᱟᱱ ᱢᱩᱞ ᱪᱷᱩᱴ ᱥᱤᱢᱟ ᱛᱮ ᱱᱚᱣᱟ ᱞᱟᱵᱷ ᱠᱟᱹᱢ ᱨᱮᱭᱟᱜ ᱥᱩᱵᱤᱫᱷᱟ “ᱨᱮᱡᱤᱰᱮᱱᱴ ᱦᱚᱲ ᱥᱮ ᱦᱤᱱᱫᱩ ᱵᱟᱝ ᱦᱟᱹᱴᱤᱧ ᱜᱷᱟᱨᱚᱧᱡᱽ” ᱜᱮ ᱮᱢᱚᱜ ᱠᱟᱱᱟ᱾',
            'ᱨᱤᱵᱮᱴ ᱵᱟᱹᱱᱩᱜ: ᱫᱷᱟᱨᱟ 156 “ᱵᱷᱟᱨᱚᱛ ᱨᱮ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱦᱚᱲ” ᱞᱟᱹᱜᱤᱫ ᱠᱟᱱᱟ, ᱚᱱᱟᱛᱮ ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱫᱚ ᱡᱟᱦᱟᱱ ᱨᱤᱡᱤᱢ ᱨᱮ ᱦᱚᱸ ᱱᱚᱣᱟ ᱵᱟᱭ ᱧᱟᱢᱟ᱾',
            'ᱢᱟᱨᱟᱝ ᱟᱨᱡᱟᱣ ᱨᱮ ᱥᱚᱨᱪᱟᱨᱡ (surcharge), ᱱᱚᱣᱟ ᱞᱟᱵᱷ ᱨᱮ ᱡᱚᱠᱷᱚᱱ ᱦᱚᱸ 15% ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱵᱟᱝ, ᱛᱟᱭᱚᱢ 4% ᱦᱚᱨᱢᱚ ᱟᱨ ᱯᱟᱹᱲᱷᱟᱣ ᱥᱮᱥ (cess)᱾',
            'TDS ᱴᱮᱠᱥ ᱠᱷᱚᱱ ᱠᱟᱴᱟᱣᱚᱜᱼᱟ᱾ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ TDS ᱠᱟᱴᱟᱣ ᱞᱮᱱ ᱠᱷᱟᱱ, ᱵᱟᱹᱲᱛᱤ ᱴᱟᱠᱟ ᱨᱤᱴᱟᱨᱱ (ITR-2) ᱚᱞ ᱛᱟᱭᱚᱢ ᱜᱮ ᱨᱩᱣᱟᱹᱲ ᱧᱟᱢᱚᱜᱼᱟ᱾',
        ]),
        ('ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱨᱮ TDS', [
            ('ᱯᱷᱟᱭᱱᱟᱱᱥ ᱮᱠᱴ, 2026, ᱯᱩᱭᱞᱩ ᱥᱤᱰᱩᱞ, ᱦᱟᱹᱴᱤᱧ II: ᱫᱷᱟᱨᱟ 196 ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ ᱨᱮ {st}, ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ ᱨᱮ {lt} (ᱫᱷᱟᱨᱟ 198 ᱞᱟᱵᱷ ᱨᱮ {ex} ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱨᱮ ᱜᱮ), NRO ᱥᱩᱫ ᱞᱮᱠᱟ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮ {top}, ᱥᱟᱶ ᱥᱚᱨᱪᱟᱨᱡ ᱟᱨ ᱥᱮᱥ᱾').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ᱡᱚᱛᱚ ᱮᱢᱤᱭᱟᱹ ᱫᱚ ᱟᱡᱟᱜ ᱮᱢ ᱨᱮ ᱜᱮ TDS ᱦᱤᱥᱟᱹᱵᱽᱟᱭ, ᱚᱱᱟᱛᱮ Form 168 (ᱢᱟᱨᱮ Form 26AS) ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱫᱚ ᱟᱢᱟᱜ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱠᱷᱚᱱ ᱮᱴᱟᱜ ᱦᱩᱭ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
        ]),
        ('ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱪᱮᱫ ᱵᱟᱝ ᱠᱟᱹᱢᱤᱭᱟ', [
            'ᱱᱚᱣᱟ ᱯᱚᱨᱛᱤ ᱞᱟᱵᱷ ᱮᱴᱟᱜ ᱮᱴᱟᱜ ᱵᱟᱝ ᱦᱤᱥᱟᱹᱵᱽᱟ: ᱥᱮᱭᱟᱨ ᱥᱮ ᱢᱤᱭᱩᱪᱩᱭᱟᱞ ᱯᱷᱟᱱᱰ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ, ᱥᱮ ᱟᱢᱟᱜ ᱵᱨᱳᱠᱟᱨ ᱨᱮᱭᱟᱜ ᱥᱴᱮᱴᱢᱮᱱᱴ ᱵᱮᱵᱷᱟᱨ ᱢᱮ, ᱟᱨ ᱱᱚᱸᱰᱮ ᱡᱚᱛᱚ ᱴᱟᱠᱟ ᱥᱮᱞᱮᱫ ᱢᱮ᱾',
            'ᱱᱚᱣᱟ ᱞᱟᱵᱷ ᱵᱤᱫᱮᱥ ᱴᱟᱠᱟ ᱨᱮ ᱵᱟᱝ ᱵᱚᱫᱚᱞᱟ᱾ ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱟᱹᱜᱤᱫ ᱵᱷᱟᱨᱚᱛ ᱠᱚᱢᱯᱟᱱᱤ ᱥᱮᱭᱟᱨ ᱨᱮᱭᱟᱜ ᱞᱟᱵᱷ, ᱞᱤᱥᱴᱮᱰ ᱤᱠᱣᱤᱴᱤ ᱥᱮᱭᱟᱨ ᱵᱟᱦᱨᱮ, ᱡᱟᱦᱟᱸ ᱵᱤᱫᱮᱥ ᱴᱟᱠᱟ ᱛᱮ ᱥᱮᱭᱟᱨ ᱠᱤᱨᱤᱧ ᱞᱮᱱᱟ ᱚᱱᱟ ᱨᱮ ᱜᱮ ᱦᱤᱥᱟᱹᱵᱽᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 72(6))᱾ ᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ ᱢᱤᱫ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱦᱤᱡᱩᱜ ᱠᱟᱱᱟ᱾',
            'ᱱᱚᱣᱟ ᱪᱮᱫ ᱦᱚᱸ ᱴᱮᱠᱥ ᱪᱩᱠᱛᱤ (treaty) ᱵᱟᱝ ᱞᱟᱹᱜᱩᱭᱟ; ᱟᱢᱟᱜ ᱫᱤᱥᱚᱢ ᱥᱟᱶ ᱪᱩᱠᱛᱤ ᱫᱚ ᱛᱤᱱᱟᱹᱜ ᱞᱟᱵᱷ ᱨᱮ ᱴᱮᱠᱥ ᱠᱟᱹᱢ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱞᱟᱹᱜᱤᱫ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱨᱤᱡᱤᱢ',
    'Non-residents can choose either. The new regime is the default':
        'ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱡᱟᱦᱟᱸ ᱜᱮ ᱵᱟᱪᱷᱟᱣ ᱫᱟᱲᱮᱭᱟᱜ ᱠᱚᱣᱟ᱾ ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱟᱡ ᱛᱮ ᱞᱟᱹᱜᱩᱜᱼᱟ',
    'Your gains in the year, after costs':
        'ᱥᱮᱨᱢᱟ ᱨᱮ ᱟᱢᱟᱜ ᱞᱟᱵᱷ, ᱠᱷᱚᱨᱚᱪ ᱠᱟᱴᱟᱣ ᱠᱟᱛᱮ',
    'Short-term gains: listed shares and equity funds':
        'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ: ᱞᱤᱥᱴᱮᱰ ᱥᱮᱭᱟᱨ ᱟᱨ ᱤᱠᱣᱤᱴᱤ ᱯᱷᱟᱱᱰ',
    'Long-term gains: listed shares and equity funds':
        'ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ: ᱞᱤᱥᱴᱮᱰ ᱥᱮᱭᱟᱨ ᱟᱨ ᱤᱠᱣᱤᱴᱤ ᱯᱷᱟᱱᱰ',
    'Short-term gains taxed at slab rates':
        'ᱥᱞᱟᱵ ᱨᱮᱴ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'ᱞᱚᱥ ᱫᱚ ᱢᱟᱭᱱᱟᱥ ᱪᱤᱱᱦᱟᱹ ᱥᱟᱶ ᱥᱮᱞᱮᱫ ᱢᱮ᱾ ᱞᱟᱵᱷ ᱫᱚ ᱟᱢᱟᱜ ᱵᱨᱳᱠᱟᱨ ᱥᱮ ᱯᱷᱟᱱᱰ ᱦᱟᱣᱩᱥ ᱨᱮᱭᱟᱜ ᱠᱮᱯᱤᱴᱟᱞ ᱜᱮᱱ ᱥᱴᱮᱴᱢᱮᱱᱴ ᱠᱷᱚᱱ ᱤᱫᱤ ᱢᱮ᱾',
    'Your other Indian income and TDS':
        'ᱟᱢᱟᱜ ᱮᱴᱟᱜ ᱵᱷᱟᱨᱚᱛ ᱟᱨᱡᱟᱣ ᱟᱨ TDS',
    'Other Indian income':
        'ᱮᱴᱟᱜ ᱵᱷᱟᱨᱚᱛ ᱟᱨᱡᱟᱣ',
    'TDS deducted in the year':
        'ᱥᱮᱨᱢᱟ ᱨᱮ ᱠᱟᱴᱟᱣᱟᱠᱟᱱ TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'ᱡᱚᱛᱚ, Form 168 (ᱢᱟᱨᱮ Form 26AS) ᱥᱮ ᱟᱢᱟᱜ AIS ᱠᱷᱚᱱ',
    'Advance or self-assessment tax paid':
        'ᱮᱢᱟᱠᱟᱱ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱥᱮ ᱟᱡ-ᱦᱤᱥᱟᱹᱵᱽ ᱴᱮᱠᱥ',
    'Losses from earlier years':
        'ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱞᱚᱥ',
    'Short-term loss brought forward':
        'ᱥᱟᱢᱟᱝ ᱤᱫᱤᱟᱠᱟᱱ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ',
    'Long-term loss brought forward':
        'ᱥᱟᱢᱟᱝ ᱤᱫᱤᱟᱠᱟᱱ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ',
    'Enter your gains to see the tax and the refund.':
        'ᱴᱮᱠᱥ ᱟᱨ ᱨᱤᱯᱷᱟᱱᱰ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱟᱢᱟᱜ ᱞᱟᱵᱷ ᱥᱮᱞᱮᱫ ᱢᱮ᱾',
    'Your tax and TDS':
        'ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱟᱨ TDS',
    'Work out the gain on each share sale':
        'ᱯᱚᱨᱛᱤ ᱥᱮᱭᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱨᱮᱭᱟᱜ ᱞᱟᱵᱷ ᱦᱤᱥᱟᱹᱵᱽ ᱢᱮ',
    'Work out the gain on each fund redemption':
        'ᱯᱚᱨᱛᱤ ᱯᱷᱟᱱᱰ ᱨᱤᱰᱮᱢᱯᱥᱚᱱ ᱨᱮᱭᱟᱜ ᱞᱟᱵᱷ ᱦᱤᱥᱟᱹᱵᱽ ᱢᱮ',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'ᱨᱤᱯᱷᱟᱱᱰ ᱥᱮ ᱵᱟᱠᱤ ᱴᱮᱠᱥ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ Form 168 (ᱢᱟᱨᱮ Form 26AS) ᱥᱮ AIS ᱠᱷᱚᱱ TDS ᱥᱮᱞᱮᱫ ᱢᱮ᱾',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>ᱟᱢᱟᱜ TDS ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱥᱟᱶ ᱴᱷᱤᱠ ᱥᱚᱢᱟᱱ</em>',
    'Your TDS covers your tax exactly':
        'ᱟᱢᱟᱜ TDS ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱥᱟᱶ ᱴᱷᱤᱠ ᱥᱚᱢᱟᱱ',
    'Short-term gains, listed shares and equity funds':
        'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ, ᱞᱤᱥᱴᱮᱰ ᱥᱮᱭᱟᱨ ᱟᱨ ᱤᱠᱣᱤᱴᱤ ᱯᱷᱟᱱᱰ',
    'Short-term gains at slab rates':
        'ᱥᱞᱟᱵ ᱨᱮᱴ ᱨᱮᱭᱟᱜ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ',
    'Long-term gains, listed shares and equity funds':
        'ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ, ᱞᱤᱥᱴᱮᱰ ᱥᱮᱭᱟᱨ ᱟᱨ ᱤᱠᱣᱤᱴᱤ ᱯᱷᱟᱱᱰ',
    'Of which tax-free':
        'ᱚᱱᱟ ᱠᱷᱚᱱ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ',
    'Tax as a non-resident':
        'ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱮᱠᱟᱛᱮ ᱴᱮᱠᱥ',
    'TDS and tax paid':
        'TDS ᱟᱨ ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ',
    'Balance to pay':
        'ᱮᱢ ᱞᱟᱹᱜᱤᱫ ᱵᱟᱠᱤ',
    'A resident with the same income would pay':
        'ᱚᱛᱠᱟ ᱜᱮ ᱟᱨᱡᱟᱣ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱮᱢᱚᱜ ᱴᱮᱠᱥ',
    'TDS on these gains at the Part II rates (estimate)':
        'ᱦᱟᱹᱴᱤᱧ II ᱨᱮᱭᱟᱜ ᱨᱮᱴ ᱨᱮ ᱱᱚᱣᱟ ᱞᱟᱵᱷ ᱨᱮ TDS (ᱟᱱᱫᱟᱡᱽ)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'ᱨᱤᱯᱷᱟᱱᱰ ᱫᱚ ᱨᱤᱴᱟᱨᱱ ᱛᱮ ᱜᱮ ᱧᱟᱢᱚᱜᱼᱟ: ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ITR-2 ᱚᱞ ᱢᱮ ᱟᱨ ᱡᱚᱛᱚ TDS Form 168 (ᱢᱟᱨᱮ Form 26AS) ᱨᱮ ᱧᱮᱞᱚᱜ ᱠᱟᱱᱟ ᱥᱮ ᱵᱟᱝ ᱧᱮᱞ ᱢᱮ᱾',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'ᱵᱟᱠᱤ ᱴᱮᱠᱥ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱞᱟᱦᱟ ᱟᱡ-ᱦᱤᱥᱟᱹᱵᱽ ᱴᱮᱠᱥ ᱞᱮᱠᱟᱛᱮ, ᱥᱮ ᱥᱮᱨᱢᱟ ᱵᱷᱤᱛᱨᱤ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱞᱮᱠᱟᱛᱮ ᱮᱢ ᱢᱮ: ᱞᱟᱦᱟᱣ ᱛᱮ ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ ᱨᱮ ᱥᱩᱫ ᱞᱟᱜᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾',
    'Losses set off':
        'ᱠᱟᱴᱟᱣᱟᱠᱟᱱ ᱞᱚᱥ',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ ᱡᱟᱦᱟᱱ ᱞᱟᱵᱷ ᱠᱷᱚᱱ ᱠᱟᱴᱟᱣᱚᱜᱼᱟ, ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ ᱠᱷᱚᱱ ᱜᱮ',
    'Other Indian income and short-term gains at slab rates':
        'ᱮᱴᱟᱜ ᱵᱷᱟᱨᱚᱛ ᱟᱨᱡᱟᱣ ᱟᱨ ᱥᱞᱟᱵ ᱨᱮᱴ ᱨᱮᱭᱟᱜ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ',
    'No rebate for a non-resident':
        'ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱟᱹᱜᱤᱫ ᱨᱤᱵᱮᱴ ᱵᱟᱹᱱᱩᱜ',
    'Tax-free long-term gains':
        'ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ',
    'Tax at special rates':
        'ᱟᱹᱰᱤ ᱨᱮᱴ ᱨᱮ ᱴᱮᱠᱥ',
    'On a larger income, capped on these gains':
        'ᱢᱟᱨᱟᱝ ᱟᱨᱡᱟᱣ ᱨᱮ, ᱱᱚᱣᱟ ᱞᱟᱵᱷ ᱨᱮ ᱥᱤᱢᱟ ᱥᱟᱶ',
    'Health and education cess':
        'ᱦᱚᱨᱢᱚ ᱟᱨ ᱯᱟᱹᱲᱷᱟᱣ ᱥᱮᱥ (cess)',
    'On the tax and surcharge':
        'ᱴᱮᱠᱥ ᱟᱨ ᱥᱚᱨᱪᱟᱨᱡ ᱨᱮ',
    'Less TDS and tax paid':
        'ᱠᱟᱴᱟᱣ: TDS ᱟᱨ ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'ᱞᱟᱵᱷ ᱫᱚ ᱟᱢ ᱡᱮᱞᱮᱠᱟ ᱥᱮᱞᱮᱫᱟ ᱚᱱᱠᱟ ᱜᱮ ᱴᱟᱠᱟ ᱨᱮ ᱤᱫᱤᱚᱜᱼᱟ᱾ ᱵᱷᱟᱨᱚᱛ ᱠᱚᱢᱯᱟᱱᱤ ᱥᱮᱭᱟᱨ ᱨᱮ ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱨᱮᱭᱟᱜ ᱞᱟᱵᱷ, ᱞᱤᱥᱴᱮᱰ ᱤᱠᱣᱤᱴᱤ ᱥᱮᱭᱟᱨ ᱵᱟᱦᱨᱮ, ᱯᱩᱭᱞᱩ ᱡᱟᱦᱟᱸ ᱵᱤᱫᱮᱥ ᱴᱟᱠᱟ ᱛᱮ ᱠᱤᱨᱤᱧ ᱞᱮᱱᱟ ᱚᱱᱟ ᱨᱮ ᱦᱤᱥᱟᱹᱵᱽᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 72(6)); ᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ ᱢᱤᱫ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱦᱤᱡᱩᱜ ᱠᱟᱱᱟ᱾',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 ᱪᱟᱸᱫᱚ ᱥᱮ ᱠᱚᱢ ᱫᱚᱦᱚᱭᱟᱠᱟᱱ, ᱟᱠᱷᱨᱤᱧ ᱨᱮ STT ᱮᱢᱟᱠᱟᱱ᱾ ᱴᱮᱠᱥ $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱫᱚᱦᱚᱭᱟᱠᱟᱱ, STT ᱮᱢᱟᱠᱟᱱ᱾ $3 ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱦᱟᱹᱴᱤᱧ ᱨᱮ $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'ᱟᱱ-ᱞᱤᱥᱴᱮᱰ ᱥᱮᱭᱟᱨ, ᱟᱨ ᱤᱠᱣᱤᱴᱤ ᱯᱷᱟᱱᱰ ᱵᱟᱦᱨᱮ ᱮᱴᱟᱜ ᱯᱷᱟᱱᱰ, $1 ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱫᱚᱦᱚᱭᱟᱠᱟᱱ᱾ ᱴᱮᱠᱥ $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ᱪᱟᱸᱫᱚ ᱥᱮ ᱠᱚᱢ ᱫᱚᱦᱚᱭᱟᱠᱟᱱ ᱟᱱ-ᱞᱤᱥᱴᱮᱰ ᱥᱮᱭᱟᱨ, ᱟᱨ $2 ᱠᱷᱚᱱ ᱠᱤᱨᱤᱧᱟᱠᱟᱱ ᱰᱮᱴ ᱯᱷᱟᱱᱰ'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO ᱥᱩᱫ, $1 ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ ᱵᱷᱟᱲᱟ, ᱰᱤᱵᱷᱤᱰᱮᱱᱰ'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱮᱠᱟᱛᱮ ᱟᱢᱟᱜ ᱴᱮᱠᱥ: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'TDS ᱨᱤᱯᱷᱟᱱᱰ ᱧᱟᱢᱚᱜ: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ᱱᱤᱛ ᱦᱚᱸ ᱮᱢ ᱞᱟᱹᱜᱤᱫ ᱵᱟᱠᱤ ᱴᱮᱠᱥ: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱮᱠᱟᱛᱮ ᱴᱮᱠᱥ: $1᱾ TDS ᱟᱨ ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ: $2᱾'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'ᱞᱟᱵᱷ ᱨᱮ ᱢᱩᱞ ᱪᱷᱩᱴ ᱵᱟᱹᱱᱩᱜ: ᱚᱛᱠᱟ ᱜᱮ ᱟᱨᱡᱟᱣ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱨᱮᱭᱟᱜ ᱱᱚᱣᱟ ᱞᱟᱵᱷ ᱠᱷᱚᱱ $1 ᱵᱟᱝ ᱵᱮᱵᱷᱟᱨᱟᱠᱟᱱ ᱢᱩᱞ ᱪᱷᱩᱴ ᱠᱟᱴᱟᱣᱚᱜ ᱠᱟᱱ ᱛᱟᱦᱮᱸᱭᱟ (ᱫᱷᱟᱨᱟ 196(2), 197(2) ᱟᱨ 198(3) “ᱨᱮᱡᱤᱰᱮᱱᱴ ᱦᱚᱲ ᱥᱮ ᱦᱤᱱᱫᱩ ᱵᱟᱝ ᱦᱟᱹᱴᱤᱧ ᱜᱷᱟᱨᱚᱧᱡᱽ” ᱞᱟᱹᱜᱤᱫ ᱜᱮ)᱾'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'ᱨᱤᱵᱮᱴ ᱵᱟᱹᱱᱩᱜ: ᱨᱮᱡᱤᱰᱮᱱᱴ ᱫᱚ ᱫᱷᱟᱨᱟ 156 ᱞᱟᱛᱟᱨ ᱨᱮ $1 ᱪᱷᱩᱴ ᱧᱟᱢ ᱠᱟᱱ ᱛᱟᱦᱮᱸᱭᱟ, ᱚᱱᱟ ᱫᱚ “ᱵᱷᱟᱨᱚᱛ ᱨᱮ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱦᱚᱲ” ᱞᱟᱹᱜᱤᱫ ᱜᱮ᱾'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'ᱦᱟᱹᱴᱤᱧ II ᱨᱮᱭᱟᱜ ᱨᱮᱴ ᱨᱮ ᱵᱨᱳᱠᱟᱨ ᱥᱮ ᱯᱷᱟᱱᱰ ᱦᱟᱣᱩᱥ ᱱᱚᱣᱟ ᱞᱟᱵᱷ ᱨᱮ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱞᱮᱠᱟᱛᱮ ᱯᱨᱟᱭ $1 TDS ᱠᱟᱴᱟᱣᱟᱭ᱾ ᱥᱟᱹᱨᱤ ᱛᱮ ᱡᱟᱦᱟᱸᱱᱟᱜ ᱠᱟᱴᱟᱣ ᱞᱮᱱᱟ ᱚᱱᱟ Form 168 (ᱢᱟᱨᱮ Form 26AS) ᱨᱮ ᱧᱮᱞᱚᱜᱼᱟ᱾'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'ᱵᱟᱠᱤ ᱞᱚᱥ: $1, ᱴᱷᱟᱹᱣᱠᱟᱹ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱵᱤᱪ ᱨᱤᱴᱟᱨᱱ ᱚᱞ ᱠᱷᱟᱱ ᱥᱟᱢᱟᱝ ᱤᱫᱤ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ᱾'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'ᱞᱤᱥᱴᱮᱰ ᱥᱮᱭᱟᱨ ᱟᱨ ᱤᱠᱣᱤᱴᱤ ᱯᱷᱟᱱᱰ ᱨᱮᱭᱟᱜ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ ᱨᱮᱭᱟᱜ ᱯᱩᱭᱞᱩ $1 (ᱫᱷᱟᱨᱟ 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ $1, ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ $2, ᱚᱱᱟ ᱨᱮ ᱢᱩᱞ ᱪᱷᱩᱴ ᱵᱟᱝ ᱠᱟᱴᱟᱣ ᱠᱟᱛᱮ'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 ᱞᱟᱹᱜᱤᱫ ᱵᱷᱟᱨᱚᱛ ᱥᱮᱭᱟᱨ ᱟᱨ ᱯᱷᱟᱱᱰ ᱨᱮ ᱱᱚᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱮᱠᱟᱛᱮ ᱤᱧᱟᱜ ᱴᱮᱠᱥ: $2᱾ TDS ᱟᱨ ᱮᱢᱟᱠᱟᱱ ᱴᱮᱠᱥ: $3᱾'),
]
