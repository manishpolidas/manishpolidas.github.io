"""gu page gu/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='વ્યવસાયિક મિલકતનું વેચાણ અને ઘસારો',
    title='વ્યવસાયિક મિલકતનું વેચાણ: ઘસારો, અંતિમ મૂલ્ય અને ટૂંકા ગાળાનો નફો' + " | " + C.SITE_NAME,
    desc='વ્યવસાયિક મિલકતના બ્લોક પર 2026-27નો ઘસારો, વર્ષાંતનું લેખિત મૂલ્ય અને વેચાણ પર ટૂંકા ગાળાનો મૂડી નફો, કલમ 74 મુજબ.',
    blurb='વ્યવસાયમાં વપરાયેલું મશીન, કાર કે કમ્પ્યુટર વેચો ત્યારે વર્ષનો ઘસારો, બ્લોકનું અંતિમ મૂલ્ય અને ટૂંકા ગાળાનો નફો.',
    h1='વ્યવસાયિક મિલકતનું વેચાણ અને ઘસારો',
    lede='વર્ષની શરૂઆતે બ્લોકનું મૂલ્ય, તમે શું ખરીદ્યું અને ક્યારથી વાપરો છો, અને શું વેચ્યું તે દાખલ કરો. વર્ષનો ઘસારો, આવતા વર્ષે જતું મૂલ્ય અને વેચાણ પર કોઈ ટૂંકા ગાળાનો મૂડી નફો કે ખોટ દેખાશે.',
    small='એક બ્લોક, કર વર્ષ 2026-27, ફક્ત સામાન્ય ઘસારો (વધારાનો ઘસારો નહીં), મિલકત ફક્ત વ્યવસાયમાં વપરાયેલી, અને વ્યવસાય હિસાબી ચોપડા પર ચાલે છે, અનુમાનિત કર (presumptive tax) પર નહીં. ઘસારો વર્ષના નફા સુધી જ લેવાય (કલમ 33(11)).' + ' ' + SHORT,
    secs=[
        ('આ કેવી રીતે કામ કરે છે', [
            'એક જ પ્રકારની મિલકતો મળીને એક બ્લોક બને, જેના લેખિત મૂલ્ય પર તેના દરે ઘસારો મળે (કલમ 33(3), નિયમ 25 અને Appendix I). વર્ષમાં ખરીદેલી અને {d} દિવસથી ઓછો ઉપયોગ થયેલી મિલકતને તે વર્ષે અડધો દર મળે (કલમ 33(4)).'.format(d=_R['halfDays']),
            'વેચાણ કિંમત, ભંગાર મૂલ્ય સહિત, બ્લોકના મૂલ્યમાંથી બાદ થાય છે, પણ શૂન્યથી નીચે નહીં (કલમ 41(1)(c)). અમે તેને પહેલાં પૂરા દરના મૂલ્યમાંથી, પછી અડધા દરની મિલકતમાંથી બાદ કરીએ છીએ, જેમ રિટર્નની ઘસારા અનુસૂચિમાં થતું આવ્યું છે; તમારા કર સલાહકાર સાથે તપાસી લો.',
            'વેચાણ કિંમત શરૂઆતનું મૂલ્ય, વર્ષમાં ખરીદેલી મિલકત અને વેચાણ ખર્ચ મળીને તેના કરતાં વધુ હોય, તો જેટલી વધુ તે ટૂંકા ગાળાનો મૂડી નફો, મિલકત ગમે તેટલો સમય રાખી હોય (કલમ 74(2)).',
            'બ્લોકની બધી મિલકત વેચાઈ જાય તો તે વર્ષે ઘસારો નહીં: વેચાણ કિંમતમાંથી વેચાણ ખર્ચ, શરૂઆતનું મૂલ્ય અને વર્ષની ખરીદી બાદ કરતાં જે બચે તે ટૂંકા ગાળાનો મૂડી નફો કે ખોટ (કલમ 74(3)).',
        ]),
        ('પ્રશ્નો', [
            'દસ વર્ષ જૂનું મશીન ટૂંકા ગાળાની મિલકત કેમ? કલમ 74 ઘસારો મળેલી મિલકતના બ્લોક પરના દરેક નફાને ટૂંકા ગાળાનો ગણે છે, તેથી તેના પર લાંબા ગાળાનો દર નથી.',
            'શું વેચાણ ખર્ચ બ્લોકનું મૂલ્ય ઘટાડે છે? ના. બ્લોકમાંથી ફક્ત વેચાણ કિંમત બાદ થાય છે (કલમ 41(1)(c)); ખર્ચ ફક્ત નફો ગણતી વખતે ગણાય છે (કલમ 74(2)(a)).',
            'ઉત્પાદકોને નવી મશીનરી પર મળતો વધારાનો ઘસારો (કલમ 33(8)) અહીં ગણ્યો નથી.',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'મિલકતનો બ્લોક (block of assets)',
    'Kind of asset (its depreciation rate)':
        'મિલકતનો પ્રકાર (તેનો ઘસારા દર)',
    'Machinery and plant, general (15%)':
        'મશીનરી અને પ્લાન્ટ, સામાન્ય (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'રબર અને પ્લાસ્ટિકનો માલ બનાવતાં કારખાનાંનાં બીબાં (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'પ્રદૂષણ નિયંત્રણ, ઊર્જા બચત કે પુનઃપ્રાપ્ય ઊર્જાનો પ્લાન્ટ (40%)',
    'Computers and computer software (40%)':
        'કમ્પ્યુટર અને કમ્પ્યુટર સોફ્ટવેર (40%)',
    'Motor cars not run on hire (15%)':
        'ભાડે ન ચાલતી મોટર કાર (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'ભાડે ચાલતી બસ, લોરી અને ટેક્સી (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'મુખ્યત્વે રહેણાક ન હોય તેવી ઇમારતો, જેમ કે કારખાનું, હોટેલ કે ગોદામ (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'મુખ્યત્વે રહેણાક ઇમારતો, હોટેલ કે બોર્ડિંગ હાઉસ નહીં (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'સંપૂર્ણ કામચલાઉ બાંધકામ, જેમ કે લાકડાનાં (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'ફર્નિચર અને ફિટિંગ, વીજળીની ફિટિંગ સહિત (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'નો-હાઉ, પેટન્ટ, કૉપિરાઇટ, ટ્રેડમાર્ક, લાઇસન્સ, ફ્રેન્ચાઇઝ (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'દરો આવકવેરા નિયમો, 2026ના પરિશિષ્ટ I (Appendix I)માંથી',
    'Written-down value on 1 April 2026':
        '1 એપ્રિલ 2026ના રોજ લેખિત મૂલ્ય (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'વર્ષની શરૂઆતે બ્લોકનું મૂલ્ય: ગયા વર્ષનું અંતિમ મૂલ્ય, તેના ઘસારા પછી',
    'Bought during the year':
        'વર્ષમાં ખરીદેલું',
    'First asset bought: cost':
        'પહેલી ખરીદેલી મિલકત: કિંમત',
    'What it cost, with freight and installation':
        'તેની કિંમત, ભાડું અને ફિટ કરવાના ખર્ચ સાથે',
    'Date it was first put to use':
        'પહેલી વાર ઉપયોગ શરૂ થયો તે તારીખ',
    'Between 1 April 2026 and 31 March 2027':
        '1 એપ્રિલ 2026 અને 31 માર્ચ 2027 વચ્ચે',
    'Second asset bought: cost':
        'બીજી ખરીદેલી મિલકત: કિંમત',
    'Leave blank if none':
        'ન હોય તો ખાલી રાખો',
    'Date the second asset was first put to use':
        'બીજી મિલકતનો પહેલી વાર ઉપયોગ શરૂ થયો તે તારીખ',
    'Sold during the year':
        'વર્ષમાં વેચેલું',
    'Sale price':
        'વેચાણ કિંમત',
    'What you got for the assets of this block you sold, with any scrap value':
        'આ બ્લોકની વેચેલી મિલકત માટે મળેલી રકમ, ભંગાર મૂલ્ય સહિત',
    'Selling expenses':
        'વેચાણ ખર્ચ',
    'Brokerage, transport and other costs of the sale only':
        'દલાલી, ભાડું અને ફક્ત વેચાણના બીજા ખર્ચ',
    'Is anything left in the block after the sale?':
        'વેચાણ પછી બ્લોકમાં કંઈ બાકી છે?',
    'Yes, some assets remain':
        'હા, થોડી મિલકત બાકી છે',
    'No, all were sold':
        'ના, બધું વેચાઈ ગયું',
    'Your block of assets':
        'તમારો મિલકતનો બ્લોક',
    'Enter the block’s value, an asset you bought or a sale.':
        'બ્લોકનું મૂલ્ય, ખરીદેલી મિલકત કે વેચાણ દાખલ કરો.',
    'Tax saved on new machinery':
        'નવી મશીનરી પર કર બચત',
    'Business expense calculator':
        'વ્યવસાય ખર્ચ કેલ્ક્યુલેટર',
    'Work out your advance tax':
        'તમારો અગાઉથી ભરવાનો કર ગણો',
    'Enter the date each asset you bought was first put to use.':
        'દરેક ખરીદેલી મિલકતનો પહેલી વાર ઉપયોગ શરૂ થયો તે તારીખ દાખલ કરો.',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'આ કર વર્ષ 2026-27ની ગણતરી છે: 1 એપ્રિલ 2026થી 31 માર્ચ 2027 વચ્ચેની તારીખો દાખલ કરો.',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'બ્લોકની બધી મિલકત વેચાઈ ગઈ: વેચાણ કિંમતમાંથી ખર્ચ અને બ્લોકનું મૂલ્ય બાદ કરતાં જે બચે તે ટૂંકા ગાળાનો નફો, અને આ વર્ષે ઘસારો નહીં (કલમ 74(3)).',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'વેચાણ કિંમત બ્લોકનું મૂલ્ય અને વેચાણ ખર્ચ મળીને તેના કરતાં વધુ છે: જેટલી વધુ, તે ટૂંકા ગાળાનો નફો, મિલકત ગમે તેટલો સમય રાખી હોય (કલમ 74(2)).',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'બ્લોકની બધી મિલકત તેના મૂલ્ય અને ખર્ચ કરતાં ઓછામાં વેચાઈ: તફાવત ટૂંકા ગાળાની ખોટ, અને આ વર્ષે ઘસારો નહીં (કલમ 74(3)).',
    'No gain or loss: the block ends':
        'ન નફો, ન ખોટ: બ્લોક પૂરો',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'બ્લોકની બધી મિલકત બરાબર તેના મૂલ્ય અને ખર્ચ જેટલામાં વેચાઈ, તેથી આ વર્ષે ઘસારો નહીં (કલમ 74(3)).',
    'No depreciation and no gain for 2026-27':
        '2026-27માં ન ઘસારો, ન નફો',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'વેચાણ કિંમતે બ્લોકનું મૂલ્ય પૂરું કર્યું, પણ બ્લોકનું મૂલ્ય અને વેચાણ ખર્ચ મળીને તેનાથી આગળ ન ગઈ.',
    'Rate for this block':
        'આ બ્લોકનો દર',
    'Depreciation for 2026-27':
        '2026-27નો ઘસારો',
    'Written-down value on 31 March 2027':
        '31 માર્ચ 2027ના રોજ લેખિત મૂલ્ય (WDV)',
    'Short-term capital gain':
        'ટૂંકા ગાળાનો મૂડી નફો',
    'Short-term capital loss':
        'ટૂંકા ગાળાની મૂડી ખોટ',
    'As you entered':
        'તમે દાખલ કર્યું તેમ',
    'First asset bought':
        'પહેલી ખરીદેલી મિલકત',
    'Second asset bought':
        'બીજી ખરીદેલી મિલકત',
    'Less: sale price':
        'બાદ: વેચાણ કિંમત',
    'Section 41(1)(c)':
        'કલમ 41(1)(c)',
    'Depreciation at the full rate':
        'પૂરા દરે ઘસારો',
    'Depreciation at half the rate':
        'અડધા દરે ઘસારો',
    'Less: selling expenses':
        'બાદ: વેચાણ ખર્ચ',
    'Section 74(2)(a)':
        'કલમ 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'બાદ: ખરીદેલી મિલકત સાથે બ્લોકનું મૂલ્ય',
    'Section 74(3)(a)':
        'કલમ 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'કલમ 74(2)(b) અને (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'ઘસારો ફક્ત વર્ષના વ્યવસાયિક નફા સુધી લઈ શકાય; બાકીનો આગળ જાય છે (કલમ 33(11)).',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'બ્લોક શૂન્ય મૂલ્યે ચાલુ રહે છે: આ પ્રકારની મિલકત ફરી ખરીદો ત્યારે જ તેના પર ફરી ઘસારો મળે.',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'ઘસારો મળેલી મિલકતના બ્લોક પરનો નફો હંમેશાં ટૂંકા ગાળાનો હોય છે, મિલકત ગમે તેટલો સમય રાખી હોય, તેથી તેના પર લાંબા ગાળાનો દર લાગતો નથી (કલમ 74(2) અને (3)).',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'વેચાણ ખર્ચ બ્લોકનું મૂલ્ય ઘટાડતો નથી; તે ફક્ત નફો હોય ત્યારે ગણાય છે (કલમ 74(2)(a)).',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27નો ઘસારો: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 માર્ચ 2027ના રોજ બ્લોકનું મૂલ્ય $1 છે, આવતા વર્ષની શરૂઆત અહીંથી.'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ટૂંકા ગાળાનો મૂડી નફો: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ટૂંકા ગાળાની મૂડી ખોટ: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 દિવસ ઉપયોગ: અડધો દર'),
    ('^(\\d+) days in use: full rate$',
     '$1 દિવસ ઉપયોગ: પૂરો દર'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'વેચાણ કિંમત પહેલાં પૂરા દરના મૂલ્યમાંથી, પછી $1 દિવસથી ઓછો ઉપયોગ થયેલી મિલકતમાંથી બાદ કરી છે, જેમ રિટર્નની ઘસારા અનુસૂચિમાં થતું આવ્યું છે.'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
