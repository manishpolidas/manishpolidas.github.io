"""mni page mni/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='ꯕꯤꯖꯤꯅꯦꯁ ꯑꯦꯁꯦꯠ ꯌꯣꯟꯕ ꯑꯃꯁꯨꯡ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ',
    title='ꯕꯤꯖꯤꯅꯦꯁ ꯑꯦꯁꯦꯠ ꯌꯣꯟꯕ: ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ, ꯑꯔꯣꯏꯕ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ' + " | " + C.SITE_NAME,
    desc='ꯕꯤꯖꯤꯅꯦꯁ ꯑꯦꯁꯦꯠꯀꯤ ꯕ꯭ꯂꯣꯛꯇ 2026-27ꯒꯤ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ, ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯒꯤ ꯏꯔꯕ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯕꯗ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ, ꯁꯦꯛꯁꯟ 74 ꯃꯇꯨꯡ ꯏꯟꯅ꯫',
    blurb='ꯕꯤꯖꯤꯅꯦꯁꯇ ꯁꯤꯖꯤꯟꯅꯈꯤꯕ ꯃꯦꯁꯤꯟ, ꯀꯥꯔ ꯅꯠꯇ꯭ꯔꯒ ꯀꯝꯞꯌꯨꯇꯔ ꯌꯣꯟꯕ ꯃꯇꯃꯗ ꯆꯍꯤꯒꯤ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ, ꯕ꯭ꯂꯣꯛꯀꯤ ꯑꯔꯣꯏꯕ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ꯫',
    h1='ꯕꯤꯖꯤꯅꯦꯁ ꯑꯦꯁꯦꯠ ꯌꯣꯟꯕ ꯑꯃꯁꯨꯡ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ',
    lede='ꯆꯍꯤꯒꯤ ꯍꯧꯔꯛꯐꯃꯗ ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜ, ꯅꯍꯥꯛꯅ ꯀꯔꯤ ꯂꯩꯈꯤꯕꯒꯦ ꯑꯃꯁꯨꯡ ꯀꯗꯥꯏꯗꯒꯤ ꯁꯤꯖꯤꯟꯅꯔꯤꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯀꯔꯤ ꯌꯣꯟꯈꯤꯕꯒꯦ ꯍꯥꯞꯄꯤꯌꯨ꯫ ꯆꯍꯤꯒꯤ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ, ꯃꯊꯪꯒꯤ ꯆꯍꯤꯗ ꯆꯠꯂꯤꯕ ꯃꯃꯜ, ꯑꯃꯁꯨꯡ ꯌꯣꯟꯕꯗ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ ꯅꯠꯇ꯭ꯔꯒ ꯃꯡꯕ ꯎꯒꯅꯤ꯫',
    small='ꯕ꯭ꯂꯣꯛ ꯑꯃ, ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27, ꯃꯔꯨꯑꯣꯏꯕ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯈꯛꯇꯃꯛ (ꯍꯦꯅꯒꯠꯂꯕ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯅꯠꯇꯦ), ꯑꯦꯁꯦꯠ ꯕꯤꯖꯤꯅꯦꯁꯇ ꯈꯛꯇꯃꯛ ꯁꯤꯖꯤꯟꯅꯕ, ꯑꯃꯁꯨꯡ ꯕꯤꯖꯤꯅꯦꯁ ꯑꯁꯤ ꯍꯤꯁꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛꯇ ꯆꯠꯂꯤ, ꯂꯧꯕ ꯇꯦꯛꯁ (presumptive tax)ꯇ ꯅꯠꯇꯦ꯫ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯆꯍꯤꯒꯤ ꯄ꯭ꯔꯐꯤꯠ ꯐꯥꯎꯕ ꯈꯛꯇꯃꯛ (ꯁꯦꯛꯁꯟ 33(11))꯫' + ' ' + SHORT,
    secs=[
        ('ꯃꯁꯤ ꯀꯔꯝꯅ ꯊꯕꯛ ꯇꯧꯕꯒꯦ', [
            'ꯃꯈꯜ ꯑꯃꯒꯤ ꯑꯦꯁꯦꯠꯁꯤꯡ ꯄꯨꯟꯁꯤꯟꯗꯨꯅ ꯕ꯭ꯂꯣꯛ ꯑꯃ ꯑꯣꯏꯏ, ꯃꯁꯤꯒꯤ ꯏꯔꯕ ꯃꯃꯜꯗ ꯃꯁꯤꯒꯤ ꯔꯦꯠꯇ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯐꯪꯏ (ꯁꯦꯛꯁꯟ 33(3), ꯔꯨꯜ 25 ꯑꯃꯁꯨꯡ Appendix I)꯫ ꯆꯍꯤꯗ ꯂꯩꯈꯤꯕ ꯑꯃꯁꯨꯡ ꯅꯨꯃꯤꯠ {d}ꯗꯒꯤ ꯍꯟꯊꯅ ꯁꯤꯖꯤꯟꯅꯈꯤꯕ ꯑꯦꯁꯦꯠꯅ ꯆꯍꯤ ꯑꯗꯨꯗ ꯇꯪꯈꯥꯏ ꯔꯦꯠ ꯐꯪꯏ (ꯁꯦꯛꯁꯟ 33(4))꯫'.format(d=_R['halfDays']),
            'ꯌꯣꯟꯕ ꯃꯃꯜ, ꯁ꯭ꯀ꯭ꯔꯦꯞ ꯃꯃꯜ ꯌꯥꯎꯅ, ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯤ, ꯑꯗꯨꯕꯨ ꯁꯨꯟꯅꯗꯒꯤ ꯃꯈꯥ ꯅꯠꯇꯦ (ꯁꯦꯛꯁꯟ 41(1)(c))꯫ ꯑꯩꯈꯣꯌꯅ ꯃꯁꯤ ꯑꯍꯥꯅꯕꯗ ꯃꯄꯨꯡ ꯐꯥꯕ ꯔꯦꯠꯀꯤ ꯃꯃꯜꯗꯒꯤ, ꯃꯇꯨꯡꯗ ꯇꯪꯈꯥꯏ ꯔꯦꯠꯀꯤ ꯑꯦꯁꯦꯠꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯤ, ꯔꯤꯇꯔꯟꯒꯤ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯁꯦꯗ꯭ꯌꯨꯂꯗ ꯇꯧꯔꯛꯂꯤꯕꯒꯨꯝꯅ; ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯄꯥꯎꯇꯥꯛ ꯄꯤꯕ ꯃꯤꯑꯣꯏꯗ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
            'ꯌꯣꯟꯕ ꯃꯃꯜ ꯍꯧꯔꯛꯐꯃꯒꯤ ꯃꯃꯜ, ꯆꯍꯤꯗ ꯂꯩꯈꯤꯕ ꯑꯦꯁꯦꯠ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯕꯒꯤ ꯈꯔꯆ ꯄꯨꯟꯁꯤꯟꯕꯗꯒꯤ ꯍꯦꯟꯒꯠꯂꯕꯗꯤ, ꯍꯦꯟꯒꯠꯂꯤꯕ ꯑꯗꯨ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟꯅꯤ, ꯑꯦꯁꯦꯠ ꯀꯌꯥ ꯌꯥꯝꯅ ꯁꯥꯡꯅ ꯊꯃꯈꯤꯔꯕꯁꯨ (ꯁꯦꯛꯁꯟ 74(2))꯫',
            'ꯕ꯭ꯂꯣꯛꯀꯤ ꯑꯦꯁꯦꯠ ꯄꯨꯝꯅꯃꯛ ꯌꯣꯟꯂꯕꯗꯤ ꯆꯍꯤ ꯑꯗꯨꯗ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯂꯩꯇꯦ: ꯌꯣꯟꯕ ꯃꯃꯜꯗꯒꯤ ꯌꯣꯟꯕꯒꯤ ꯈꯔꯆ, ꯍꯧꯔꯛꯐꯃꯒꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯆꯍꯤꯒꯤ ꯂꯩꯕ ꯀꯛꯊꯣꯛꯂꯕ ꯃꯇꯨꯡꯗ ꯂꯦꯃꯍꯧꯔꯤꯕ ꯑꯗꯨ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ ꯅꯠꯇ꯭ꯔꯒ ꯃꯡꯕꯅꯤ (ꯁꯦꯛꯁꯟ 74(3))꯫',
        ]),
        ('ꯋꯥꯍꯪꯁꯤꯡ', [
            'ꯆꯍꯤ ꯇꯔꯥ ꯁꯤꯖꯤꯟꯅꯈꯤꯕ ꯃꯦꯁꯤꯟ ꯀꯔꯤꯒꯤ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯑꯦꯁꯦꯠꯅꯣ? ꯁꯦꯛꯁꯟ 74ꯅ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯐꯪꯂꯕ ꯑꯦꯁꯦꯠꯀꯤ ꯕ꯭ꯂꯣꯛꯇ ꯒꯦꯟ ꯈꯨꯗꯤꯡꯃꯛ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯑꯣꯏꯅ ꯂꯧꯏ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯣꯡ-ꯇꯔꯝ ꯔꯦꯠ ꯂꯩꯇꯦ꯫',
            'ꯌꯣꯟꯕꯒꯤ ꯈꯔꯆꯅ ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜ ꯍꯟꯊꯍꯜꯂꯤꯕꯔ? ꯍꯟꯊꯍꯜꯂꯣꯏ꯫ ꯕ꯭ꯂꯣꯛꯇꯒꯤ ꯌꯣꯟꯕ ꯃꯃꯜ ꯈꯛꯇꯃꯛ ꯀꯛꯊꯣꯛꯂꯤ (ꯁꯦꯛꯁꯟ 41(1)(c)); ꯈꯔꯆ ꯑꯗꯨ ꯒꯦꯟ ꯊꯤꯕ ꯃꯇꯃꯗ ꯈꯛꯇꯃꯛ ꯊꯤꯔꯤ (ꯁꯦꯛꯁꯟ 74(2)(a))꯫',
            'ꯄꯣꯠ ꯁꯦꯝꯕꯁꯤꯡꯅ ꯑꯅꯧꯕ ꯃꯦꯁꯤꯅꯔꯤꯗ ꯐꯪꯂꯤꯕ ꯍꯦꯅꯒꯠꯂꯕ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ (ꯁꯦꯛꯁꯟ 33(8)) ꯃꯐꯝ ꯑꯁꯤꯗ ꯌꯥꯎꯗꯦ꯫',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'ꯑꯦꯁꯦꯠꯀꯤ ꯕ꯭ꯂꯣꯛ (block of assets)',
    'Kind of asset (its depreciation rate)':
        'ꯑꯦꯁꯦꯠꯀꯤ ꯃꯈꯜ (ꯃꯁꯤꯒꯤ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯔꯦꯠ)',
    'Machinery and plant, general (15%)':
        'ꯃꯦꯁꯤꯅꯔꯤ ꯑꯃꯁꯨꯡ ꯞꯂꯥꯟꯠ, ꯃꯔꯨꯑꯣꯏꯕ (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'ꯔꯕꯔ ꯑꯃꯁꯨꯡ ꯞꯂꯥꯁꯇꯤꯀꯀꯤ ꯄꯣꯠ ꯁꯦꯝꯕ ꯐꯦꯛꯇꯔꯤꯒꯤ ꯃꯣꯜꯗ (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'ꯄꯣꯜꯌꯨꯁꯟ ꯀꯟꯠꯔꯣꯜ, ꯏꯅꯔꯖꯤ ꯀꯟꯕ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯅꯤꯎꯑꯦꯕꯜ ꯏꯅꯔꯖꯤꯒꯤ ꯞꯂꯥꯟꯠ (40%)',
    'Computers and computer software (40%)':
        'ꯀꯝꯞꯌꯨꯇꯔ ꯑꯃꯁꯨꯡ ꯀꯝꯞꯌꯨꯇꯔ ꯁꯣꯐꯇꯋꯦꯌꯔ (40%)',
    'Motor cars not run on hire (15%)':
        'ꯚꯥꯗꯥꯒꯤꯗꯃꯛ ꯆꯜꯂꯤꯗꯕ ꯃꯣꯇꯔ ꯀꯥꯔ (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'ꯚꯥꯗꯥꯒꯤꯗꯃꯛ ꯆꯜꯂꯤꯕ ꯕꯁ, ꯂꯔꯤ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁꯤ (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'ꯃꯔꯨꯑꯣꯏꯅ ꯂꯩꯐꯝ ꯑꯣꯏꯗꯕ ꯌꯨꯝꯁꯤꯡ, ꯈꯨꯗꯝ ꯐꯦꯛꯇꯔꯤ, ꯍꯣꯇꯦꯜ ꯅꯠꯇ꯭ꯔꯒ ꯒꯣꯗꯥꯎꯟ (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'ꯃꯔꯨꯑꯣꯏꯅ ꯂꯩꯐꯝ ꯑꯣꯏꯕ ꯌꯨꯝꯁꯤꯡ, ꯍꯣꯇꯦꯜ ꯅꯠꯇ꯭ꯔꯒ ꯕꯣꯔꯗꯤꯡ ꯍꯥꯎꯁ ꯅꯠꯇꯕ (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'ꯃꯄꯨꯡ ꯐꯥꯅ ꯃꯇꯝ ꯈꯔꯒꯤ ꯁꯥꯒꯠꯂꯕ ꯄꯣꯠ, ꯈꯨꯗꯝ ꯎꯒꯤ (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'ꯐꯔꯅꯤꯆꯔ ꯑꯃꯁꯨꯡ ꯐꯤꯇꯤꯡ, ꯃꯩꯒꯤ ꯐꯤꯇꯤꯡ ꯌꯥꯎꯅ (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'ꯅꯣ-ꯍꯥꯎ, ꯄꯦꯇꯦꯟꯠ, ꯀꯣꯄꯤꯔꯥꯏꯠ, ꯇ꯭ꯔꯦꯗꯃꯥꯔꯛ, ꯂꯥꯏꯁꯦꯟꯁ, ꯐ꯭ꯔꯦꯟꯆꯥꯏꯖ (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'ꯔꯦꯠꯁꯤꯡ ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯔꯨꯜꯁ, 2026ꯒꯤ ꯑꯦꯄꯦꯟꯗꯤꯛꯁ I (Appendix I)ꯗꯒꯤ',
    'Written-down value on 1 April 2026':
        '1 ꯑꯦꯞꯔꯤꯜ 2026ꯗ ꯏꯔꯕ ꯃꯃꯜ (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'ꯆꯍꯤꯒꯤ ꯍꯧꯔꯛꯐꯃꯗ ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜ: ꯍꯧꯈꯤꯕ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕ ꯃꯃꯜ, ꯃꯁꯤꯒꯤ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟꯒꯤ ꯃꯇꯨꯡꯗ',
    'Bought during the year':
        'ꯆꯍꯤꯗ ꯂꯩꯈꯤꯕ',
    'First asset bought: cost':
        'ꯑꯍꯥꯅꯕ ꯂꯩꯈꯤꯕ ꯑꯦꯁꯦꯠ: ꯂꯩꯕ ꯃꯃꯜ',
    'What it cost, with freight and installation':
        'ꯃꯁꯤꯒꯤ ꯂꯩꯕ ꯃꯃꯜ, ꯄꯨꯔꯀꯄꯒꯤ ꯑꯃꯁꯨꯡ ꯊꯝꯕꯒꯤ ꯈꯔꯆ ꯌꯥꯎꯅ',
    'Date it was first put to use':
        'ꯑꯍꯥꯅꯕ ꯑꯣꯏꯅ ꯁꯤꯖꯤꯟꯅꯕ ꯍꯧꯔꯀꯄ ꯇꯔꯤꯛ',
    'Between 1 April 2026 and 31 March 2027':
        '1 ꯑꯦꯞꯔꯤꯜ 2026 ꯑꯃꯁꯨꯡ 31 ꯃꯥꯔꯆ 2027ꯒꯤ ꯃꯔꯛꯇ',
    'Second asset bought: cost':
        'ꯑꯅꯤꯁꯨꯕ ꯂꯩꯈꯤꯕ ꯑꯦꯁꯦꯠ: ꯂꯩꯕ ꯃꯃꯜ',
    'Leave blank if none':
        'ꯂꯩꯇ꯭ꯔꯕꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯃꯕꯤꯌꯨ',
    'Date the second asset was first put to use':
        'ꯑꯅꯤꯁꯨꯕ ꯑꯦꯁꯦꯠ ꯑꯍꯥꯅꯕ ꯑꯣꯏꯅ ꯁꯤꯖꯤꯟꯅꯕ ꯍꯧꯔꯀꯄ ꯇꯔꯤꯛ',
    'Sold during the year':
        'ꯆꯍꯤꯗ ꯌꯣꯟꯈꯤꯕ',
    'Sale price':
        'ꯌꯣꯟꯕ ꯃꯃꯜ',
    'What you got for the assets of this block you sold, with any scrap value':
        'ꯕ꯭ꯂꯣꯛ ꯑꯁꯤꯒꯤ ꯌꯣꯟꯈꯤꯕ ꯑꯦꯁꯦꯠꯁꯤꯡꯒꯤꯗꯃꯛ ꯐꯪꯈꯤꯕ ꯁꯦꯜ, ꯁ꯭ꯀ꯭ꯔꯦꯞ ꯃꯃꯜ ꯌꯥꯎꯅ',
    'Selling expenses':
        'ꯌꯣꯟꯕꯒꯤ ꯈꯔꯆ',
    'Brokerage, transport and other costs of the sale only':
        'ꯗꯂꯥꯂꯤ, ꯄꯨꯔꯀꯄ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯕꯒꯤ ꯈꯛꯇꯒꯤ ꯑꯇꯣꯞꯄ ꯈꯔꯆ',
    'Is anything left in the block after the sale?':
        'ꯌꯣꯟꯕꯒꯤ ꯃꯇꯨꯡꯗ ꯕ꯭ꯂꯣꯛꯇ ꯀꯔꯤꯒꯨꯝꯕ ꯂꯦꯃꯍꯧꯔꯤꯕꯔ?',
    'Yes, some assets remain':
        'ꯍꯣꯌ, ꯑꯦꯁꯦꯠ ꯈꯔ ꯂꯦꯃꯍꯧꯔꯤ',
    'No, all were sold':
        'ꯅꯠꯇꯦ, ꯄꯨꯝꯅꯃꯛ ꯌꯣꯟꯈ꯭ꯔꯦ',
    'Your block of assets':
        'ꯅꯍꯥꯛꯀꯤ ꯑꯦꯁꯦꯠꯀꯤ ꯕ꯭ꯂꯣꯛ',
    'Enter the block’s value, an asset you bought or a sale.':
        'ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜ, ꯂꯩꯈꯤꯕ ꯑꯦꯁꯦꯠ ꯅꯠꯇ꯭ꯔꯒ ꯌꯣꯟꯕ ꯑꯃ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Tax saved on new machinery':
        'ꯑꯅꯧꯕ ꯃꯦꯁꯤꯅꯔꯤꯗ ꯇꯦꯛꯁ ꯀꯟꯕ',
    'Business expense calculator':
        'ꯕꯤꯖꯤꯅꯦꯁ ꯈꯔꯆꯀꯤ ꯀꯦꯂꯀꯨꯂꯦꯇꯔ',
    'Work out your advance tax':
        'ꯅꯍꯥꯛꯀꯤ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯊꯤꯕꯤꯌꯨ',
    'Enter the date each asset you bought was first put to use.':
        'ꯂꯩꯈꯤꯕ ꯑꯦꯁꯦꯠ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯑꯍꯥꯅꯕ ꯁꯤꯖꯤꯟꯅꯕꯒꯤ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'ꯃꯁꯤ ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27ꯒꯤ ꯍꯤꯁꯥꯕꯅꯤ: 1 ꯑꯦꯞꯔꯤꯜ 2026ꯗꯒꯤ 31 ꯃꯥꯔꯆ 2027ꯒꯤ ꯃꯔꯛꯀꯤ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ꯕ꯭ꯂꯣꯛꯀꯤ ꯑꯦꯁꯦꯠ ꯄꯨꯝꯅꯃꯛ ꯌꯣꯟꯈ꯭ꯔꯦ: ꯌꯣꯟꯕ ꯃꯃꯜꯗꯒꯤ ꯈꯔꯆ ꯑꯃꯁꯨꯡ ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜ ꯀꯛꯊꯣꯛꯂꯕ ꯃꯇꯨꯡꯗ ꯂꯦꯃꯍꯧꯔꯤꯕ ꯑꯗꯨ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟꯅꯤ, ꯆꯍꯤ ꯑꯁꯤꯗ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯂꯩꯇꯦ (ꯁꯦꯛꯁꯟ 74(3))꯫',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'ꯌꯣꯟꯕ ꯃꯃꯜ ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯕꯒꯤ ꯈꯔꯆ ꯄꯨꯟꯁꯤꯟꯕꯗꯒꯤ ꯍꯦꯟꯒꯠꯂꯦ: ꯍꯦꯟꯒꯠꯂꯤꯕ ꯑꯗꯨ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟꯅꯤ, ꯑꯦꯁꯦꯠ ꯀꯌꯥ ꯌꯥꯝꯅ ꯁꯥꯡꯅ ꯊꯃꯈꯤꯔꯕꯁꯨ (ꯁꯦꯛꯁꯟ 74(2))꯫',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ꯕ꯭ꯂꯣꯛꯀꯤ ꯑꯦꯁꯦꯠ ꯄꯨꯝꯅꯃꯛ ꯃꯁꯤꯒꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯈꯔꯆꯇꯒꯤ ꯍꯟꯊꯅ ꯌꯣꯟꯈ꯭ꯔꯦ: ꯈꯦꯟꯅꯕ ꯑꯗꯨ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯃꯡꯕꯅꯤ, ꯆꯍꯤ ꯑꯁꯤꯗ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯂꯩꯇꯦ (ꯁꯦꯛꯁꯟ 74(3))꯫',
    'No gain or loss: the block ends':
        'ꯒꯦꯟꯁꯨ ꯂꯩꯇꯦ, ꯃꯡꯕꯁꯨ ꯂꯩꯇꯦ: ꯕ꯭ꯂꯣꯛ ꯂꯣꯏꯔꯦ',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ꯕ꯭ꯂꯣꯛꯀꯤ ꯑꯦꯁꯦꯠ ꯄꯨꯝꯅꯃꯛ ꯃꯁꯤꯒꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯈꯔꯆꯒꯤ ꯃꯥꯟꯅꯅ ꯌꯣꯟꯈ꯭ꯔꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯆꯍꯤ ꯑꯁꯤꯗ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯂꯩꯇꯦ (ꯁꯦꯛꯁꯟ 74(3))꯫',
    'No depreciation and no gain for 2026-27':
        '2026-27ꯗ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟꯁꯨ ꯂꯩꯇꯦ, ꯒꯦꯟꯁꯨ ꯂꯩꯇꯦ',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'ꯌꯣꯟꯕ ꯃꯃꯜꯅ ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜ ꯄꯨꯝꯅꯃꯛ ꯂꯣꯏꯍꯜꯂꯦ, ꯑꯗꯨꯕꯨ ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯕꯒꯤ ꯈꯔꯆ ꯄꯨꯟꯁꯤꯟꯕꯗꯒꯤ ꯍꯦꯟꯒꯠꯇꯦ꯫',
    'Rate for this block':
        'ꯕ꯭ꯂꯣꯛ ꯑꯁꯤꯒꯤ ꯔꯦꯠ',
    'Depreciation for 2026-27':
        '2026-27ꯒꯤ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ',
    'Written-down value on 31 March 2027':
        '31 ꯃꯥꯔꯆ 2027ꯗ ꯏꯔꯕ ꯃꯃꯜ (WDV)',
    'Short-term capital gain':
        'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ',
    'Short-term capital loss':
        'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯃꯡꯕ',
    'As you entered':
        'ꯅꯍꯥꯛꯅ ꯍꯥꯞꯈꯤꯕꯒꯨꯝꯅ',
    'First asset bought':
        'ꯑꯍꯥꯅꯕ ꯂꯩꯈꯤꯕ ꯑꯦꯁꯦꯠ',
    'Second asset bought':
        'ꯑꯅꯤꯁꯨꯕ ꯂꯩꯈꯤꯕ ꯑꯦꯁꯦꯠ',
    'Less: sale price':
        'ꯀꯛꯊꯣꯛꯄ: ꯌꯣꯟꯕ ꯃꯃꯜ',
    'Section 41(1)(c)':
        'ꯁꯦꯛꯁꯟ 41(1)(c)',
    'Depreciation at the full rate':
        'ꯃꯄꯨꯡ ꯐꯥꯕ ꯔꯦꯠꯇ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ',
    'Depreciation at half the rate':
        'ꯇꯪꯈꯥꯏ ꯔꯦꯠꯇ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ',
    'Less: selling expenses':
        'ꯀꯛꯊꯣꯛꯄ: ꯌꯣꯟꯕꯒꯤ ꯈꯔꯆ',
    'Section 74(2)(a)':
        'ꯁꯦꯛꯁꯟ 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'ꯀꯛꯊꯣꯛꯄ: ꯂꯩꯈꯤꯕ ꯑꯦꯁꯦꯠ ꯌꯥꯎꯅ ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜ',
    'Section 74(3)(a)':
        'ꯁꯦꯛꯁꯟ 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'ꯁꯦꯛꯁꯟ 74(2)(b) ꯑꯃꯁꯨꯡ (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯑꯁꯤ ꯆꯍꯤꯒꯤ ꯕꯤꯖꯤꯅꯦꯁ ꯄ꯭ꯔꯐꯤꯠ ꯐꯥꯎꯕ ꯈꯛꯇꯃꯛ ꯂꯧꯕ ꯌꯥꯏ; ꯂꯦꯃꯍꯧꯔꯤꯕ ꯑꯗꯨ ꯃꯊꯪꯒꯤ ꯆꯍꯤꯗ ꯆꯠꯂꯤ (ꯁꯦꯛꯁꯟ 33(11))꯫',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ꯕ꯭ꯂꯣꯛ ꯑꯁꯤ ꯁꯨꯟꯅ ꯃꯃꯜꯗ ꯂꯩꯔꯤ: ꯃꯈꯜ ꯑꯁꯤꯒꯤ ꯑꯦꯁꯦꯠ ꯑꯃꯨꯛ ꯍꯟꯅ ꯂꯩꯔꯕꯗꯤ ꯈꯛꯇꯗ ꯃꯁꯤꯗ ꯑꯃꯨꯛ ꯍꯟꯅ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯐꯪꯒꯅꯤ꯫',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯐꯪꯂꯕ ꯑꯦꯁꯦꯠꯀꯤ ꯕ꯭ꯂꯣꯛꯇ ꯒꯦꯟ ꯑꯁꯤ ꯃꯇꯝ ꯄꯨꯝꯅꯃꯛꯇ ꯁꯣꯔꯠ-ꯇꯔꯝꯅꯤ, ꯑꯦꯁꯦꯠ ꯀꯌꯥ ꯌꯥꯝꯅ ꯁꯥꯡꯅ ꯊꯃꯈꯤꯔꯕꯁꯨ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯣꯡ-ꯇꯔꯝ ꯔꯦꯠ ꯂꯩꯇꯦ (ꯁꯦꯛꯁꯟ 74(2) ꯑꯃꯁꯨꯡ (3))꯫',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'ꯌꯣꯟꯕꯒꯤ ꯈꯔꯆꯅ ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜ ꯍꯟꯊꯍꯜꯂꯣꯏ; ꯒꯦꯟ ꯂꯩꯔꯕꯗꯤ ꯈꯛꯇꯗ ꯃꯁꯤ ꯊꯤꯔꯤ (ꯁꯦꯛꯁꯟ 74(2)(a))꯫',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27ꯒꯤ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 ꯃꯥꯔꯆ 2027ꯗ ꯕ꯭ꯂꯣꯛꯀꯤ ꯃꯃꯜ $1, ꯃꯊꯪꯒꯤ ꯆꯍꯤ ꯃꯐꯝ ꯑꯁꯤꯗꯒꯤ ꯍꯧꯒꯅꯤ꯫'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ꯁꯣꯔꯠ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯃꯡꯕ: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     'ꯅꯨꯃꯤꯠ $1 ꯁꯤꯖꯤꯟꯅꯈꯤ: ꯇꯪꯈꯥꯏ ꯔꯦꯠ'),
    ('^(\\d+) days in use: full rate$',
     'ꯅꯨꯃꯤꯠ $1 ꯁꯤꯖꯤꯟꯅꯈꯤ: ꯃꯄꯨꯡ ꯐꯥꯕ ꯔꯦꯠ'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'ꯌꯣꯟꯕ ꯃꯃꯜ ꯑꯍꯥꯅꯕꯗ ꯃꯄꯨꯡ ꯐꯥꯕ ꯔꯦꯠꯀꯤ ꯃꯃꯜꯗꯒꯤ, ꯃꯇꯨꯡꯗ ꯅꯨꯃꯤꯠ $1ꯗꯒꯤ ꯍꯟꯊꯅ ꯁꯤꯖꯤꯟꯅꯈꯤꯕ ꯑꯦꯁꯦꯠꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯦ, ꯔꯤꯇꯔꯟꯒꯤ ꯗꯤꯞꯔꯤꯁꯤꯌꯦꯁꯟ ꯁꯦꯗ꯭ꯌꯨꯂꯗ ꯇꯧꯔꯛꯂꯤꯕꯒꯨꯝꯅ꯫'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
