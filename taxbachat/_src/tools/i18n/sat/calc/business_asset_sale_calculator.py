"""sat page sat/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='ᱵᱮᱯᱟᱨ ᱥᱳᱢᱯᱚᱛᱤ ᱟᱠᱷᱨᱤᱧ ᱟᱨ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ',
    title='ᱵᱮᱯᱟᱨ ᱥᱳᱢᱯᱚᱛᱤ ᱟᱠᱷᱨᱤᱧ: ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ, ᱢᱩᱪᱟᱹᱫ ᱜᱚᱱᱚᱝ ᱟᱨ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ' + " | " + C.SITE_NAME,
    desc='ᱵᱮᱯᱟᱨ ᱥᱳᱢᱯᱚᱛᱤ ᱵᱞᱚᱠ ᱨᱮ 2026-27 ᱨᱮᱭᱟᱜ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ, ᱥᱮᱨᱢᱟ ᱢᱩᱪᱟᱹᱫ ᱨᱮᱭᱟᱜ ᱚᱞ ᱜᱚᱱᱚᱝ ᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱨᱮ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱟᱵᱷ, ᱫᱷᱟᱨᱟ 74 ᱞᱮᱠᱟ᱾',
    blurb='ᱵᱮᱯᱟᱨ ᱨᱮ ᱵᱮᱵᱷᱟᱨᱟᱠᱟᱱ ᱢᱮᱥᱤᱱ, ᱜᱟᱹᱰᱤ ᱥᱮ ᱠᱚᱢᱯᱭᱩᱴᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱨᱮ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ, ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱜᱚᱱᱚᱝ ᱟᱨ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ᱾',
    h1='ᱵᱮᱯᱟᱨ ᱥᱳᱢᱯᱚᱛᱤ ᱟᱠᱷᱨᱤᱧ ᱟᱨ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ',
    lede='ᱥᱮᱨᱢᱟ ᱮᱦᱚᱵ ᱨᱮ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ, ᱟᱢ ᱪᱮᱫ ᱠᱤᱨᱤᱧ ᱠᱮᱫᱟ ᱟᱨ ᱪᱮᱫ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱵᱮᱵᱷᱟᱨ ᱮᱢ, ᱟᱨ ᱪᱮᱫ ᱟᱠᱷᱨᱤᱧ ᱠᱮᱫᱟ ᱚᱞ ᱢᱮ᱾ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ, ᱫᱚᱥᱟᱨ ᱥᱮᱨᱢᱟ ᱪᱟᱞᱟᱜ ᱜᱚᱱᱚᱝ, ᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱨᱮ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱟᱵᱷ ᱥᱮ ᱞᱚᱥ ᱧᱮᱞᱚᱜᱼᱟ᱾',
    small='ᱢᱤᱫ ᱵᱞᱚᱠ, ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27, ᱮᱠᱮᱱ ᱥᱟᱫᱷᱟᱨᱚᱱ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ (ᱵᱟᱹᱲᱛᱤ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱵᱟᱝ), ᱥᱳᱢᱯᱚᱛᱤ ᱮᱠᱮᱱ ᱵᱮᱯᱟᱨ ᱨᱮ ᱵᱮᱵᱷᱟᱨ, ᱟᱨ ᱵᱮᱯᱟᱨ ᱦᱤᱥᱟᱹᱵ ᱠᱷᱟᱛᱟ ᱨᱮ ᱪᱟᱞᱟᱜᱼᱟ, ᱟᱱᱫᱟ ᱴᱮᱠᱥ (presumptive tax) ᱨᱮ ᱵᱟᱝ᱾ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱞᱟᱵᱷ ᱦᱟᱵᱤᱪ ᱜᱮ (ᱫᱷᱟᱨᱟ 33(11))᱾' + ' ' + SHORT,
    secs=[
        ('ᱱᱚᱣᱟ ᱪᱮᱫ ᱞᱮᱠᱟ ᱠᱟᱹᱢᱤᱭᱟᱭ', [
            'ᱢᱤᱫ ᱞᱮᱠᱟᱱ ᱥᱳᱢᱯᱚᱛᱤ ᱢᱤᱫᱩᱜ ᱛᱮ ᱢᱤᱫ ᱵᱞᱚᱠ ᱵᱮᱱᱟᱣᱚᱜᱼᱟ, ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱚᱞ ᱜᱚᱱᱚᱝ ᱨᱮ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱨᱮᱴ ᱛᱮ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱧᱟᱢᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 33(3), ᱱᱤᱭᱚᱢ 25 ᱟᱨ Appendix I)᱾ ᱥᱮᱨᱢᱟ ᱨᱮ ᱠᱤᱨᱤᱧ ᱟᱨ {d} ᱫᱤᱱ ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱵᱮᱵᱷᱟᱨᱟᱠᱟᱱ ᱥᱳᱢᱯᱚᱛᱤ ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱟᱫᱷᱟ ᱨᱮᱴ ᱧᱟᱢᱟᱭ (ᱫᱷᱟᱨᱟ 33(4))᱾'.format(d=_R['halfDays']),
            'ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ, ᱠᱟᱵᱟᱲ ᱜᱚᱱᱚᱝ ᱥᱟᱶ, ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ ᱠᱷᱚᱱ ᱠᱟᱴᱟᱣᱚᱜᱼᱟ, ᱢᱮᱱᱠᱷᱟᱱ ᱥᱩᱱ ᱠᱷᱚᱱ ᱞᱟᱛᱟᱨ ᱵᱟᱝ (ᱫᱷᱟᱨᱟ 41(1)(c))᱾ ᱟᱞᱮ ᱱᱚᱣᱟ ᱯᱩᱭᱞᱩ ᱯᱩᱨᱟᱹ ᱨᱮᱴ ᱜᱚᱱᱚᱝ ᱠᱷᱚᱱ, ᱛᱟᱭᱚᱢ ᱟᱫᱷᱟ ᱨᱮᱴ ᱥᱳᱢᱯᱚᱛᱤ ᱠᱷᱚᱱ ᱠᱟᱴᱟᱣ ᱞᱮ, ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱛᱟᱹᱞᱤᱠᱟ ᱨᱮ ᱦᱩᱭᱩᱜ ᱞᱮᱠᱟ; ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱥᱚᱞᱦᱟᱜᱤᱨ ᱥᱟᱶ ᱧᱮᱞ ᱢᱮ᱾',
            'ᱡᱩᱫᱤ ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ ᱮᱦᱚᱵ ᱜᱚᱱᱚᱝ, ᱥᱮᱨᱢᱟ ᱨᱮ ᱠᱤᱨᱤᱧ ᱥᱳᱢᱯᱚᱛᱤ ᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ ᱢᱤᱫ ᱠᱟᱛᱮ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ, ᱮᱱᱠᱷᱟᱱ ᱡᱮᱛᱮ ᱵᱟᱹᱲᱛᱤ ᱚᱱᱟ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱟᱵᱷ, ᱥᱳᱢᱯᱚᱛᱤ ᱡᱮᱛᱮ ᱚᱠᱛᱚ ᱫᱚᱦᱚ ᱞᱮᱱᱠᱷᱟᱱ ᱦᱚᱸ (ᱫᱷᱟᱨᱟ 74(2))᱾',
            'ᱡᱩᱫᱤ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱥᱳᱢᱯᱚᱛᱤ ᱟᱠᱷᱨᱤᱧᱚᱜ ᱠᱷᱟᱱ ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱵᱟᱹᱱᱩᱜ: ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ ᱠᱷᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ, ᱮᱦᱚᱵ ᱜᱚᱱᱚᱝ ᱟᱨ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱠᱤᱨᱤᱧ ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ ᱡᱟᱦᱟᱸ ᱵᱟᱠᱤ ᱚᱱᱟ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱟᱵᱷ ᱥᱮ ᱞᱚᱥ (ᱫᱷᱟᱨᱟ 74(3))᱾',
        ]),
        ('ᱠᱩᱠᱞᱤ', [
            'ᱜᱮᱞ ᱥᱮᱨᱢᱟ ᱢᱟᱨᱮ ᱢᱮᱥᱤᱱ ᱫᱚ ᱪᱮᱫᱟᱜ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱥᱳᱢᱯᱚᱛᱤ? ᱫᱷᱟᱨᱟ 74 ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱧᱟᱢᱟᱠᱟᱱ ᱥᱳᱢᱯᱚᱛᱤ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱞᱟᱵᱷ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱮᱠᱟ ᱢᱟᱱᱟᱣ ᱮᱫᱟ, ᱚᱱᱟᱛᱮ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱨᱮᱴ ᱵᱟᱹᱱᱩᱜ᱾',
            'ᱪᱮᱫ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ ᱠᱟᱹᱢᱤᱭᱟᱭ? ᱵᱟᱝ᱾ ᱵᱞᱚᱠ ᱠᱷᱚᱱ ᱮᱠᱮᱱ ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ ᱠᱟᱴᱟᱣᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 41(1)(c)); ᱠᱷᱚᱨᱚᱪ ᱫᱚ ᱮᱠᱮᱱ ᱞᱟᱵᱷ ᱦᱤᱥᱟᱹᱵ ᱚᱠᱛᱚ ᱨᱮ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 74(2)(a))᱾',
            'ᱵᱮᱱᱟᱣᱤᱭᱟᱹ ᱠᱚ ᱱᱟᱶᱟ ᱢᱮᱥᱤᱱ ᱨᱮ ᱧᱟᱢ ᱵᱟᱹᱲᱛᱤ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ (ᱫᱷᱟᱨᱟ 33(8)) ᱱᱚᱸᱰᱮ ᱵᱟᱝ ᱥᱮᱞᱮᱫ ᱟᱠᱟᱱᱟ᱾',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'ᱥᱳᱢᱯᱚᱛᱤ ᱨᱮᱭᱟᱜ ᱵᱞᱚᱠ (block of assets)',
    'Kind of asset (its depreciation rate)':
        'ᱥᱳᱢᱯᱚᱛᱤ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱟᱱ (ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱨᱮᱴ)',
    'Machinery and plant, general (15%)':
        'ᱢᱮᱥᱤᱱ ᱟᱨ ᱯᱞᱟᱱᱴ, ᱥᱟᱫᱷᱟᱨᱚᱱ (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'ᱨᱚᱵᱚᱨ ᱟᱨ ᱯᱞᱟᱥᱴᱤᱠ ᱡᱤᱱᱤᱥ ᱵᱮᱱᱟᱣ ᱠᱟᱨᱠᱷᱟᱱᱟ ᱨᱮᱭᱟᱜ ᱥᱟᱸᱪᱟ (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'ᱫᱩᱥᱚᱱ ᱛᱷᱟᱢᱟᱣ, ᱵᱤᱡᱞᱤ ᱵᱟᱧᱪᱟᱣ ᱥᱮ ᱱᱟᱶᱟ ᱫᱟᱲᱮ ᱨᱮᱭᱟᱜ ᱯᱞᱟᱱᱴ (40%)',
    'Computers and computer software (40%)':
        'ᱠᱚᱢᱯᱭᱩᱴᱟᱨ ᱟᱨ ᱠᱚᱢᱯᱭᱩᱴᱟᱨ ᱥᱚᱯᱷᱴᱣᱮᱭᱟᱨ (40%)',
    'Motor cars not run on hire (15%)':
        'ᱵᱷᱟᱲᱟ ᱨᱮ ᱵᱟᱝ ᱪᱟᱞᱟᱜ ᱢᱳᱴᱚᱨ ᱜᱟᱹᱰᱤ (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'ᱵᱷᱟᱲᱟ ᱨᱮ ᱪᱟᱞᱟᱜ ᱵᱟᱥ, ᱞᱚᱨᱤ ᱟᱨ ᱴᱮᱠᱥᱤ (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'ᱢᱩᱬᱩᱛ ᱛᱮ ᱛᱟᱦᱮᱸ ᱞᱟᱹᱜᱤᱫ ᱵᱟᱝ ᱟᱠᱟᱱ ᱚᱲᱟᱜ, ᱡᱮᱞᱠᱟ ᱠᱟᱨᱠᱷᱟᱱᱟ, ᱦᱳᱴᱮᱞ ᱥᱮ ᱜᱳᱫᱟᱢ (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'ᱢᱩᱬᱩᱛ ᱛᱮ ᱛᱟᱦᱮᱸ ᱞᱟᱹᱜᱤᱫ ᱚᱲᱟᱜ, ᱦᱳᱴᱮᱞ ᱥᱮ ᱵᱳᱨᱰᱤᱝ ᱦᱟᱣᱥ ᱵᱟᱝ (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'ᱯᱩᱨᱟᱹ ᱛᱮ ᱛᱷᱚᱲᱟ ᱚᱠᱛᱚ ᱞᱟᱹᱜᱤᱫ ᱵᱮᱱᱟᱣ, ᱡᱮᱞᱠᱟ ᱠᱟᱴ ᱨᱮᱭᱟᱜ (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'ᱯᱷᱚᱨᱱᱤᱪᱟᱨ ᱟᱨ ᱯᱷᱤᱴᱤᱝ, ᱵᱤᱡᱞᱤ ᱯᱷᱤᱴᱤᱝ ᱥᱟᱶ (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'ᱱᱳ-ᱦᱟᱣ, ᱯᱮᱴᱮᱱᱴ, ᱠᱚᱯᱤᱨᱟᱭᱤᱴ, ᱴᱨᱮᱰᱢᱟᱨᱠ, ᱞᱟᱭᱥᱮᱱᱥ, ᱯᱷᱨᱮᱧᱪᱟᱭᱤᱡ (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'ᱨᱮᱴ ᱫᱚ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱱᱤᱭᱚᱢ, 2026 ᱨᱮᱭᱟᱜ ᱮᱯᱮᱱᱰᱤᱠᱥ I (Appendix I) ᱠᱷᱚᱱ',
    'Written-down value on 1 April 2026':
        '1 ᱮᱯᱨᱤᱞ 2026 ᱨᱮ ᱚᱞ ᱜᱚᱱᱚᱝ (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'ᱥᱮᱨᱢᱟ ᱮᱦᱚᱵ ᱨᱮ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ: ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱜᱚᱱᱚᱝ, ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱛᱟᱭᱚᱢ',
    'Bought during the year':
        'ᱥᱮᱨᱢᱟ ᱨᱮ ᱠᱤᱨᱤᱧ',
    'First asset bought: cost':
        'ᱯᱩᱭᱞᱩ ᱠᱤᱨᱤᱧ ᱥᱳᱢᱯᱚᱛᱤ: ᱫᱟᱢ',
    'What it cost, with freight and installation':
        'ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱫᱟᱢ, ᱟᱹᱜᱩ ᱟᱨ ᱵᱚᱭᱟᱣ ᱠᱷᱚᱨᱚᱪ ᱥᱟᱶ',
    'Date it was first put to use':
        'ᱯᱩᱭᱞᱩ ᱫᱷᱟᱣ ᱵᱮᱵᱷᱟᱨ ᱮᱦᱚᱵ ᱢᱟᱹᱦᱤᱛ',
    'Between 1 April 2026 and 31 March 2027':
        '1 ᱮᱯᱨᱤᱞ 2026 ᱟᱨ 31 ᱢᱟᱨᱪ 2027 ᱛᱟᱞᱟ ᱨᱮ',
    'Second asset bought: cost':
        'ᱫᱚᱥᱟᱨ ᱠᱤᱨᱤᱧ ᱥᱳᱢᱯᱚᱛᱤ: ᱫᱟᱢ',
    'Leave blank if none':
        'ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ ᱯᱷᱟᱸᱠᱟ ᱟᱲᱟᱜ ᱢᱮ',
    'Date the second asset was first put to use':
        'ᱫᱚᱥᱟᱨ ᱥᱳᱢᱯᱚᱛᱤ ᱯᱩᱭᱞᱩ ᱫᱷᱟᱣ ᱵᱮᱵᱷᱟᱨ ᱮᱦᱚᱵ ᱢᱟᱹᱦᱤᱛ',
    'Sold during the year':
        'ᱥᱮᱨᱢᱟ ᱨᱮ ᱟᱠᱷᱨᱤᱧ',
    'Sale price':
        'ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ',
    'What you got for the assets of this block you sold, with any scrap value':
        'ᱱᱚᱣᱟ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱟᱠᱷᱨᱤᱧᱟᱠᱟᱱ ᱥᱳᱢᱯᱚᱛᱤ ᱞᱟᱹᱜᱤᱫ ᱧᱟᱢ ᱴᱟᱠᱟ, ᱠᱟᱵᱟᱲ ᱜᱚᱱᱚᱝ ᱥᱟᱶ',
    'Selling expenses':
        'ᱟᱠᱷᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ',
    'Brokerage, transport and other costs of the sale only':
        'ᱫᱟᱞᱟᱞᱤ, ᱟᱹᱜᱩ ᱟᱨ ᱮᱠᱮᱱ ᱟᱠᱷᱨᱤᱧ ᱨᱮᱭᱟᱜ ᱮᱴᱟᱜ ᱠᱷᱚᱨᱚᱪ',
    'Is anything left in the block after the sale?':
        'ᱟᱠᱷᱨᱤᱧ ᱛᱟᱭᱚᱢ ᱵᱞᱚᱠ ᱨᱮ ᱡᱟᱦᱟᱱᱟᱜ ᱵᱟᱠᱤ ᱢᱮᱱᱟᱜᱼᱟ?',
    'Yes, some assets remain':
        'ᱦᱮᱸ, ᱛᱤᱱᱟᱹᱜ ᱜᱟᱱ ᱥᱳᱢᱯᱚᱛᱤ ᱵᱟᱠᱤ ᱢᱮᱱᱟᱜᱼᱟ',
    'No, all were sold':
        'ᱵᱟᱝ, ᱡᱚᱛᱚ ᱟᱠᱷᱨᱤᱧ ᱮᱱᱟ',
    'Your block of assets':
        'ᱟᱢᱟᱜ ᱥᱳᱢᱯᱚᱛᱤ ᱨᱮᱭᱟᱜ ᱵᱞᱚᱠ',
    'Enter the block’s value, an asset you bought or a sale.':
        'ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ, ᱠᱤᱨᱤᱧ ᱥᱳᱢᱯᱚᱛᱤ ᱥᱮ ᱟᱠᱷᱨᱤᱧ ᱚᱞ ᱢᱮ᱾',
    'Tax saved on new machinery':
        'ᱱᱟᱶᱟ ᱢᱮᱥᱤᱱ ᱨᱮ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ',
    'Business expense calculator':
        'ᱵᱮᱯᱟᱨ ᱠᱷᱚᱨᱚᱪ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    'Work out your advance tax':
        'ᱟᱢᱟᱜ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱦᱤᱥᱟᱹᱵ ᱢᱮ',
    'Enter the date each asset you bought was first put to use.':
        'ᱡᱚᱛᱚ ᱠᱤᱨᱤᱧ ᱥᱳᱢᱯᱚᱛᱤ ᱨᱮᱭᱟᱜ ᱯᱩᱭᱞᱩ ᱵᱮᱵᱷᱟᱨ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'ᱱᱚᱣᱟ ᱫᱚ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ 2026-27 ᱨᱮᱭᱟᱜ ᱦᱤᱥᱟᱹᱵ: 1 ᱮᱯᱨᱤᱞ 2026 ᱠᱷᱚᱱ 31 ᱢᱟᱨᱪ 2027 ᱛᱟᱞᱟ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱥᱳᱢᱯᱚᱛᱤ ᱟᱠᱷᱨᱤᱧ ᱮᱱᱟ: ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ ᱠᱷᱚᱱ ᱠᱷᱚᱨᱚᱪ ᱟᱨ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ ᱡᱟᱦᱟᱸ ᱵᱟᱠᱤ ᱚᱱᱟ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ, ᱟᱨ ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱵᱟᱹᱱᱩᱜ (ᱫᱷᱟᱨᱟ 74(3))᱾',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ ᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ ᱢᱤᱫ ᱠᱟᱛᱮ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ: ᱡᱮᱛᱮ ᱵᱟᱹᱲᱛᱤ ᱚᱱᱟ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱟᱵᱷ, ᱥᱳᱢᱯᱚᱛᱤ ᱡᱮᱛᱮ ᱚᱠᱛᱚ ᱫᱚᱦᱚ ᱞᱮᱱᱠᱷᱟᱱ ᱦᱚᱸ (ᱫᱷᱟᱨᱟ 74(2))᱾',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱥᱳᱢᱯᱚᱛᱤ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ ᱟᱨ ᱠᱷᱚᱨᱚᱪ ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱨᱮ ᱟᱠᱷᱨᱤᱧ ᱮᱱᱟ: ᱯᱷᱟᱨᱟᱠ ᱫᱚ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱞᱚᱥ, ᱟᱨ ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱵᱟᱹᱱᱩᱜ (ᱫᱷᱟᱨᱟ 74(3))᱾',
    'No gain or loss: the block ends':
        'ᱞᱟᱵᱷ ᱦᱚᱸ ᱵᱟᱹᱱᱩᱜ, ᱞᱚᱥ ᱦᱚᱸ ᱵᱟᱹᱱᱩᱜ: ᱵᱞᱚᱠ ᱪᱟᱵᱟ ᱮᱱᱟ',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱥᱳᱢᱯᱚᱛᱤ ᱴᱷᱤᱠ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ ᱟᱨ ᱠᱷᱚᱨᱚᱪ ᱥᱟᱢᱟᱱ ᱨᱮ ᱟᱠᱷᱨᱤᱧ ᱮᱱᱟ, ᱚᱱᱟᱛᱮ ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱵᱟᱹᱱᱩᱜ (ᱫᱷᱟᱨᱟ 74(3))᱾',
    'No depreciation and no gain for 2026-27':
        '2026-27 ᱨᱮ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱦᱚᱸ ᱵᱟᱹᱱᱩᱜ, ᱞᱟᱵᱷ ᱦᱚᱸ ᱵᱟᱹᱱᱩᱜ',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ ᱯᱩᱨᱟᱹᱣ ᱪᱟᱵᱟ ᱠᱮᱫᱟ, ᱢᱮᱱᱠᱷᱟᱱ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ ᱟᱨ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ ᱢᱤᱫ ᱠᱟᱛᱮ ᱠᱷᱚᱱ ᱵᱟᱝ ᱵᱟᱹᱲᱛᱤ ᱮᱱᱟ᱾',
    'Rate for this block':
        'ᱱᱚᱣᱟ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱨᱮᱴ',
    'Depreciation for 2026-27':
        '2026-27 ᱨᱮᱭᱟᱜ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ',
    'Written-down value on 31 March 2027':
        '31 ᱢᱟᱨᱪ 2027 ᱨᱮ ᱚᱞ ᱜᱚᱱᱚᱝ (WDV)',
    'Short-term capital gain':
        'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱟᱵᱷ',
    'Short-term capital loss':
        'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱚᱥ',
    'As you entered':
        'ᱟᱢ ᱚᱞᱟᱠᱟᱫ ᱞᱮᱠᱟ',
    'First asset bought':
        'ᱯᱩᱭᱞᱩ ᱠᱤᱨᱤᱧ ᱥᱳᱢᱯᱚᱛᱤ',
    'Second asset bought':
        'ᱫᱚᱥᱟᱨ ᱠᱤᱨᱤᱧ ᱥᱳᱢᱯᱚᱛᱤ',
    'Less: sale price':
        'ᱠᱟᱴᱟᱣ: ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ',
    'Section 41(1)(c)':
        'ᱫᱷᱟᱨᱟ 41(1)(c)',
    'Depreciation at the full rate':
        'ᱯᱩᱨᱟᱹ ᱨᱮᱴ ᱨᱮ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ',
    'Depreciation at half the rate':
        'ᱟᱫᱷᱟ ᱨᱮᱴ ᱨᱮ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ',
    'Less: selling expenses':
        'ᱠᱟᱴᱟᱣ: ᱟᱠᱷᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ',
    'Section 74(2)(a)':
        'ᱫᱷᱟᱨᱟ 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'ᱠᱟᱴᱟᱣ: ᱠᱤᱨᱤᱧ ᱥᱳᱢᱯᱚᱛᱤ ᱥᱟᱶ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ',
    'Section 74(3)(a)':
        'ᱫᱷᱟᱨᱟ 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'ᱫᱷᱟᱨᱟ 74(2)(b) ᱟᱨ (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱫᱚ ᱮᱠᱮᱱ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱵᱮᱯᱟᱨ ᱞᱟᱵᱷ ᱦᱟᱵᱤᱪ ᱦᱟᱛᱟᱣ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ; ᱵᱟᱠᱤ ᱫᱚ ᱛᱟᱭᱚᱢ ᱥᱮᱨᱢᱟ ᱛᱮ ᱪᱟᱞᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 33(11))᱾',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ᱵᱞᱚᱠ ᱫᱚ ᱥᱩᱱ ᱜᱚᱱᱚᱝ ᱨᱮ ᱛᱟᱦᱮᱸᱱᱟ: ᱱᱚᱣᱟ ᱞᱮᱠᱟᱱ ᱥᱳᱢᱯᱚᱛᱤ ᱫᱩᱦᱲᱟᱹ ᱠᱤᱨᱤᱧ ᱠᱷᱟᱱ ᱜᱮ ᱫᱩᱦᱲᱟᱹ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱧᱟᱢᱚᱜᱼᱟ᱾',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱧᱟᱢᱟᱠᱟᱱ ᱥᱳᱢᱯᱚᱛᱤ ᱵᱞᱚᱠ ᱨᱮ ᱞᱟᱵᱷ ᱫᱚ ᱥᱟᱵᱟᱫ ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ, ᱥᱳᱢᱯᱚᱛᱤ ᱡᱮᱛᱮ ᱚᱠᱛᱚ ᱫᱚᱦᱚ ᱞᱮᱱᱠᱷᱟᱱ ᱦᱚᱸ, ᱚᱱᱟᱛᱮ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱮ ᱨᱮᱴ ᱵᱟᱝ ᱞᱟᱜᱟᱣᱜᱼᱟ (ᱫᱷᱟᱨᱟ 74(2) ᱟᱨ (3))᱾',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'ᱟᱠᱷᱨᱤᱧ ᱠᱷᱚᱨᱚᱪ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ ᱵᱟᱝ ᱠᱟᱹᱢᱤᱭᱟᱭ; ᱞᱟᱵᱷ ᱛᱟᱦᱮᱸᱠᱷᱟᱱ ᱜᱮ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 74(2)(a))᱾',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 ᱨᱮᱭᱟᱜ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 ᱢᱟᱨᱪ 2027 ᱨᱮ ᱵᱞᱚᱠ ᱨᱮᱭᱟᱜ ᱜᱚᱱᱚᱝ $1, ᱫᱚᱥᱟᱨ ᱥᱮᱨᱢᱟ ᱱᱚᱸᱰᱮ ᱠᱷᱚᱱ ᱮᱦᱚᱵᱚᱜᱼᱟ᱾'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱟᱵᱷ: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ᱦᱩᱰᱤᱧ ᱚᱠᱛᱮ ᱠᱮᱯᱤᱴᱟᱞ ᱞᱚᱥ: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 ᱫᱤᱱ ᱵᱮᱵᱷᱟᱨ: ᱟᱫᱷᱟ ᱨᱮᱴ'),
    ('^(\\d+) days in use: full rate$',
     '$1 ᱫᱤᱱ ᱵᱮᱵᱷᱟᱨ: ᱯᱩᱨᱟᱹ ᱨᱮᱴ'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'ᱟᱠᱷᱨᱤᱧ ᱜᱚᱱᱚᱝ ᱯᱩᱭᱞᱩ ᱯᱩᱨᱟᱹ ᱨᱮᱴ ᱜᱚᱱᱚᱝ ᱠᱷᱚᱱ, ᱛᱟᱭᱚᱢ $1 ᱫᱤᱱ ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱵᱮᱵᱷᱟᱨᱟᱠᱟᱱ ᱥᱳᱢᱯᱚᱛᱤ ᱠᱷᱚᱱ ᱠᱟᱴᱟᱣ ᱟᱠᱟᱱᱟ, ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ ᱰᱤᱯᱨᱤᱥᱤᱭᱮᱥᱚᱱ ᱛᱟᱹᱞᱤᱠᱟ ᱨᱮ ᱦᱩᱭᱩᱜ ᱞᱮᱠᱟ᱾'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
