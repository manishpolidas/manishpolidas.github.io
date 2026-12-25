"""kn page kn/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='ವ್ಯಾಪಾರ ಆಸ್ತಿ ಮಾರಾಟ ಮತ್ತು ಸವಕಳಿ',
    title='ವ್ಯಾಪಾರ ಆಸ್ತಿ ಮಾರಾಟ: ಸವಕಳಿ, ಕೊನೆಯ ಮೌಲ್ಯ ಮತ್ತು ಅಲ್ಪಾವಧಿ ಲಾಭ' + " | " + C.SITE_NAME,
    desc='ವ್ಯಾಪಾರ ಆಸ್ತಿಗಳ ಬ್ಲಾಕ್ ಮೇಲೆ 2026-27ರ ಸವಕಳಿ, ವರ್ಷಾಂತ್ಯದ ಲಿಖಿತ ಮೌಲ್ಯ ಮತ್ತು ಮಾರಾಟದ ಅಲ್ಪಾವಧಿ ಬಂಡವಾಳ ಲಾಭ, ಸೆಕ್ಷನ್ 74ರ ಪ್ರಕಾರ.',
    blurb='ವ್ಯಾಪಾರದಲ್ಲಿ ಬಳಸಿದ ಯಂತ್ರ, ಕಾರು ಅಥವಾ ಕಂಪ್ಯೂಟರ್ ಮಾರಿದಾಗ ವರ್ಷದ ಸವಕಳಿ, ಬ್ಲಾಕ್\u200cನ ಕೊನೆಯ ಮೌಲ್ಯ ಮತ್ತು ಅಲ್ಪಾವಧಿ ಲಾಭ.',
    h1='ವ್ಯಾಪಾರ ಆಸ್ತಿ ಮಾರಾಟ ಮತ್ತು ಸವಕಳಿ',
    lede='ವರ್ಷದ ಆರಂಭದಲ್ಲಿ ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯ, ನೀವು ಏನು ಖರೀದಿಸಿದಿರಿ ಮತ್ತು ಯಾವಾಗಿನಿಂದ ಬಳಸುತ್ತಿದ್ದೀರಿ, ಏನು ಮಾರಿದಿರಿ ನಮೂದಿಸಿ. ವರ್ಷದ ಸವಕಳಿ, ಮುಂದಿನ ವರ್ಷಕ್ಕೆ ಹೋಗುವ ಮೌಲ್ಯ ಮತ್ತು ಮಾರಾಟದ ಅಲ್ಪಾವಧಿ ಬಂಡವಾಳ ಲಾಭ ಅಥವಾ ನಷ್ಟ ಕಾಣುತ್ತದೆ.',
    small='ಒಂದು ಬ್ಲಾಕ್, ತೆರಿಗೆ ವರ್ಷ 2026-27, ಸಾಮಾನ್ಯ ಸವಕಳಿ ಮಾತ್ರ (ಹೆಚ್ಚುವರಿ ಸವಕಳಿ ಇಲ್ಲ), ಆಸ್ತಿ ವ್ಯಾಪಾರಕ್ಕೆ ಮಾತ್ರ ಬಳಕೆ, ವ್ಯಾಪಾರ ಲೆಕ್ಕಪುಸ್ತಕಗಳ ಮೇಲೆ ನಡೆಯುತ್ತದೆ, ಅಂದಾಜು ತೆರಿಗೆ (presumptive tax) ಮೇಲಲ್ಲ. ಸವಕಳಿ ವರ್ಷದ ಲಾಭದವರೆಗೆ ಮಾತ್ರ (ಸೆಕ್ಷನ್ 33(11)).' + ' ' + SHORT,
    secs=[
        ('ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ', [
            'ಒಂದೇ ಬಗೆಯ ಆಸ್ತಿಗಳು ಸೇರಿ ಒಂದು ಬ್ಲಾಕ್, ಅದರ ಲಿಖಿತ ಮೌಲ್ಯದ ಮೇಲೆ ಅದರ ದರದಲ್ಲಿ ಸವಕಳಿ ಸಿಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 33(3), ನಿಯಮ 25 ಮತ್ತು Appendix I). ವರ್ಷದಲ್ಲಿ ಖರೀದಿಸಿ {d} ದಿನಕ್ಕಿಂತ ಕಡಿಮೆ ಬಳಸಿದ ಆಸ್ತಿಗೆ ಆ ವರ್ಷ ಅರ್ಧ ದರ (ಸೆಕ್ಷನ್ 33(4)).'.format(d=_R['halfDays']),
            'ಮಾರಾಟ ಬೆಲೆ, ಗುಜರಿ ಮೌಲ್ಯ ಸೇರಿ, ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯದಿಂದ ಕಳೆಯಲಾಗುತ್ತದೆ, ಆದರೆ ಶೂನ್ಯಕ್ಕಿಂತ ಕೆಳಗೆ ಅಲ್ಲ (ಸೆಕ್ಷನ್ 41(1)(c)). ನಾವು ಅದನ್ನು ಮೊದಲು ಪೂರ್ಣ ದರದ ಮೌಲ್ಯದಿಂದ, ನಂತರ ಅರ್ಧ ದರದ ಆಸ್ತಿಗಳಿಂದ ಕಳೆಯುತ್ತೇವೆ, ರಿಟರ್ನ್\u200cನ ಸವಕಳಿ ಅನುಸೂಚಿಯಲ್ಲಿ ನಡೆದುಕೊಂಡು ಬಂದಂತೆ; ನಿಮ್ಮ ತೆರಿಗೆ ಸಲಹೆಗಾರರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ.',
            'ಮಾರಾಟ ಬೆಲೆ ಆರಂಭದ ಮೌಲ್ಯ, ವರ್ಷದಲ್ಲಿ ಖರೀದಿಸಿದ ಆಸ್ತಿಗಳು ಮತ್ತು ಮಾರಾಟದ ವೆಚ್ಚ ಸೇರಿದ್ದಕ್ಕಿಂತ ಹೆಚ್ಚಾದರೆ, ಹೆಚ್ಚಾದಷ್ಟು ಅಲ್ಪಾವಧಿ ಬಂಡವಾಳ ಲಾಭ, ಆಸ್ತಿಗಳನ್ನು ಎಷ್ಟು ಕಾಲ ಇಟ್ಟುಕೊಂಡರೂ (ಸೆಕ್ಷನ್ 74(2)).',
            'ಬ್ಲಾಕ್\u200cನ ಪ್ರತಿ ಆಸ್ತಿಯೂ ಮಾರಾಟವಾದರೆ ಆ ವರ್ಷ ಸವಕಳಿ ಇಲ್ಲ: ಮಾರಾಟ ಬೆಲೆಯಿಂದ ಮಾರಾಟದ ವೆಚ್ಚ, ಆರಂಭದ ಮೌಲ್ಯ ಮತ್ತು ವರ್ಷದ ಖರೀದಿ ಕಳೆದು ಉಳಿದದ್ದು ಅಲ್ಪಾವಧಿ ಬಂಡವಾಳ ಲಾಭ ಅಥವಾ ನಷ್ಟ (ಸೆಕ್ಷನ್ 74(3)).',
        ]),
        ('ಪ್ರಶ್ನೆಗಳು', [
            'ಹತ್ತು ವರ್ಷ ಹಳೆಯ ಯಂತ್ರ ಅಲ್ಪಾವಧಿ ಆಸ್ತಿ ಏಕೆ? ಸೆಕ್ಷನ್ 74 ಸವಕಳಿ ಪಡೆದ ಆಸ್ತಿಗಳ ಬ್ಲಾಕ್ ಮೇಲಿನ ಪ್ರತಿ ಲಾಭವನ್ನೂ ಅಲ್ಪಾವಧಿ ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ದೀರ್ಘಾವಧಿ ದರವಿಲ್ಲ.',
            'ಮಾರಾಟದ ವೆಚ್ಚಗಳು ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯವನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತವೆಯೇ? ಇಲ್ಲ. ಬ್ಲಾಕ್\u200cನಿಂದ ಮಾರಾಟ ಬೆಲೆ ಮಾತ್ರ ಕಳೆಯುತ್ತದೆ (ಸೆಕ್ಷನ್ 41(1)(c)); ವೆಚ್ಚಗಳು ಲಾಭ ಲೆಕ್ಕ ಹಾಕುವಾಗ ಮಾತ್ರ ಬರುತ್ತವೆ (ಸೆಕ್ಷನ್ 74(2)(a)).',
            'ತಯಾರಕರಿಗೆ ಹೊಸ ಯಂತ್ರೋಪಕರಣಗಳ ಮೇಲೆ ಸಿಗುವ ಹೆಚ್ಚುವರಿ ಸವಕಳಿ (ಸೆಕ್ಷನ್ 33(8)) ಇಲ್ಲಿ ಸೇರಿಸಿಲ್ಲ.',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'ಆಸ್ತಿಗಳ ಬ್ಲಾಕ್ (block of assets)',
    'Kind of asset (its depreciation rate)':
        'ಆಸ್ತಿಯ ಬಗೆ (ಅದರ ಸವಕಳಿ ದರ)',
    'Machinery and plant, general (15%)':
        'ಯಂತ್ರೋಪಕರಣ ಮತ್ತು ಘಟಕ, ಸಾಮಾನ್ಯ (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'ರಬ್ಬರ್ ಮತ್ತು ಪ್ಲಾಸ್ಟಿಕ್ ವಸ್ತು ಕಾರ್ಖಾನೆಗಳಲ್ಲಿ ಬಳಸುವ ಅಚ್ಚುಗಳು (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'ಮಾಲಿನ್ಯ ನಿಯಂತ್ರಣ, ಇಂಧನ ಉಳಿತಾಯ ಅಥವಾ ನವೀಕರಿಸಬಹುದಾದ ಇಂಧನ ಘಟಕ (40%)',
    'Computers and computer software (40%)':
        'ಕಂಪ್ಯೂಟರ್ ಮತ್ತು ಕಂಪ್ಯೂಟರ್ ಸಾಫ್ಟ್\u200cವೇರ್ (40%)',
    'Motor cars not run on hire (15%)':
        'ಬಾಡಿಗೆಗೆ ಓಡಿಸದ ಮೋಟಾರು ಕಾರುಗಳು (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'ಬಾಡಿಗೆಗೆ ಓಡುವ ಬಸ್, ಲಾರಿ ಮತ್ತು ಟ್ಯಾಕ್ಸಿಗಳು (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'ಮುಖ್ಯವಾಗಿ ವಸತಿಯಲ್ಲದ ಕಟ್ಟಡಗಳು, ಉದಾ. ಕಾರ್ಖಾನೆ, ಹೋಟೆಲ್ ಅಥವಾ ಗೋದಾಮು (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'ಮುಖ್ಯವಾಗಿ ವಸತಿ ಕಟ್ಟಡಗಳು, ಹೋಟೆಲ್ ಅಥವಾ ಬೋರ್ಡಿಂಗ್ ಹೌಸ್ ಅಲ್ಲ (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'ಸಂಪೂರ್ಣ ತಾತ್ಕಾಲಿಕ ರಚನೆಗಳು, ಉದಾ. ಮರದವು (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'ಪೀಠೋಪಕರಣ ಮತ್ತು ಫಿಟ್ಟಿಂಗ್\u200cಗಳು, ವಿದ್ಯುತ್ ಫಿಟ್ಟಿಂಗ್ ಸೇರಿ (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'ನೋ-ಹೌ, ಪೇಟೆಂಟ್, ಕಾಪಿರೈಟ್, ಟ್ರೇಡ್\u200cಮಾರ್ಕ್, ಪರವಾನಗಿ, ಫ್ರಾಂಚೈಸ್ (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'ದರಗಳು ಆದಾಯ ತೆರಿಗೆ ನಿಯಮಗಳು, 2026ರ ಅನುಬಂಧ I (Appendix I) ನಿಂದ',
    'Written-down value on 1 April 2026':
        '1 ಏಪ್ರಿಲ್ 2026ರಂದು ಲಿಖಿತ ಮೌಲ್ಯ (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'ವರ್ಷದ ಆರಂಭದಲ್ಲಿ ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯ: ಹಿಂದಿನ ವರ್ಷದ ಕೊನೆಯ ಮೌಲ್ಯ, ಅದರ ಸವಕಳಿಯ ನಂತರ',
    'Bought during the year':
        'ವರ್ಷದಲ್ಲಿ ಖರೀದಿಸಿದ್ದು',
    'First asset bought: cost':
        'ಮೊದಲು ಖರೀದಿಸಿದ ಆಸ್ತಿ: ವೆಚ್ಚ',
    'What it cost, with freight and installation':
        'ಅದರ ವೆಚ್ಚ, ಸಾಗಣೆ ಮತ್ತು ಅಳವಡಿಕೆ ಸೇರಿ',
    'Date it was first put to use':
        'ಮೊದಲ ಬಾರಿ ಬಳಕೆ ಆರಂಭವಾದ ದಿನಾಂಕ',
    'Between 1 April 2026 and 31 March 2027':
        '1 ಏಪ್ರಿಲ್ 2026 ಮತ್ತು 31 ಮಾರ್ಚ್ 2027ರ ನಡುವೆ',
    'Second asset bought: cost':
        'ಎರಡನೇ ಖರೀದಿಸಿದ ಆಸ್ತಿ: ವೆಚ್ಚ',
    'Leave blank if none':
        'ಇಲ್ಲದಿದ್ದರೆ ಖಾಲಿ ಬಿಡಿ',
    'Date the second asset was first put to use':
        'ಎರಡನೇ ಆಸ್ತಿಯ ಮೊದಲ ಬಳಕೆ ಆರಂಭವಾದ ದಿನಾಂಕ',
    'Sold during the year':
        'ವರ್ಷದಲ್ಲಿ ಮಾರಿದ್ದು',
    'Sale price':
        'ಮಾರಾಟ ಬೆಲೆ',
    'What you got for the assets of this block you sold, with any scrap value':
        'ಈ ಬ್ಲಾಕ್\u200cನಲ್ಲಿ ಮಾರಿದ ಆಸ್ತಿಗಳಿಗೆ ನಿಮಗೆ ಸಿಕ್ಕಿದ್ದು, ಗುಜರಿ ಮೌಲ್ಯ ಸೇರಿ',
    'Selling expenses':
        'ಮಾರಾಟದ ವೆಚ್ಚಗಳು',
    'Brokerage, transport and other costs of the sale only':
        'ದಲ್ಲಾಳಿ, ಸಾಗಣೆ ಮತ್ತು ಮಾರಾಟಕ್ಕೆ ಮಾತ್ರದ ಇತರ ವೆಚ್ಚಗಳು',
    'Is anything left in the block after the sale?':
        'ಮಾರಾಟದ ನಂತರ ಬ್ಲಾಕ್\u200cನಲ್ಲಿ ಏನಾದರೂ ಉಳಿದಿದೆಯೇ?',
    'Yes, some assets remain':
        'ಹೌದು, ಕೆಲವು ಆಸ್ತಿಗಳು ಉಳಿದಿವೆ',
    'No, all were sold':
        'ಇಲ್ಲ, ಎಲ್ಲ ಮಾರಾಟವಾಗಿವೆ',
    'Your block of assets':
        'ನಿಮ್ಮ ಆಸ್ತಿಗಳ ಬ್ಲಾಕ್',
    'Enter the block’s value, an asset you bought or a sale.':
        'ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯ, ಖರೀದಿಸಿದ ಆಸ್ತಿ ಅಥವಾ ಮಾರಾಟವನ್ನು ನಮೂದಿಸಿ.',
    'Tax saved on new machinery':
        'ಹೊಸ ಯಂತ್ರೋಪಕರಣಗಳ ಮೇಲೆ ತೆರಿಗೆ ಉಳಿತಾಯ',
    'Business expense calculator':
        'ವ್ಯಾಪಾರ ವೆಚ್ಚ ಕ್ಯಾಲ್ಕುಲೇಟರ್',
    'Work out your advance tax':
        'ನಿಮ್ಮ ಮುಂಗಡ ತೆರಿಗೆ ಲೆಕ್ಕ ಹಾಕಿ',
    'Enter the date each asset you bought was first put to use.':
        'ಖರೀದಿಸಿದ ಪ್ರತಿ ಆಸ್ತಿಯ ಮೊದಲ ಬಳಕೆಯ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'ಇದು ತೆರಿಗೆ ವರ್ಷ 2026-27ರ ಲೆಕ್ಕ: 1 ಏಪ್ರಿಲ್ 2026ರಿಂದ 31 ಮಾರ್ಚ್ 2027ರ ನಡುವಿನ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ಬ್ಲಾಕ್\u200cನ ಪ್ರತಿ ಆಸ್ತಿಯೂ ಮಾರಾಟವಾಗಿದೆ: ಮಾರಾಟ ಬೆಲೆಯಿಂದ ವೆಚ್ಚ ಮತ್ತು ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯ ಕಳೆದು ಉಳಿದದ್ದು ಅಲ್ಪಾವಧಿ ಲಾಭ, ಈ ವರ್ಷ ಸವಕಳಿ ಇಲ್ಲ (ಸೆಕ್ಷನ್ 74(3)).',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'ಮಾರಾಟ ಬೆಲೆ ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯ ಮತ್ತು ಮಾರಾಟದ ವೆಚ್ಚ ಸೇರಿದ್ದಕ್ಕಿಂತ ಹೆಚ್ಚು: ಹೆಚ್ಚಾದಷ್ಟು ಅಲ್ಪಾವಧಿ ಲಾಭ, ಆಸ್ತಿಗಳನ್ನು ಎಷ್ಟು ಕಾಲ ಇಟ್ಟುಕೊಂಡರೂ (ಸೆಕ್ಷನ್ 74(2)).',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ಬ್ಲಾಕ್\u200cನ ಪ್ರತಿ ಆಸ್ತಿಯೂ ಅದರ ಮೌಲ್ಯ ಮತ್ತು ವೆಚ್ಚಕ್ಕಿಂತ ಕಡಿಮೆಗೆ ಮಾರಾಟವಾಗಿದೆ: ವ್ಯತ್ಯಾಸ ಅಲ್ಪಾವಧಿ ನಷ್ಟ, ಈ ವರ್ಷ ಸವಕಳಿ ಇಲ್ಲ (ಸೆಕ್ಷನ್ 74(3)).',
    'No gain or loss: the block ends':
        'ಲಾಭವೂ ಇಲ್ಲ, ನಷ್ಟವೂ ಇಲ್ಲ: ಬ್ಲಾಕ್ ಮುಗಿದಿದೆ',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ಬ್ಲಾಕ್\u200cನ ಪ್ರತಿ ಆಸ್ತಿಯೂ ಸರಿಯಾಗಿ ಅದರ ಮೌಲ್ಯ ಮತ್ತು ವೆಚ್ಚಕ್ಕೆ ಸಮನಾಗಿ ಮಾರಾಟವಾಗಿದೆ, ಆದ್ದರಿಂದ ಈ ವರ್ಷ ಸವಕಳಿ ಇಲ್ಲ (ಸೆಕ್ಷನ್ 74(3)).',
    'No depreciation and no gain for 2026-27':
        '2026-27ರಲ್ಲಿ ಸವಕಳಿಯೂ ಇಲ್ಲ, ಲಾಭವೂ ಇಲ್ಲ',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'ಮಾರಾಟ ಬೆಲೆ ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯವನ್ನು ಪೂರ್ತಿ ಕಳೆಯಿತು, ಆದರೆ ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯ ಮತ್ತು ಮಾರಾಟದ ವೆಚ್ಚ ಸೇರಿದ್ದನ್ನು ದಾಟಲಿಲ್ಲ.',
    'Rate for this block':
        'ಈ ಬ್ಲಾಕ್\u200cನ ದರ',
    'Depreciation for 2026-27':
        '2026-27ರ ಸವಕಳಿ',
    'Written-down value on 31 March 2027':
        '31 ಮಾರ್ಚ್ 2027ರಂದು ಲಿಖಿತ ಮೌಲ್ಯ (WDV)',
    'Short-term capital gain':
        'ಅಲ್ಪಾವಧಿ ಬಂಡವಾಳ ಲಾಭ',
    'Short-term capital loss':
        'ಅಲ್ಪಾವಧಿ ಬಂಡವಾಳ ನಷ್ಟ',
    'As you entered':
        'ನೀವು ನಮೂದಿಸಿದಂತೆ',
    'First asset bought':
        'ಮೊದಲು ಖರೀದಿಸಿದ ಆಸ್ತಿ',
    'Second asset bought':
        'ಎರಡನೇ ಖರೀದಿಸಿದ ಆಸ್ತಿ',
    'Less: sale price':
        'ಕಳೆ: ಮಾರಾಟ ಬೆಲೆ',
    'Section 41(1)(c)':
        'ಸೆಕ್ಷನ್ 41(1)(c)',
    'Depreciation at the full rate':
        'ಪೂರ್ಣ ದರದಲ್ಲಿ ಸವಕಳಿ',
    'Depreciation at half the rate':
        'ಅರ್ಧ ದರದಲ್ಲಿ ಸವಕಳಿ',
    'Less: selling expenses':
        'ಕಳೆ: ಮಾರಾಟದ ವೆಚ್ಚಗಳು',
    'Section 74(2)(a)':
        'ಸೆಕ್ಷನ್ 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'ಕಳೆ: ಖರೀದಿಸಿದ ಆಸ್ತಿಗಳು ಸೇರಿ ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯ',
    'Section 74(3)(a)':
        'ಸೆಕ್ಷನ್ 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'ಸೆಕ್ಷನ್ 74(2)(b) ಮತ್ತು (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'ಸವಕಳಿಯನ್ನು ವರ್ಷದ ವ್ಯಾಪಾರ ಲಾಭದವರೆಗೆ ಮಾತ್ರ ಪಡೆಯಬಹುದು; ಉಳಿದದ್ದು ಮುಂದಿನ ವರ್ಷಗಳಿಗೆ ಹೋಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 33(11)).',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ಬ್ಲಾಕ್ ಶೂನ್ಯ ಮೌಲ್ಯದಲ್ಲಿ ಉಳಿಯುತ್ತದೆ: ಈ ಬಗೆಯ ಆಸ್ತಿಗಳನ್ನು ಮತ್ತೆ ಖರೀದಿಸಿದಾಗ ಮಾತ್ರ ಅದಕ್ಕೆ ಮತ್ತೆ ಸವಕಳಿ ಸಿಗುತ್ತದೆ.',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'ಸವಕಳಿ ಪಡೆದ ಆಸ್ತಿಗಳ ಬ್ಲಾಕ್ ಮೇಲಿನ ಲಾಭ ಯಾವಾಗಲೂ ಅಲ್ಪಾವಧಿ, ಆಸ್ತಿಗಳನ್ನು ಎಷ್ಟು ಕಾಲ ಇಟ್ಟುಕೊಂಡರೂ, ಆದ್ದರಿಂದ ಅದಕ್ಕೆ ದೀರ್ಘಾವಧಿ ದರವಿಲ್ಲ (ಸೆಕ್ಷನ್ 74(2) ಮತ್ತು (3)).',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'ಮಾರಾಟದ ವೆಚ್ಚಗಳು ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯವನ್ನು ಕಡಿಮೆ ಮಾಡುವುದಿಲ್ಲ; ಲಾಭವಿದ್ದಾಗ ಮಾತ್ರ ಅವು ಲೆಕ್ಕಕ್ಕೆ ಬರುತ್ತವೆ (ಸೆಕ್ಷನ್ 74(2)(a)).',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27ರ ಸವಕಳಿ: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 ಮಾರ್ಚ್ 2027ರಂದು ಬ್ಲಾಕ್\u200cನ ಮೌಲ್ಯ $1, ಮುಂದಿನ ವರ್ಷ ಇಲ್ಲಿಂದಲೇ ಆರಂಭ.'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ಅಲ್ಪಾವಧಿ ಬಂಡವಾಳ ಲಾಭ: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ಅಲ್ಪಾವಧಿ ಬಂಡವಾಳ ನಷ್ಟ: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 ದಿನ ಬಳಕೆ: ಅರ್ಧ ದರ'),
    ('^(\\d+) days in use: full rate$',
     '$1 ದಿನ ಬಳಕೆ: ಪೂರ್ಣ ದರ'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'ಮಾರಾಟ ಬೆಲೆಯನ್ನು ಮೊದಲು ಪೂರ್ಣ ದರದ ಮೌಲ್ಯದಿಂದ, ನಂತರ $1 ದಿನಕ್ಕಿಂತ ಕಡಿಮೆ ಬಳಸಿದ ಆಸ್ತಿಗಳಿಂದ ಕಳೆಯಲಾಗಿದೆ, ರಿಟರ್ನ್\u200cನ ಸವಕಳಿ ಅನುಸೂಚಿಯಲ್ಲಿ ನಡೆದುಕೊಂಡು ಬಂದಂತೆ.'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
