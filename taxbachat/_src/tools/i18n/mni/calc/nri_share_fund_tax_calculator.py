"""mni page mni/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' ꯂꯥꯈ')

PAGE = dict(
    name='ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯃ꯭ꯌꯨꯆꯨꯑꯦꯜ ꯐꯟꯗꯇ NRIꯒꯤ ꯇꯦꯛꯁ',
    title='ꯚꯥꯔꯠꯀꯤ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯃ꯭ꯌꯨꯆꯨꯑꯦꯜ ꯐꯟꯗꯇ NRIꯒꯤ ꯇꯦꯛꯁ: ꯇꯦꯛꯁ, TDS ꯑꯃꯁꯨꯡ ꯔꯤꯐꯟꯗ' + " | " + C.SITE_NAME,
    desc='NRI ꯑꯣꯏꯅ ꯚꯥꯔꯠꯀꯤ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯃ꯭ꯌꯨꯆꯨꯑꯦꯜ ꯐꯟꯗ ꯌꯣꯟꯈꯤꯕꯔꯥ? ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯀꯤ ꯇꯦꯛꯁ, ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯕꯦꯠ ꯀꯔꯤꯒꯤ ꯂꯩꯇꯕꯒꯦ, ꯑꯃꯁꯨꯡ TDSꯀꯤ ꯔꯤꯐꯟꯗ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    blurb='ꯚꯥꯔꯠꯀꯤ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯃ꯭ꯌꯨꯆꯨꯑꯦꯜ ꯐꯟꯗꯀꯤ ꯒꯦꯟꯗ ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯀꯤ ꯇꯦꯛꯁ, ꯒꯦꯟꯗ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯑꯃꯁꯨꯡ ꯔꯤꯕꯦꯠ ꯌꯥꯎꯗꯅ, TDSꯒ ꯆꯥꯡꯗꯝꯅꯗꯨꯅ: ꯅꯍꯥꯛꯀꯤ ꯔꯤꯐꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯂꯦꯃꯍꯧꯔꯤꯕ ꯇꯦꯛꯁ꯫',
    h1='ꯚꯥꯔꯠꯀꯤ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯃ꯭ꯌꯨꯆꯨꯑꯦꯜ ꯐꯟꯗꯇ NRIꯒꯤ ꯇꯦꯛꯁ: ꯇꯦꯛꯁ, TDS ꯑꯃꯁꯨꯡ ꯔꯤꯐꯟꯗ',
    lede='ꯆꯍꯤ ꯄꯨꯝꯕꯗ ꯅꯍꯥꯛ ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ (non-resident) ꯑꯣꯏꯔꯒ ꯚꯥꯔꯠꯀꯤ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯃ꯭ꯌꯨꯆꯨꯑꯦꯜ ꯐꯟꯗꯀꯤ ꯌꯨꯅꯤꯠ ꯌꯣꯟꯈꯤꯔꯕꯗꯤ, ꯃꯈꯜ ꯃꯈꯜ ꯇꯧꯅ ꯅꯍꯥꯛꯀꯤ ꯒꯦꯟ, ꯑꯇꯣꯞꯄ ꯚꯥꯔꯠꯀꯤ ꯏꯟꯀꯝ ꯑꯃꯁꯨꯡ TDS ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯅ ꯇꯦꯛꯁ, ꯃꯥꯟꯅꯕ ꯏꯟꯀꯝ ꯂꯩꯕ ꯔꯦꯁꯤꯗꯦꯟꯠꯀꯤ ꯇꯦꯛꯁ, ꯑꯃꯁꯨꯡ ꯔꯤꯐꯟꯗ ꯐꯪꯒꯗ꯭ꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯇꯦꯛꯁ ꯂꯦꯃꯍꯧꯔꯤꯕꯔꯥ ꯐꯉꯒꯅꯤ꯫',
    small=('ꯇꯦꯛꯁ ꯆꯍꯤ {ty}, ꯆꯍꯤ ꯄꯨꯝꯕꯗ ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯔꯕ ꯃꯤꯑꯣꯏ ꯑꯃ, ꯒꯦꯟ ꯃꯃꯥꯡꯗꯒꯤ ꯔꯨꯄꯤꯗ ꯊꯤꯔꯕ, ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯇ꯭ꯔꯤꯇꯤ (treaty)ꯒꯤ ꯔꯤꯂꯤꯐ ꯂꯩꯇꯦ꯫ ꯁꯔꯆꯥꯔꯖ (surcharge) ꯑꯃꯁꯨꯡ 4% ꯁꯦꯁ (cess) ꯌꯥꯎꯔꯤ꯫ ꯔꯦꯁꯤꯗꯦꯟꯠꯀꯤ ꯃꯁꯤꯡ ꯑꯁꯤ ꯆꯍꯤ 60ꯗꯒꯤ ꯅꯦꯝꯕ ꯔꯦꯁꯤꯗꯦꯟꯠꯀꯤꯅꯤ꯫').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯀꯤ ꯇꯦꯛꯁ ꯀꯔꯝꯅ ꯊꯤꯕꯒꯦ', [
            ('ꯔꯦꯠ ꯔꯦꯁꯤꯗꯦꯟꯠꯀꯤꯒꯨꯝꯕꯃꯛ: ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗꯀꯤ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ {st} (ꯁꯦꯛꯁꯟ 196); ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟꯗ ꯆꯍꯤꯒꯤ {ex}ꯗꯒꯤ ꯍꯦꯟꯕ ꯁꯔꯨꯛꯇ {lt} (ꯁꯦꯛꯁꯟ 198); ꯑꯇꯣꯞꯄ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ {lt} (ꯁꯦꯛꯁꯟ 197); ꯂꯦꯝꯂꯤꯕ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ꯫').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ꯒꯦꯟꯗ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯂꯩꯇꯦ: ꯁꯦꯛꯁꯟ 196(2), 197(2) ꯑꯃꯁꯨꯡ 198(3)ꯅ ꯁꯤꯖꯤꯟꯅꯗꯔꯤꯕ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟꯅ ꯒꯦꯟ ꯑꯁꯤ ꯍꯟꯊꯍꯟꯕꯒꯤ ꯈꯨꯗꯣꯡꯆꯥꯕ “ꯔꯦꯁꯤꯗꯦꯟꯠ ꯃꯤꯑꯣꯏ ꯅꯠꯇ꯭ꯔꯒ ꯍꯤꯟꯗꯨ ꯑꯅꯤꯕ ꯌꯥꯗꯕ ꯏꯃꯨꯡ”ꯗ ꯈꯛ ꯄꯤ꯫',
            'ꯔꯤꯕꯦꯠ ꯂꯩꯇꯦ: ꯁꯦꯛꯁꯟ 156 “ꯚꯥꯔꯠꯇ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯕ ꯃꯤꯑꯣꯏ”ꯒꯤꯗꯃꯛꯅꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯅ ꯀꯔꯤꯒꯨꯝꯕ ꯔꯦꯖꯤꯝ ꯑꯃꯗꯁꯨ ꯐꯪꯗꯦ꯫',
            'ꯑꯆꯧꯕ ꯏꯟꯀꯝꯗ ꯁꯔꯆꯥꯔꯖ (surcharge), ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡꯗ ꯀꯩꯗꯧꯉꯩꯗꯁꯨ 15%ꯗꯒꯤ ꯍꯦꯟꯗꯦ, ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ 4% ꯍꯦꯜꯊ ꯑꯃꯁꯨꯡ ꯑꯦꯗꯨꯀꯦꯁꯟ ꯁꯦꯁ (cess)꯫',
            'TDS ꯇꯦꯛꯁꯇꯒꯤ ꯀꯛꯊꯣꯀꯏ꯫ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯇꯒꯤ ꯍꯦꯟꯅ TDS ꯀꯛꯂꯕꯗꯤ, ꯍꯦꯟꯕ ꯁꯦꯜ ꯑꯗꯨ ꯔꯤꯇꯔꯟ (ITR-2) ꯐꯥꯏꯜ ꯇꯧꯔꯕꯗꯤ ꯈꯛ ꯍꯜꯂꯛꯀꯅꯤ꯫',
        ]),
        ('ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯇ TDS', [
            ('ꯐꯥꯏꯅꯥꯟꯁ ꯑꯦꯛꯠ, 2026, ꯑꯍꯥꯅꯕ ꯁꯦꯗ꯭ꯌꯨꯜ, ꯁꯔꯨꯛ II: ꯁꯦꯛꯁꯟ 196ꯒꯤ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟꯗ {st}, ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟꯗ {lt} (ꯁꯦꯛꯁꯟ 198ꯒꯤ ꯒꯦꯟꯗ {ex}ꯗꯒꯤ ꯍꯦꯟꯕꯗ ꯈꯛ), NRO ꯏꯟꯇꯔꯦꯁꯠꯒꯨꯝꯕ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯗ {top}, ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯁꯦꯁꯒ ꯂꯣꯌꯅꯅ꯫').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ꯁꯦꯜ ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛꯅ ꯃꯁꯥꯒꯤ ꯄꯦꯃꯦꯟꯠꯇ ꯈꯛ TDS ꯊꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ Form 168 (ꯑꯔꯤꯕ Form 26AS)ꯒꯤ ꯑꯄꯨꯟꯕ ꯃꯁꯤꯡ ꯅꯍꯥꯛꯀꯤ ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁꯇꯒꯤ ꯇꯣꯉꯥꯟꯕ ꯑꯣꯏꯕ ꯌꯥꯏ꯫',
        ]),
        ('ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯇꯧꯗꯕ', [
            'ꯃꯁꯤꯅ ꯒꯦꯟ ꯈꯨꯗꯤꯡꯃꯛ ꯇꯣꯉꯥꯟꯅ ꯊꯤꯗꯦ: ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯃ꯭ꯌꯨꯆꯨꯑꯦꯜ ꯐꯟꯗ ꯀꯦꯜꯀꯨꯂꯦꯇꯔ, ꯅꯠꯇ꯭ꯔꯒ ꯅꯍꯥꯛꯀꯤ ꯕ꯭ꯔꯣꯀꯔꯒꯤ ꯁ꯭ꯇꯦꯇꯃꯦꯟꯠ ꯁꯤꯖꯤꯟꯅꯕꯤꯌꯨ, ꯑꯃꯁꯨꯡ ꯃꯐꯝ ꯑꯁꯤꯗ ꯑꯄꯨꯟꯕ ꯁꯦꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
            'ꯃꯁꯤꯅ ꯒꯦꯟ ꯃꯄꯥꯟ ꯂꯝꯒꯤ ꯀꯔꯦꯟꯁꯤꯗ ꯍꯣꯡꯗꯣꯛꯇꯦ꯫ ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯀꯤꯗꯃꯛ ꯚꯥꯔꯠꯀꯤ ꯀꯝꯄꯅꯤꯒꯤ ꯁꯦꯌꯔꯗ ꯒꯦꯟ, ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯏꯛꯋꯤꯇꯤ ꯁꯦꯌꯔ ꯅꯠꯇꯕ, ꯁꯦꯌꯔ ꯂꯩꯅꯕ ꯁꯤꯖꯤꯟꯅꯈꯤꯕ ꯃꯄꯥꯟ ꯂꯝꯒꯤ ꯀꯔꯦꯟꯁꯤ ꯑꯗꯨꯃꯛꯇ ꯊꯤ (ꯁꯦꯛꯁꯟ 72(6))꯫ ꯃꯗꯨꯒꯤꯗꯃꯛ ꯀꯦꯜꯀꯨꯂꯦꯇꯔ ꯑꯃ ꯂꯥꯛꯀꯗꯕꯅꯤ꯫',
            'ꯃꯁꯤꯅ ꯇꯦꯛꯁ ꯇ꯭ꯔꯤꯇꯤ (treaty) ꯑꯃꯠꯇ ꯁꯤꯖꯤꯟꯅꯗꯦ; ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕꯥꯛꯀꯥ ꯂꯣꯌꯅꯕ ꯇ꯭ꯔꯤꯇꯤꯅ ꯈꯔꯥ ꯒꯦꯟꯗ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯅꯕ ꯌꯥꯏ꯫',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'ꯆꯍꯤ ꯑꯁꯤꯒꯤꯗꯃꯛ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯔꯦꯖꯤꯝ',
    'Non-residents can choose either. The new regime is the default':
        'ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯅ ꯀꯔꯤꯒꯨꯝꯕ ꯑꯃ ꯈꯅꯕ ꯌꯥꯏ꯫ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ ꯃꯁꯥꯃꯛ ꯁꯤꯖꯤꯟꯅꯕꯅꯤ',
    'Your gains in the year, after costs':
        'ꯆꯍꯤꯗ ꯅꯍꯥꯛꯀꯤ ꯒꯦꯟ, ꯁꯦꯜ ꯊꯥꯗꯣꯀꯈꯤꯕ ꯀꯛꯊꯣꯛꯇꯨꯅ',
    'Short-term gains: listed shares and equity funds':
        'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ: ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗ',
    'Long-term gains: listed shares and equity funds':
        'ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ: ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗ',
    'Short-term gains taxed at slab rates':
        'ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤꯕ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'ꯃꯡꯕ ꯑꯗꯨ ꯃꯥꯏꯅꯁ ꯈꯣꯡꯖꯦꯜꯒ ꯂꯣꯌꯅꯅ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯒꯦꯟ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯕ꯭ꯔꯣꯀꯔ ꯅꯠꯇ꯭ꯔꯒ ꯐꯟꯗ ꯍꯥꯎꯁꯀꯤ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ ꯁ꯭ꯇꯦꯇꯃꯦꯟꯠꯇꯒꯤ ꯂꯧꯕꯤꯌꯨ꯫',
    'Your other Indian income and TDS':
        'ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯚꯥꯔꯠꯀꯤ ꯏꯟꯀꯝ ꯑꯃꯁꯨꯡ TDS',
    'Other Indian income':
        'ꯑꯇꯣꯞꯄ ꯚꯥꯔꯠꯀꯤ ꯏꯟꯀꯝ',
    'TDS deducted in the year':
        'ꯆꯍꯤꯗ ꯀꯛꯈꯤꯕ TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'ꯄꯨꯝꯅꯃꯛ, Form 168 (ꯑꯔꯤꯕ Form 26AS) ꯅꯠꯇ꯭ꯔꯒ ꯅꯍꯥꯛꯀꯤ AISꯇꯒꯤ',
    'Advance or self-assessment tax paid':
        'ꯄꯤꯈꯤꯕ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯜꯐ-ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯇꯦꯛꯁ',
    'Losses from earlier years':
        'ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤꯁꯤꯡꯒꯤ ꯃꯡꯕ',
    'Short-term loss brought forward':
        'ꯃꯃꯡꯗꯒꯤ ꯄꯨꯔꯛꯂꯕ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯃꯡꯕ',
    'Long-term loss brought forward':
        'ꯃꯃꯡꯗꯒꯤ ꯄꯨꯔꯛꯂꯕ ꯂꯣꯡ-ꯇꯔꯝ ꯃꯡꯕ',
    'Enter your gains to see the tax and the refund.':
        'ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯔꯤꯐꯟꯗ ꯌꯦꯡꯅꯕ ꯅꯍꯥꯛꯀꯤ ꯒꯦꯟ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'Your tax and TDS':
        'ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ TDS',
    'Work out the gain on each share sale':
        'ꯁꯦꯌꯔ ꯌꯣꯟꯕ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯒꯦꯟ ꯊꯤꯕꯤꯌꯨ',
    'Work out the gain on each fund redemption':
        'ꯐꯟꯗ ꯔꯤꯗꯦꯝꯄꯁꯟ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯒꯦꯟ ꯊꯤꯕꯤꯌꯨ',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'ꯔꯤꯐꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯂꯦꯃꯍꯧꯔꯤꯕ ꯇꯦꯛꯁ ꯌꯦꯡꯅꯕ Form 168 (ꯑꯔꯤꯕ Form 26AS) ꯅꯠꯇ꯭ꯔꯒ AISꯇꯒꯤ TDS ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>ꯅꯍꯥꯛꯀꯤ TDS ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯒ ꯆꯞ ꯃꯥꯟꯅꯩ</em>',
    'Your TDS covers your tax exactly':
        'ꯅꯍꯥꯛꯀꯤ TDS ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯒ ꯆꯞ ꯃꯥꯟꯅꯩ',
    'Short-term gains, listed shares and equity funds':
        'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ, ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗ',
    'Short-term gains at slab rates':
        'ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯀꯤ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ',
    'Long-term gains, listed shares and equity funds':
        'ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ, ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗ',
    'Of which tax-free':
        'ꯃꯁꯤꯒꯤ ꯃꯅꯨꯡꯗ ꯇꯦꯛꯁ ꯂꯩꯇꯕ',
    'Tax as a non-resident':
        'ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯅ ꯇꯦꯛꯁ',
    'TDS and tax paid':
        'TDS ꯑꯃꯁꯨꯡ ꯄꯤꯈꯤꯕ ꯇꯦꯛꯁ',
    'Balance to pay':
        'ꯄꯤꯒꯗꯕ ꯂꯦꯃꯍꯧꯔꯤꯕ',
    'A resident with the same income would pay':
        'ꯃꯥꯟꯅꯕ ꯏꯟꯀꯝ ꯂꯩꯕ ꯔꯦꯁꯤꯗꯦꯟꯠꯅ ꯄꯤꯒꯗꯕ ꯇꯦꯛꯁ',
    'TDS on these gains at the Part II rates (estimate)':
        'ꯁꯔꯨꯛ IIꯒꯤ ꯔꯦꯠꯇ ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡꯗ TDS (ꯈꯟꯅꯕ)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'ꯔꯤꯐꯟꯗ ꯔꯤꯇꯔꯟꯒꯤ ꯈꯨꯠꯊꯥꯡꯗ ꯈꯛ ꯐꯪꯏ: ꯆꯍꯤꯒꯤ ITR-2 ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ ꯑꯃꯁꯨꯡ TDS ꯄꯨꯝꯅꯃꯛ Form 168 (ꯑꯔꯤꯕ Form 26AS)ꯗ ꯎꯔꯤꯕꯔꯥ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'ꯂꯦꯃꯍꯧꯔꯤꯕ ꯇꯦꯛꯁ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯗ꯭ꯔꯤꯉꯩꯗ ꯁꯦꯜꯐ-ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯇꯦꯛꯁ ꯑꯣꯏꯅ, ꯅꯠꯇ꯭ꯔꯒ ꯆꯍꯤꯒꯤ ꯃꯅꯨꯡꯗ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯑꯣꯏꯅ ꯄꯤꯕꯤꯌꯨ: ꯊꯦꯡꯅꯅ ꯄꯤꯔꯕ ꯇꯦꯛꯁꯇ ꯏꯟꯇꯔꯦꯁꯠ ꯂꯩꯕ ꯌꯥꯏ꯫',
    'Losses set off':
        'ꯃꯡꯕ ꯀꯛꯊꯣꯛꯄ',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯃꯡꯕ ꯀꯔꯤ ꯒꯦꯟꯗꯒꯤꯁꯨ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯏ, ꯂꯣꯡ-ꯇꯔꯝ ꯃꯡꯕ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟꯗꯒꯤ ꯈꯛ',
    'Other Indian income and short-term gains at slab rates':
        'ꯑꯇꯣꯞꯄ ꯚꯥꯔꯠꯀꯤ ꯏꯟꯀꯝ ꯑꯃꯁꯨꯡ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯀꯤ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ',
    'No rebate for a non-resident':
        'ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯇ ꯔꯤꯕꯦꯠ ꯂꯩꯇꯦ',
    'Tax-free long-term gains':
        'ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ',
    'Tax at special rates':
        'ꯑꯈꯟꯅꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ',
    'On a larger income, capped on these gains':
        'ꯑꯆꯧꯕ ꯏꯟꯀꯝꯗ, ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡꯗ ꯉꯝꯈꯩꯒ ꯂꯣꯌꯅꯅ',
    'Health and education cess':
        'ꯍꯦꯜꯊ ꯑꯃꯁꯨꯡ ꯑꯦꯗꯨꯀꯦꯁꯟ ꯁꯦꯁ (cess)',
    'On the tax and surcharge':
        'ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯁꯔꯆꯥꯔꯖꯗ',
    'Less TDS and tax paid':
        'ꯀꯛꯊꯣꯀꯎ: TDS ꯑꯃꯁꯨꯡ ꯄꯤꯈꯤꯕ ꯇꯦꯛꯁ',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'ꯒꯦꯟ ꯑꯗꯨ ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕꯒꯨꯝꯅ ꯔꯨꯄꯤꯗ ꯂꯧꯏ꯫ ꯚꯥꯔꯠꯀꯤ ꯀꯝꯄꯅꯤꯒꯤ ꯁꯦꯌꯔꯗ ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯀꯤ ꯒꯦꯟ, ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯏꯛꯋꯤꯇꯤ ꯁꯦꯌꯔ ꯅꯠꯇꯕ, ꯑꯍꯥꯅꯕꯗ ꯂꯩꯅꯕ ꯁꯤꯖꯤꯟꯅꯈꯤꯕ ꯃꯄꯥꯟ ꯂꯝꯒꯤ ꯀꯔꯦꯟꯁꯤꯗ ꯊꯤ (ꯁꯦꯛꯁꯟ 72(6)); ꯃꯗꯨꯒꯤꯗꯃꯛ ꯀꯦꯜꯀꯨꯂꯦꯇꯔ ꯑꯃ ꯂꯥꯛꯀꯗꯕꯅꯤ꯫',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     'ꯊꯥ $1 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ ꯊꯝꯈꯤꯕ, ꯌꯣꯟꯕꯗ STT ꯄꯤꯈꯤꯕ꯫ ꯇꯦꯛꯁ $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     'ꯊꯥ $1ꯗꯒꯤ ꯍꯦꯟꯅ ꯊꯝꯈꯤꯕ, STT ꯄꯤꯈꯤꯕ꯫ $3ꯗꯒꯤ ꯍꯦꯟꯕ ꯁꯔꯨꯛꯇ $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ ꯁꯦꯌꯔ, ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗ ꯅꯠꯇꯕ ꯑꯇꯣꯞꯄ ꯐꯟꯗ, ꯊꯥ $1ꯗꯒꯤ ꯍꯦꯟꯅ ꯊꯝꯈꯤꯕ꯫ ꯇꯦꯛꯁ $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'ꯊꯥ $1 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ ꯊꯝꯈꯤꯕ ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ ꯁꯦꯌꯔ, ꯑꯃꯁꯨꯡ $2ꯗꯒꯤ ꯂꯩꯈꯤꯕ ꯗꯦꯠ ꯐꯟꯗ'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO ꯏꯟꯇꯔꯦꯁꯠ, $1 ꯀꯛꯊꯣꯛꯂꯕꯒꯤ ꯃꯇꯨꯡꯒꯤ ꯚꯥꯔꯥ, ꯗꯤꯚꯤꯗꯦꯟꯗ'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯅ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ꯐꯪꯒꯗꯕ TDS ꯔꯤꯐꯟꯗ: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯄꯤꯒꯗꯕ ꯇꯦꯛꯁ: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯅ ꯇꯦꯛꯁ: $1꯫ TDS ꯑꯃꯁꯨꯡ ꯄꯤꯈꯤꯕ ꯇꯦꯛꯁ: $2꯫'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'ꯒꯦꯟꯗ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯂꯩꯇꯦ: ꯃꯥꯟꯅꯕ ꯏꯟꯀꯝ ꯂꯩꯕ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯃꯒꯤ ꯒꯦꯟ ꯑꯁꯤꯗꯒꯤ ꯁꯤꯖꯤꯟꯅꯗꯔꯤꯕ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ $1 ꯀꯛꯊꯣꯛꯀꯗꯧꯔꯝꯃꯤ (ꯁꯦꯛꯁꯟ 196(2), 197(2) ꯑꯃꯁꯨꯡ 198(3) “ꯔꯦꯁꯤꯗꯦꯟꯠ ꯃꯤꯑꯣꯏ ꯅꯠꯇ꯭ꯔꯒ ꯍꯤꯟꯗꯨ ꯑꯅꯤꯕ ꯌꯥꯗꯕ ꯏꯃꯨꯡ”ꯒꯤꯗꯃꯛ ꯈꯛꯅꯤ)꯫'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'ꯔꯤꯕꯦꯠ ꯂꯩꯇꯦ: ꯔꯦꯁꯤꯗꯦꯟꯠꯅ ꯁꯦꯛꯁꯟ 156ꯒꯤ ꯃꯈꯥꯗ $1 ꯐꯪꯒꯗꯧꯔꯝꯃꯤ, ꯃꯁꯤ “ꯚꯥꯔꯠꯇ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯕ ꯃꯤꯑꯣꯏ”ꯒꯤꯗꯃꯛ ꯈꯛꯅꯤ꯫'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'ꯁꯔꯨꯛ IIꯒꯤ ꯔꯦꯠꯇ ꯕ꯭ꯔꯣꯀꯔ ꯅꯠꯇ꯭ꯔꯒ ꯐꯟꯗ ꯍꯥꯎꯁꯅ ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡꯗ ꯃꯍꯧꯁꯥꯅ $1 ꯃꯇꯨꯡ ꯏꯟꯅ TDS ꯀꯛꯀꯅꯤ꯫ ꯑꯁꯦꯡꯕꯗ ꯀꯌꯥ ꯀꯛꯈꯤꯕꯒꯦ ꯍꯥꯌꯕꯗꯨ Form 168 (ꯑꯔꯤꯕ Form 26AS)ꯗ ꯎꯏ꯫'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'ꯂꯦꯃꯍꯧꯔꯤꯕ ꯃꯡꯕ: $1, ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯔꯕꯗꯤ ꯃꯃꯥꯡꯗ ꯄꯨꯕ ꯌꯥꯏ꯫'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗꯀꯤ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟꯒꯤ ꯑꯍꯥꯅꯕ $1 (ꯁꯦꯛꯁꯟ 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ $1, ꯂꯣꯡ-ꯇꯔꯝ $2, ꯃꯈꯣꯌꯗ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯀꯛꯊꯣꯛꯇꯅ'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1ꯒꯤꯗꯃꯛ ꯚꯥꯔꯠꯀꯤ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯐꯟꯗꯇ ꯅꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯅ ꯑꯩꯒꯤ ꯇꯦꯛꯁ: $2꯫ TDS ꯑꯃꯁꯨꯡ ꯄꯤꯈꯤꯕ ꯇꯦꯛꯁ: $3꯫'),
]
