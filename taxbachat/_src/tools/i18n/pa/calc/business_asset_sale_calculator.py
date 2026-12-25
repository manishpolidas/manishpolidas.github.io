"""pa page pa/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='ਕਾਰੋਬਾਰੀ ਸੰਪਤੀ ਦੀ ਵਿਕਰੀ ਅਤੇ ਘਸਾਈ',
    title='ਕਾਰੋਬਾਰੀ ਸੰਪਤੀ ਦੀ ਵਿਕਰੀ: ਘਸਾਈ, ਆਖ਼ਰੀ ਮੁੱਲ ਅਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ' + " | " + C.SITE_NAME,
    desc='ਕਾਰੋਬਾਰੀ ਸੰਪਤੀ ਬਲਾਕ ’ਤੇ 2026-27 ਦੀ ਘਸਾਈ, ਸਾਲ ਦੇ ਅੰਤ ਦਾ ਲਿਖਤੀ ਮੁੱਲ ਅਤੇ ਵਿਕਰੀ ’ਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਲਾਭ, ਧਾਰਾ 74 ਮੁਤਾਬਕ।',
    blurb='ਕਾਰੋਬਾਰ ਵਿੱਚ ਵਰਤੀ ਮਸ਼ੀਨ, ਕਾਰ ਜਾਂ ਕੰਪਿਊਟਰ ਵੇਚਣ ’ਤੇ ਸਾਲ ਦੀ ਘਸਾਈ, ਬਲਾਕ ਦਾ ਆਖ਼ਰੀ ਮੁੱਲ ਅਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ।',
    h1='ਕਾਰੋਬਾਰੀ ਸੰਪਤੀ ਦੀ ਵਿਕਰੀ ਅਤੇ ਘਸਾਈ',
    lede='ਸਾਲ ਦੇ ਸ਼ੁਰੂ ਵਿੱਚ ਬਲਾਕ ਦਾ ਮੁੱਲ, ਤੁਸੀਂ ਕੀ ਖ਼ਰੀਦਿਆ ਅਤੇ ਕਦੋਂ ਤੋਂ ਵਰਤ ਰਹੇ ਹੋ, ਅਤੇ ਕੀ ਵੇਚਿਆ ਭਰੋ। ਸਾਲ ਦੀ ਘਸਾਈ, ਅਗਲੇ ਸਾਲ ਜਾਣ ਵਾਲਾ ਮੁੱਲ, ਅਤੇ ਵਿਕਰੀ ’ਤੇ ਕੋਈ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਲਾਭ ਜਾਂ ਘਾਟਾ ਦਿਸੇਗਾ।',
    small='ਇੱਕ ਬਲਾਕ, ਟੈਕਸ ਸਾਲ 2026-27, ਸਿਰਫ਼ ਆਮ ਘਸਾਈ (ਵਾਧੂ ਘਸਾਈ ਨਹੀਂ), ਸੰਪਤੀ ਸਿਰਫ਼ ਕਾਰੋਬਾਰ ਵਿੱਚ ਵਰਤੀ, ਅਤੇ ਕਾਰੋਬਾਰ ਹਿਸਾਬ ਦੀਆਂ ਕਿਤਾਬਾਂ ’ਤੇ ਚੱਲਦਾ ਹੈ, ਅਨੁਮਾਨਿਤ ਟੈਕਸ (presumptive tax) ’ਤੇ ਨਹੀਂ। ਘਸਾਈ ਸਾਲ ਦੇ ਮੁਨਾਫ਼ੇ ਤੱਕ ਹੀ ਲਈ ਜਾਂਦੀ ਹੈ (ਧਾਰਾ 33(11))।' + ' ' + SHORT,
    secs=[
        ('ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ', [
            'ਇੱਕੋ ਕਿਸਮ ਦੀਆਂ ਸੰਪਤੀਆਂ ਮਿਲ ਕੇ ਇੱਕ ਬਲਾਕ ਬਣਾਉਂਦੀਆਂ ਹਨ, ਜਿਸਦੇ ਲਿਖਤੀ ਮੁੱਲ ’ਤੇ ਉਸਦੀ ਦਰ ਨਾਲ ਘਸਾਈ ਮਿਲਦੀ ਹੈ (ਧਾਰਾ 33(3), ਨਿਯਮ 25 ਅਤੇ Appendix I)। ਸਾਲ ਵਿੱਚ ਖ਼ਰੀਦੀ ਅਤੇ {d} ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਵਰਤੀ ਸੰਪਤੀ ਨੂੰ ਉਸ ਸਾਲ ਅੱਧੀ ਦਰ ਮਿਲਦੀ ਹੈ (ਧਾਰਾ 33(4))।'.format(d=_R['halfDays']),
            'ਵਿਕਰੀ ਮੁੱਲ, ਕਬਾੜ ਮੁੱਲ ਸਮੇਤ, ਬਲਾਕ ਦੇ ਮੁੱਲ ਵਿੱਚੋਂ ਘਟਦਾ ਹੈ, ਪਰ ਸਿਫ਼ਰ ਤੋਂ ਹੇਠਾਂ ਨਹੀਂ (ਧਾਰਾ 41(1)(c))। ਅਸੀਂ ਇਸਨੂੰ ਪਹਿਲਾਂ ਪੂਰੀ ਦਰ ਵਾਲੇ ਮੁੱਲ ਵਿੱਚੋਂ, ਫਿਰ ਅੱਧੀ ਦਰ ਵਾਲੀਆਂ ਸੰਪਤੀਆਂ ਵਿੱਚੋਂ ਘਟਾਉਂਦੇ ਹਾਂ, ਜਿਵੇਂ ਰਿਟਰਨ ਦੀ ਘਸਾਈ ਅਨੁਸੂਚੀ ਵਿੱਚ ਹੁੰਦਾ ਆਇਆ ਹੈ; ਆਪਣੇ ਟੈਕਸ ਸਲਾਹਕਾਰ ਤੋਂ ਜਾਂਚ ਕਰਵਾ ਲਓ।',
            'ਜੇ ਵਿਕਰੀ ਮੁੱਲ ਸ਼ੁਰੂਆਤੀ ਮੁੱਲ, ਸਾਲ ਵਿੱਚ ਖ਼ਰੀਦੀਆਂ ਸੰਪਤੀਆਂ ਅਤੇ ਵਿਕਰੀ ਦੇ ਖ਼ਰਚਿਆਂ ਦੇ ਜੋੜ ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਜਿੰਨਾ ਵੱਧ ਉਹ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਲਾਭ ਹੈ, ਸੰਪਤੀਆਂ ਭਾਵੇਂ ਜਿੰਨਾ ਸਮਾਂ ਰੱਖੀਆਂ ਹੋਣ (ਧਾਰਾ 74(2))।',
            'ਜੇ ਬਲਾਕ ਦੀ ਹਰ ਸੰਪਤੀ ਵਿਕ ਜਾਵੇ, ਤਾਂ ਉਸ ਸਾਲ ਘਸਾਈ ਨਹੀਂ: ਵਿਕਰੀ ਮੁੱਲ ਵਿੱਚੋਂ ਵਿਕਰੀ ਦੇ ਖ਼ਰਚੇ, ਸ਼ੁਰੂਆਤੀ ਮੁੱਲ ਅਤੇ ਸਾਲ ਦੀ ਖ਼ਰੀਦ ਘਟਾ ਕੇ ਜੋ ਬਚੇ ਉਹ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਲਾਭ ਜਾਂ ਘਾਟਾ ਹੈ (ਧਾਰਾ 74(3))।',
        ]),
        ('ਸਵਾਲ', [
            'ਦਸ ਸਾਲ ਪੁਰਾਣੀ ਮਸ਼ੀਨ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੀ ਸੰਪਤੀ ਕਿਉਂ? ਧਾਰਾ 74 ਘਸਾਈ ਵਾਲੀਆਂ ਸੰਪਤੀਆਂ ਦੇ ਬਲਾਕ ’ਤੇ ਹਰ ਲਾਭ ਨੂੰ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਮੰਨਦੀ ਹੈ, ਇਸ ਲਈ ਇਸ ’ਤੇ ਲੰਮੇ ਸਮੇਂ ਦੀ ਦਰ ਨਹੀਂ।',
            'ਕੀ ਵਿਕਰੀ ਦੇ ਖ਼ਰਚੇ ਬਲਾਕ ਦਾ ਮੁੱਲ ਘਟਾਉਂਦੇ ਹਨ? ਨਹੀਂ। ਬਲਾਕ ਵਿੱਚੋਂ ਸਿਰਫ਼ ਵਿਕਰੀ ਮੁੱਲ ਘਟਦਾ ਹੈ (ਧਾਰਾ 41(1)(c)); ਖ਼ਰਚੇ ਸਿਰਫ਼ ਲਾਭ ਕੱਢਣ ਵੇਲੇ ਗਿਣੇ ਜਾਂਦੇ ਹਨ (ਧਾਰਾ 74(2)(a))।',
            'ਨਿਰਮਾਤਾਵਾਂ ਨੂੰ ਨਵੀਂ ਮਸ਼ੀਨਰੀ ’ਤੇ ਮਿਲਣ ਵਾਲੀ ਵਾਧੂ ਘਸਾਈ (ਧਾਰਾ 33(8)) ਇੱਥੇ ਸ਼ਾਮਲ ਨਹੀਂ।',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'ਸੰਪਤੀਆਂ ਦਾ ਬਲਾਕ (block of assets)',
    'Kind of asset (its depreciation rate)':
        'ਸੰਪਤੀ ਦੀ ਕਿਸਮ (ਇਸਦੀ ਘਸਾਈ ਦਰ)',
    'Machinery and plant, general (15%)':
        'ਮਸ਼ੀਨਰੀ ਅਤੇ ਪਲਾਂਟ, ਆਮ (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'ਰਬੜ ਅਤੇ ਪਲਾਸਟਿਕ ਦਾ ਸਮਾਨ ਬਣਾਉਣ ਵਾਲੇ ਕਾਰਖ਼ਾਨਿਆਂ ਦੇ ਸਾਂਚੇ (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'ਪ੍ਰਦੂਸ਼ਣ ਕੰਟਰੋਲ, ਊਰਜਾ ਬਚਤ ਜਾਂ ਨਵਿਆਉਣਯੋਗ ਊਰਜਾ ਦਾ ਪਲਾਂਟ (40%)',
    'Computers and computer software (40%)':
        'ਕੰਪਿਊਟਰ ਅਤੇ ਕੰਪਿਊਟਰ ਸਾਫ਼ਟਵੇਅਰ (40%)',
    'Motor cars not run on hire (15%)':
        'ਕਿਰਾਏ ’ਤੇ ਨਾ ਚੱਲਣ ਵਾਲੀਆਂ ਮੋਟਰ ਕਾਰਾਂ (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'ਕਿਰਾਏ ’ਤੇ ਚੱਲਣ ਵਾਲੀਆਂ ਬੱਸਾਂ, ਲਾਰੀਆਂ ਅਤੇ ਟੈਕਸੀਆਂ (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'ਮੁੱਖ ਤੌਰ ’ਤੇ ਰਿਹਾਇਸ਼ੀ ਨਾ ਹੋਣ ਵਾਲੀਆਂ ਇਮਾਰਤਾਂ, ਜਿਵੇਂ ਕਾਰਖ਼ਾਨਾ, ਹੋਟਲ ਜਾਂ ਗੋਦਾਮ (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'ਮੁੱਖ ਤੌਰ ’ਤੇ ਰਿਹਾਇਸ਼ੀ ਇਮਾਰਤਾਂ, ਹੋਟਲ ਜਾਂ ਬੋਰਡਿੰਗ ਹਾਊਸ ਨਹੀਂ (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'ਪੂਰੀ ਤਰ੍ਹਾਂ ਆਰਜ਼ੀ ਢਾਂਚੇ, ਜਿਵੇਂ ਲੱਕੜ ਦੇ (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'ਫ਼ਰਨੀਚਰ ਅਤੇ ਫ਼ਿਟਿੰਗ, ਬਿਜਲੀ ਦੀ ਫ਼ਿਟਿੰਗ ਸਮੇਤ (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'ਨੋ-ਹਾਊ, ਪੇਟੈਂਟ, ਕਾਪੀਰਾਈਟ, ਟ੍ਰੇਡਮਾਰਕ, ਲਾਇਸੈਂਸ, ਫ਼ਰੈਂਚਾਈਜ਼ (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'ਦਰਾਂ ਆਮਦਨ ਕਰ ਨਿਯਮ, 2026 ਦੇ ਅੰਤਿਕਾ I (Appendix I) ਤੋਂ',
    'Written-down value on 1 April 2026':
        '1 ਅਪ੍ਰੈਲ 2026 ਨੂੰ ਲਿਖਤੀ ਮੁੱਲ (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'ਸਾਲ ਦੇ ਸ਼ੁਰੂ ਵਿੱਚ ਬਲਾਕ ਦਾ ਮੁੱਲ: ਪਿਛਲੇ ਸਾਲ ਦਾ ਆਖ਼ਰੀ ਮੁੱਲ, ਉਸਦੀ ਘਸਾਈ ਤੋਂ ਬਾਅਦ',
    'Bought during the year':
        'ਸਾਲ ਵਿੱਚ ਖ਼ਰੀਦਿਆ',
    'First asset bought: cost':
        'ਪਹਿਲੀ ਖ਼ਰੀਦੀ ਸੰਪਤੀ: ਲਾਗਤ',
    'What it cost, with freight and installation':
        'ਇਸਦੀ ਲਾਗਤ, ਢੋਆ-ਢੁਆਈ ਅਤੇ ਲਗਵਾਈ ਸਮੇਤ',
    'Date it was first put to use':
        'ਪਹਿਲੀ ਵਾਰ ਵਰਤੋਂ ਸ਼ੁਰੂ ਹੋਣ ਦੀ ਤਾਰੀਖ਼',
    'Between 1 April 2026 and 31 March 2027':
        '1 ਅਪ੍ਰੈਲ 2026 ਅਤੇ 31 ਮਾਰਚ 2027 ਦੇ ਵਿਚਕਾਰ',
    'Second asset bought: cost':
        'ਦੂਜੀ ਖ਼ਰੀਦੀ ਸੰਪਤੀ: ਲਾਗਤ',
    'Leave blank if none':
        'ਨਾ ਹੋਵੇ ਤਾਂ ਖ਼ਾਲੀ ਛੱਡੋ',
    'Date the second asset was first put to use':
        'ਦੂਜੀ ਸੰਪਤੀ ਦੀ ਪਹਿਲੀ ਵਾਰ ਵਰਤੋਂ ਸ਼ੁਰੂ ਹੋਣ ਦੀ ਤਾਰੀਖ਼',
    'Sold during the year':
        'ਸਾਲ ਵਿੱਚ ਵੇਚਿਆ',
    'Sale price':
        'ਵਿਕਰੀ ਮੁੱਲ',
    'What you got for the assets of this block you sold, with any scrap value':
        'ਇਸ ਬਲਾਕ ਦੀਆਂ ਵੇਚੀਆਂ ਸੰਪਤੀਆਂ ਲਈ ਮਿਲੀ ਰਕਮ, ਕਬਾੜ ਮੁੱਲ ਸਮੇਤ',
    'Selling expenses':
        'ਵਿਕਰੀ ਦੇ ਖ਼ਰਚੇ',
    'Brokerage, transport and other costs of the sale only':
        'ਦਲਾਲੀ, ਢੋਆ-ਢੁਆਈ ਅਤੇ ਸਿਰਫ਼ ਵਿਕਰੀ ਦੇ ਹੋਰ ਖ਼ਰਚੇ',
    'Is anything left in the block after the sale?':
        'ਕੀ ਵਿਕਰੀ ਤੋਂ ਬਾਅਦ ਬਲਾਕ ਵਿੱਚ ਕੁਝ ਬਚਿਆ ਹੈ?',
    'Yes, some assets remain':
        'ਹਾਂ, ਕੁਝ ਸੰਪਤੀਆਂ ਬਚੀਆਂ ਹਨ',
    'No, all were sold':
        'ਨਹੀਂ, ਸਭ ਵਿਕ ਗਈਆਂ',
    'Your block of assets':
        'ਤੁਹਾਡਾ ਸੰਪਤੀ ਬਲਾਕ',
    'Enter the block’s value, an asset you bought or a sale.':
        'ਬਲਾਕ ਦਾ ਮੁੱਲ, ਕੋਈ ਖ਼ਰੀਦੀ ਸੰਪਤੀ ਜਾਂ ਕੋਈ ਵਿਕਰੀ ਭਰੋ।',
    'Tax saved on new machinery':
        'ਨਵੀਂ ਮਸ਼ੀਨਰੀ ’ਤੇ ਟੈਕਸ ਬੱਚਤ',
    'Business expense calculator':
        'ਕਾਰੋਬਾਰੀ ਖ਼ਰਚ ਕੈਲਕੁਲੇਟਰ',
    'Work out your advance tax':
        'ਆਪਣਾ ਅਗਾਊਂ ਟੈਕਸ ਕੱਢੋ',
    'Enter the date each asset you bought was first put to use.':
        'ਹਰ ਖ਼ਰੀਦੀ ਸੰਪਤੀ ਦੀ ਪਹਿਲੀ ਵਰਤੋਂ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ।',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'ਇਹ ਟੈਕਸ ਸਾਲ 2026-27 ਦਾ ਹਿਸਾਬ ਹੈ: 1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ 31 ਮਾਰਚ 2027 ਵਿਚਕਾਰ ਦੀਆਂ ਤਾਰੀਖ਼ਾਂ ਭਰੋ।',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ਬਲਾਕ ਦੀ ਹਰ ਸੰਪਤੀ ਵਿਕ ਗਈ: ਵਿਕਰੀ ਮੁੱਲ ਵਿੱਚੋਂ ਖ਼ਰਚੇ ਅਤੇ ਬਲਾਕ ਦਾ ਮੁੱਲ ਘਟਾ ਕੇ ਜੋ ਬਚੇ ਉਹ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ ਹੈ, ਅਤੇ ਇਸ ਸਾਲ ਕੋਈ ਘਸਾਈ ਨਹੀਂ (ਧਾਰਾ 74(3))।',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'ਵਿਕਰੀ ਮੁੱਲ ਬਲਾਕ ਦੇ ਮੁੱਲ ਅਤੇ ਵਿਕਰੀ ਦੇ ਖ਼ਰਚਿਆਂ ਦੇ ਜੋੜ ਤੋਂ ਵੱਧ ਹੈ: ਜਿੰਨਾ ਵੱਧ, ਉਹ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ ਹੈ, ਸੰਪਤੀਆਂ ਭਾਵੇਂ ਜਿੰਨਾ ਸਮਾਂ ਰੱਖੀਆਂ ਹੋਣ (ਧਾਰਾ 74(2))।',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ਬਲਾਕ ਦੀ ਹਰ ਸੰਪਤੀ ਉਸਦੇ ਮੁੱਲ ਅਤੇ ਖ਼ਰਚਿਆਂ ਤੋਂ ਘੱਟ ਵਿੱਚ ਵਿਕੀ: ਫ਼ਰਕ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਘਾਟਾ ਹੈ, ਅਤੇ ਇਸ ਸਾਲ ਕੋਈ ਘਸਾਈ ਨਹੀਂ (ਧਾਰਾ 74(3))।',
    'No gain or loss: the block ends':
        'ਨਾ ਲਾਭ, ਨਾ ਘਾਟਾ: ਬਲਾਕ ਖ਼ਤਮ',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ਬਲਾਕ ਦੀ ਹਰ ਸੰਪਤੀ ਠੀਕ ਉਸਦੇ ਮੁੱਲ ਅਤੇ ਖ਼ਰਚਿਆਂ ਦੇ ਬਰਾਬਰ ਵਿਕੀ, ਇਸ ਲਈ ਇਸ ਸਾਲ ਕੋਈ ਘਸਾਈ ਨਹੀਂ (ਧਾਰਾ 74(3))।',
    'No depreciation and no gain for 2026-27':
        '2026-27 ਵਿੱਚ ਨਾ ਘਸਾਈ, ਨਾ ਲਾਭ',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'ਵਿਕਰੀ ਮੁੱਲ ਨੇ ਬਲਾਕ ਦਾ ਮੁੱਲ ਪੂਰਾ ਘਟਾ ਦਿੱਤਾ, ਪਰ ਬਲਾਕ ਦੇ ਮੁੱਲ ਅਤੇ ਵਿਕਰੀ ਦੇ ਖ਼ਰਚਿਆਂ ਦੇ ਜੋੜ ਤੋਂ ਅੱਗੇ ਨਹੀਂ ਗਿਆ।',
    'Rate for this block':
        'ਇਸ ਬਲਾਕ ਦੀ ਦਰ',
    'Depreciation for 2026-27':
        '2026-27 ਦੀ ਘਸਾਈ',
    'Written-down value on 31 March 2027':
        '31 ਮਾਰਚ 2027 ਨੂੰ ਲਿਖਤੀ ਮੁੱਲ (WDV)',
    'Short-term capital gain':
        'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਲਾਭ',
    'Short-term capital loss':
        'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਘਾਟਾ',
    'As you entered':
        'ਜਿਵੇਂ ਤੁਸੀਂ ਭਰਿਆ',
    'First asset bought':
        'ਪਹਿਲੀ ਖ਼ਰੀਦੀ ਸੰਪਤੀ',
    'Second asset bought':
        'ਦੂਜੀ ਖ਼ਰੀਦੀ ਸੰਪਤੀ',
    'Less: sale price':
        'ਘਟਾਓ: ਵਿਕਰੀ ਮੁੱਲ',
    'Section 41(1)(c)':
        'ਧਾਰਾ 41(1)(c)',
    'Depreciation at the full rate':
        'ਪੂਰੀ ਦਰ ’ਤੇ ਘਸਾਈ',
    'Depreciation at half the rate':
        'ਅੱਧੀ ਦਰ ’ਤੇ ਘਸਾਈ',
    'Less: selling expenses':
        'ਘਟਾਓ: ਵਿਕਰੀ ਦੇ ਖ਼ਰਚੇ',
    'Section 74(2)(a)':
        'ਧਾਰਾ 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'ਘਟਾਓ: ਖ਼ਰੀਦੀਆਂ ਸੰਪਤੀਆਂ ਸਮੇਤ ਬਲਾਕ ਦਾ ਮੁੱਲ',
    'Section 74(3)(a)':
        'ਧਾਰਾ 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'ਧਾਰਾ 74(2)(b) ਅਤੇ (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'ਘਸਾਈ ਸਿਰਫ਼ ਸਾਲ ਦੇ ਕਾਰੋਬਾਰੀ ਮੁਨਾਫ਼ੇ ਤੱਕ ਲਈ ਜਾਂਦੀ ਹੈ; ਬਾਕੀ ਅੱਗੇ ਜਾਂਦੀ ਹੈ (ਧਾਰਾ 33(11))।',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ਬਲਾਕ ਸਿਫ਼ਰ ਮੁੱਲ ’ਤੇ ਬਣਿਆ ਰਹਿੰਦਾ ਹੈ: ਇਸ ਕਿਸਮ ਦੀਆਂ ਸੰਪਤੀਆਂ ਮੁੜ ਖ਼ਰੀਦਣ ’ਤੇ ਹੀ ਇਸ ’ਤੇ ਮੁੜ ਘਸਾਈ ਮਿਲੇਗੀ।',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'ਘਸਾਈ ਵਾਲੀਆਂ ਸੰਪਤੀਆਂ ਦੇ ਬਲਾਕ ’ਤੇ ਲਾਭ ਹਮੇਸ਼ਾ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਹੁੰਦਾ ਹੈ, ਸੰਪਤੀਆਂ ਭਾਵੇਂ ਜਿੰਨਾ ਸਮਾਂ ਰੱਖੀਆਂ ਹੋਣ, ਇਸ ਲਈ ਇਸ ’ਤੇ ਲੰਮੇ ਸਮੇਂ ਦੀ ਦਰ ਨਹੀਂ ਲੱਗਦੀ (ਧਾਰਾ 74(2) ਅਤੇ (3))।',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'ਵਿਕਰੀ ਦੇ ਖ਼ਰਚੇ ਬਲਾਕ ਦਾ ਮੁੱਲ ਨਹੀਂ ਘਟਾਉਂਦੇ; ਇਹ ਸਿਰਫ਼ ਲਾਭ ਹੋਣ ’ਤੇ ਗਿਣੇ ਜਾਂਦੇ ਹਨ (ਧਾਰਾ 74(2)(a))।',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 ਦੀ ਘਸਾਈ: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 ਮਾਰਚ 2027 ਨੂੰ ਬਲਾਕ ਦਾ ਮੁੱਲ $1 ਹੈ, ਅਗਲੇ ਸਾਲ ਦੀ ਸ਼ੁਰੂਆਤ ਇੱਥੋਂ।'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਲਾਭ: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਘਾਟਾ: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 ਦਿਨ ਵਰਤੋਂ: ਅੱਧੀ ਦਰ'),
    ('^(\\d+) days in use: full rate$',
     '$1 ਦਿਨ ਵਰਤੋਂ: ਪੂਰੀ ਦਰ'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'ਵਿਕਰੀ ਮੁੱਲ ਪਹਿਲਾਂ ਪੂਰੀ ਦਰ ਵਾਲੇ ਮੁੱਲ ਵਿੱਚੋਂ, ਫਿਰ $1 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਵਰਤੀਆਂ ਸੰਪਤੀਆਂ ਵਿੱਚੋਂ ਘਟਾਇਆ ਗਿਆ ਹੈ, ਜਿਵੇਂ ਰਿਟਰਨ ਦੀ ਘਸਾਈ ਅਨੁਸੂਚੀ ਵਿੱਚ ਹੁੰਦਾ ਆਇਆ ਹੈ।'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
