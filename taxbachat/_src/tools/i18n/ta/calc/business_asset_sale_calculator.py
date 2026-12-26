"""ta page ta/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='வணிகச் சொத்து விற்பனை மற்றும் தேய்மானம்',
    title='வணிகச் சொத்து விற்பனை: தேய்மானம், இறுதி மதிப்பு, குறுகிய கால ஆதாயம்' + " | " + C.SITE_NAME,
    desc='வணிகச் சொத்துத் தொகுதியில் 2026-27 தேய்மானம், ஆண்டு இறுதியின் எழுதப்பட்ட மதிப்பு, விற்பனையில் குறுகிய கால மூலதன ஆதாயம், பிரிவு 74 படி.',
    blurb='வணிகத்தில் பயன்படுத்திய இயந்திரம், கார் அல்லது கணினியை விற்கும்போது ஆண்டின் தேய்மானம், தொகுதியின் இறுதி மதிப்பு, குறுகிய கால ஆதாயம்.',
    h1='வணிகச் சொத்து விற்பனை மற்றும் தேய்மானம்',
    lede='ஆண்டின் தொடக்கத்தில் தொகுதியின் மதிப்பு, நீங்கள் வாங்கியது, எப்போது முதல் பயன்படுத்துகிறீர்கள், எதை விற்றீர்கள் என்பதை உள்ளிடுங்கள். ஆண்டின் தேய்மானம், அடுத்த ஆண்டுக்குச் செல்லும் மதிப்பு, விற்பனையில் குறுகிய கால மூலதன ஆதாயம் அல்லது இழப்பு தெரியும்.',
    small='ஒரு தொகுதி, வரி ஆண்டு 2026-27, சாதாரண தேய்மானம் மட்டும் (கூடுதல் தேய்மானம் இல்லை), சொத்து வணிகத்திற்கு மட்டும், வணிகம் கணக்குப் புத்தகங்களில் நடக்கிறது, அனுமான வரி (presumptive tax) இல் அல்ல. தேய்மானம் ஆண்டின் லாபம் வரை மட்டுமே (பிரிவு 33(11)).' + ' ' + SHORT,
    secs=[
        ('இது எப்படிச் செயல்படுகிறது', [
            'ஒரே வகைச் சொத்துகள் சேர்ந்து ஒரு தொகுதி, அதன் எழுதப்பட்ட மதிப்பில் அதன் விகிதத்தில் தேய்மானம் கிடைக்கும் (பிரிவு 33(3), விதி 25, Appendix I). ஆண்டில் வாங்கி {d} நாளுக்குக் குறைவாகப் பயன்படுத்திய சொத்துக்கு அந்த ஆண்டு பாதி விகிதம் (பிரிவு 33(4)).'.format(d=_R['halfDays']),
            'விற்பனை விலை, பழைய பொருள் மதிப்புடன், தொகுதியின் மதிப்பிலிருந்து கழிக்கப்படும், ஆனால் பூஜ்யத்துக்குக் கீழே அல்ல (பிரிவு 41(1)(c)). நாங்கள் அதை முதலில் முழு விகித மதிப்பிலிருந்தும், பிறகு பாதி விகிதச் சொத்துகளிலிருந்தும் கழிக்கிறோம், ரிட்டர்னின் தேய்மான அட்டவணையில் நடந்து வந்தபடி; உங்கள் வரி ஆலோசகரிடம் சரிபாருங்கள்.',
            'விற்பனை விலை தொடக்க மதிப்பு, ஆண்டில் வாங்கிய சொத்துகள், விற்பனைச் செலவுகள் சேர்ந்ததை விட அதிகமானால், அதிகமானது குறுகிய கால மூலதன ஆதாயம், சொத்துகளை எவ்வளவு காலம் வைத்திருந்தாலும் (பிரிவு 74(2)).',
            'தொகுதியின் எல்லா சொத்துகளும் விற்கப்பட்டால் அந்த ஆண்டு தேய்மானம் இல்லை: விற்பனை விலையிலிருந்து விற்பனைச் செலவுகள், தொடக்க மதிப்பு, ஆண்டின் வாங்குதல்களைக் கழித்தது குறுகிய கால மூலதன ஆதாயம் அல்லது இழப்பு (பிரிவு 74(3)).',
        ]),
        ('கேள்விகள்', [
            'பத்து ஆண்டு பழைய இயந்திரம் ஏன் குறுகிய காலச் சொத்து? பிரிவு 74 தேய்மானம் பெற்ற சொத்துகளின் தொகுதியில் எல்லா ஆதாயத்தையும் குறுகிய காலமாகக் கருதுகிறது, எனவே நீண்ட கால விகிதம் இல்லை.',
            'விற்பனைச் செலவுகள் தொகுதியின் மதிப்பைக் குறைக்குமா? இல்லை. தொகுதியிலிருந்து விற்பனை விலை மட்டுமே கழிக்கப்படும் (பிரிவு 41(1)(c)); செலவுகள் ஆதாயம் கணக்கிடும்போது மட்டுமே வரும் (பிரிவு 74(2)(a)).',
            'உற்பத்தியாளர்களுக்குப் புதிய இயந்திரங்களில் கிடைக்கும் கூடுதல் தேய்மானம் (பிரிவு 33(8)) இங்கு சேர்க்கப்படவில்லை.',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'சொத்துத் தொகுதி (block of assets)',
    'Kind of asset (its depreciation rate)':
        'சொத்தின் வகை (அதன் தேய்மான விகிதம்)',
    'Machinery and plant, general (15%)':
        'இயந்திரங்கள் மற்றும் ஆலை, பொது (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'ரப்பர், பிளாஸ்டிக் பொருள் தொழிற்சாலைகளில் பயன்படும் அச்சுகள் (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'மாசு கட்டுப்பாடு, ஆற்றல் சேமிப்பு அல்லது புதுப்பிக்கத்தக்க ஆற்றல் ஆலை (40%)',
    'Computers and computer software (40%)':
        'கணினிகள் மற்றும் கணினி மென்பொருள் (40%)',
    'Motor cars not run on hire (15%)':
        'வாடகைக்கு ஓடாத மோட்டார் கார்கள் (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'வாடகைக்கு ஓடும் பேருந்துகள், லாரிகள், டாக்சிகள் (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'முக்கியமாக குடியிருப்பு அல்லாத கட்டடங்கள், எ.கா. தொழிற்சாலை, ஹோட்டல் அல்லது கிடங்கு (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'முக்கியமாக குடியிருப்புக் கட்டடங்கள், ஹோட்டல் அல்லது தங்கும் விடுதி அல்ல (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'முற்றிலும் தற்காலிக அமைப்புகள், எ.கா. மரத்தாலானவை (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'தளவாடங்கள் மற்றும் பொருத்துதல்கள், மின் பொருத்துதல்கள் உட்பட (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'நோ-ஹவ், காப்புரிமைகள், பதிப்புரிமைகள், வர்த்தகக் குறிகள், உரிமங்கள், உரிமையாண்மைகள் (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'விகிதங்கள் வருமான வரி விதிகள், 2026 இன் பின்னிணைப்பு I (Appendix I) இலிருந்து',
    'Written-down value on 1 April 2026':
        '1 ஏப்ரல் 2026 அன்று எழுதப்பட்ட மதிப்பு (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'ஆண்டின் தொடக்கத்தில் தொகுதியின் மதிப்பு: கடந்த ஆண்டின் இறுதி மதிப்பு, அதன் தேய்மானத்திற்குப் பின்',
    'Bought during the year':
        'ஆண்டில் வாங்கியவை',
    'First asset bought: cost':
        'முதலில் வாங்கிய சொத்து: விலை',
    'What it cost, with freight and installation':
        'அதன் விலை, சரக்குக் கட்டணம், பொருத்தும் செலவுடன்',
    'Date it was first put to use':
        'முதன்முதலில் பயன்படுத்தத் தொடங்கிய தேதி',
    'Between 1 April 2026 and 31 March 2027':
        '1 ஏப்ரல் 2026 முதல் 31 மார்ச் 2027 வரை',
    'Second asset bought: cost':
        'இரண்டாவது வாங்கிய சொத்து: விலை',
    'Leave blank if none':
        'இல்லையெனில் காலியாக விடுங்கள்',
    'Date the second asset was first put to use':
        'இரண்டாவது சொத்தை முதன்முதலில் பயன்படுத்தத் தொடங்கிய தேதி',
    'Sold during the year':
        'ஆண்டில் விற்றவை',
    'Sale price':
        'விற்பனை விலை',
    'What you got for the assets of this block you sold, with any scrap value':
        'இந்தத் தொகுதியில் விற்ற சொத்துகளுக்கு நீங்கள் பெற்றது, பழைய பொருள் (scrap) மதிப்புடன்',
    'Selling expenses':
        'விற்பனைச் செலவுகள்',
    'Brokerage, transport and other costs of the sale only':
        'தரகு, போக்குவரத்து மற்றும் விற்பனைக்கு மட்டுமான பிற செலவுகள்',
    'Is anything left in the block after the sale?':
        'விற்பனைக்குப் பின் தொகுதியில் ஏதாவது மீதம் உள்ளதா?',
    'Yes, some assets remain':
        'ஆம், சில சொத்துகள் உள்ளன',
    'No, all were sold':
        'இல்லை, அனைத்தும் விற்கப்பட்டன',
    'Your block of assets':
        'உங்கள் சொத்துத் தொகுதி',
    'Enter the block’s value, an asset you bought or a sale.':
        'தொகுதியின் மதிப்பு, வாங்கிய சொத்து அல்லது விற்பனையை உள்ளிடுங்கள்.',
    'Tax saved on new machinery':
        'புதிய இயந்திரங்களில் வரிச் சேமிப்பு',
    'Business expense calculator':
        'வணிகச் செலவுக் கணிப்பான்',
    'Work out your advance tax':
        'உங்கள் முன்கூட்டிய வரியைக் கணக்கிடுங்கள்',
    'Enter the date each asset you bought was first put to use.':
        'வாங்கிய ஒவ்வொரு சொத்தையும் முதன்முதலில் பயன்படுத்திய தேதியை உள்ளிடுங்கள்.',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'இது வரி ஆண்டு 2026-27 க்கான கணக்கு: 1 ஏப்ரல் 2026 முதல் 31 மார்ச் 2027 வரையிலான தேதிகளை உள்ளிடுங்கள்.',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'தொகுதியின் எல்லா சொத்துகளும் விற்கப்பட்டன: விற்பனை விலையிலிருந்து செலவுகளையும் தொகுதியின் மதிப்பையும் கழித்தது குறுகிய கால ஆதாயம், இந்த ஆண்டு தேய்மானம் இல்லை (பிரிவு 74(3)).',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'விற்பனை விலை தொகுதியின் மதிப்பும் விற்பனைச் செலவுகளும் சேர்ந்ததை விட அதிகம்: அதிகமானது குறுகிய கால ஆதாயம், சொத்துகளை எவ்வளவு காலம் வைத்திருந்தாலும் (பிரிவு 74(2)).',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'தொகுதியின் எல்லா சொத்துகளும் அதன் மதிப்பு, செலவுகளை விடக் குறைவாக விற்கப்பட்டன: வேறுபாடு குறுகிய கால இழப்பு, இந்த ஆண்டு தேய்மானம் இல்லை (பிரிவு 74(3)).',
    'No gain or loss: the block ends':
        'ஆதாயமும் இல்லை, இழப்பும் இல்லை: தொகுதி முடிந்தது',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'தொகுதியின் எல்லா சொத்துகளும் சரியாக அதன் மதிப்பு, செலவுகளுக்குச் சமமாக விற்கப்பட்டன, எனவே இந்த ஆண்டு தேய்மானம் இல்லை (பிரிவு 74(3)).',
    'No depreciation and no gain for 2026-27':
        '2026-27 இல் தேய்மானமும் இல்லை, ஆதாயமும் இல்லை',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'விற்பனை விலை தொகுதியின் மதிப்பை முழுதும் தீர்த்தது, ஆனால் தொகுதியின் மதிப்பும் விற்பனைச் செலவுகளும் சேர்ந்ததைத் தாண்டவில்லை.',
    'Rate for this block':
        'இந்தத் தொகுதியின் விகிதம்',
    'Depreciation for 2026-27':
        '2026-27 க்கான தேய்மானம்',
    'Written-down value on 31 March 2027':
        '31 மார்ச் 2027 அன்று எழுதப்பட்ட மதிப்பு (WDV)',
    'Short-term capital gain':
        'குறுகிய கால மூலதன ஆதாயம்',
    'Short-term capital loss':
        'குறுகிய கால மூலதன இழப்பு',
    'As you entered':
        'நீங்கள் உள்ளிட்டபடி',
    'First asset bought':
        'முதலில் வாங்கிய சொத்து',
    'Second asset bought':
        'இரண்டாவது வாங்கிய சொத்து',
    'Less: sale price':
        'கழிவு: விற்பனை விலை',
    'Section 41(1)(c)':
        'பிரிவு 41(1)(c)',
    'Depreciation at the full rate':
        'முழு விகிதத்தில் தேய்மானம்',
    'Depreciation at half the rate':
        'பாதி விகிதத்தில் தேய்மானம்',
    'Less: selling expenses':
        'கழிவு: விற்பனைச் செலவுகள்',
    'Section 74(2)(a)':
        'பிரிவு 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'கழிவு: வாங்கிய சொத்துகளுடன் தொகுதியின் மதிப்பு',
    'Section 74(3)(a)':
        'பிரிவு 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'பிரிவு 74(2)(b), (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'தேய்மானம் ஆண்டின் வணிக லாபம் வரை மட்டுமே கோரலாம்; மீதி அடுத்த ஆண்டுகளுக்குச் செல்லும் (பிரிவு 33(11)).',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'தொகுதி பூஜ்ய மதிப்பில் தொடர்கிறது: இந்த வகைச் சொத்துகளை மீண்டும் வாங்கும்போதுதான் அதற்கு மீண்டும் தேய்மானம் கிடைக்கும்.',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'தேய்மானம் பெற்ற சொத்துகளின் தொகுதியில் ஆதாயம் எப்போதும் குறுகிய காலம்தான், சொத்துகளை எவ்வளவு காலம் வைத்திருந்தாலும், எனவே நீண்ட கால விகிதம் இல்லை (பிரிவு 74(2), (3)).',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'விற்பனைச் செலவுகள் தொகுதியின் மதிப்பைக் குறைப்பதில்லை; ஆதாயம் இருக்கும்போது மட்டுமே கணக்கில் வரும் (பிரிவு 74(2)(a)).',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 க்கான தேய்மானம்: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 மார்ச் 2027 அன்று தொகுதியின் மதிப்பு $1, அடுத்த ஆண்டு இங்கிருந்து தொடங்கும்.'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'குறுகிய கால மூலதன ஆதாயம்: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'குறுகிய கால மூலதன இழப்பு: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 நாள் பயன்பாடு: பாதி விகிதம்'),
    ('^(\\d+) days in use: full rate$',
     '$1 நாள் பயன்பாடு: முழு விகிதம்'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'விற்பனை விலை முதலில் முழு விகித மதிப்பிலிருந்தும், பிறகு $1 நாளுக்குக் குறைவாகப் பயன்படுத்திய சொத்துகளிலிருந்தும் கழிக்கப்பட்டது, ரிட்டர்னின் தேய்மான அட்டவணையில் நடந்து வந்தபடி.'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
