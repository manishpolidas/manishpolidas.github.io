"""mr page mr/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='व्यवसाय मालमत्तेची विक्री आणि घसारा',
    title='व्यवसाय मालमत्तेची विक्री: घसारा, अखेरचे मूल्य आणि अल्पकालीन नफा' + " | " + C.SITE_NAME,
    desc='व्यवसाय मालमत्तेच्या ब्लॉकवर 2026-27 चा घसारा, वर्षअखेरचे लिखित मूल्य आणि विक्रीवरील अल्पकालीन भांडवली नफा, कलम 74 नुसार.',
    blurb='व्यवसायात वापरलेले यंत्र, कार किंवा संगणक विकल्यावर वर्षाचा घसारा, ब्लॉकचे अखेरचे मूल्य आणि अल्पकालीन नफा.',
    h1='व्यवसाय मालमत्तेची विक्री आणि घसारा',
    lede='वर्षाच्या सुरुवातीचे ब्लॉकचे मूल्य, तुम्ही काय खरेदी केले आणि कधीपासून वापरता, आणि काय विकले ते भरा. वर्षाचा घसारा, पुढील वर्षात जाणारे मूल्य आणि विक्रीवरील अल्पकालीन भांडवली नफा किंवा तोटा दिसेल.',
    small='एक ब्लॉक, कर वर्ष 2026-27, फक्त सामान्य घसारा (अतिरिक्त घसारा नाही), मालमत्ता फक्त व्यवसायासाठी वापरली, आणि व्यवसाय हिशोबाच्या वह्यांवर चालतो, अनुमानित कर (presumptive tax) वर नाही. घसारा वर्षाच्या नफ्यापर्यंतच घेता येतो (कलम 33(11)).' + ' ' + SHORT,
    secs=[
        ('हे कसे काम करते', [
            'एकाच प्रकारच्या मालमत्ता मिळून एक ब्लॉक होतो, ज्याच्या लिखित मूल्यावर त्याच्या दराने घसारा मिळतो (कलम 33(3), नियम 25 आणि Appendix I). वर्षात खरेदी केलेली आणि {d} दिवसांपेक्षा कमी वापरलेली मालमत्ता त्या वर्षी अर्धा दर मिळवते (कलम 33(4)).'.format(d=_R['halfDays']),
            'विक्री किंमत, भंगार मूल्यासह, ब्लॉकच्या मूल्यातून वजा होते, पण शून्याखाली नाही (कलम 41(1)(c)). आम्ही ती आधी पूर्ण दराच्या मूल्यातून, मग अर्ध्या दराच्या मालमत्तेतून वजा करतो, जसे विवरणपत्राच्या घसारा अनुसूचीत होत आले आहे; हे तुमच्या कर सल्लागाराकडून तपासून घ्या.',
            'विक्री किंमत सुरुवातीचे मूल्य, वर्षात खरेदी केलेली मालमत्ता आणि विक्रीचा खर्च मिळून त्यापेक्षा जास्त असेल, तर जेवढी जास्त तो अल्पकालीन भांडवली नफा, मालमत्ता कितीही काळ ठेवली असली तरी (कलम 74(2)).',
            'ब्लॉकमधील सर्व मालमत्ता विकली गेली तर त्या वर्षी घसारा नाही: विक्री किमतीतून विक्रीचा खर्च, सुरुवातीचे मूल्य आणि वर्षातील खरेदी वजा करून उरते तो अल्पकालीन भांडवली नफा किंवा तोटा (कलम 74(3)).',
        ]),
        ('प्रश्न', [
            'दहा वर्षे जुने यंत्र अल्पकालीन मालमत्ता का? कलम 74 घसारा मिळालेल्या मालमत्तेच्या ब्लॉकवरील प्रत्येक नफा अल्पकालीन मानते, म्हणून त्यावर दीर्घकालीन दर नाही.',
            'विक्रीचा खर्च ब्लॉकचे मूल्य कमी करतो का? नाही. ब्लॉकमधून फक्त विक्री किंमत वजा होते (कलम 41(1)(c)); खर्च फक्त नफा काढताना मोजला जातो (कलम 74(2)(a)).',
            'उत्पादकांना नवीन यंत्रसामग्रीवर मिळणारा अतिरिक्त घसारा (कलम 33(8)) इथे धरलेला नाही.',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'मालमत्तेचा ब्लॉक (block of assets)',
    'Kind of asset (its depreciation rate)':
        'मालमत्तेचा प्रकार (तिचा घसारा दर)',
    'Machinery and plant, general (15%)':
        'यंत्रसामग्री आणि प्लांट, सर्वसाधारण (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'रबर आणि प्लास्टिकच्या वस्तू बनवणाऱ्या कारखान्यांचे साचे (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'प्रदूषण नियंत्रण, ऊर्जा बचत किंवा नवीकरणीय ऊर्जेचा प्लांट (40%)',
    'Computers and computer software (40%)':
        'संगणक आणि संगणक सॉफ्टवेअर (40%)',
    'Motor cars not run on hire (15%)':
        'भाड्याने न चालणाऱ्या मोटार कार (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'भाड्याने चालणाऱ्या बस, लॉरी आणि टॅक्सी (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'मुख्यतः निवासी नसलेल्या इमारती, जसे कारखाना, हॉटेल किंवा गोदाम (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'मुख्यतः निवासी इमारती, हॉटेल किंवा बोर्डिंग हाउस नव्हे (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'पूर्णपणे तात्पुरती बांधकामे, जसे लाकडी (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'फर्निचर आणि फिटिंग, विद्युत फिटिंगसह (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'नो-हाऊ, पेटंट, कॉपीराइट, ट्रेडमार्क, परवाने, फ्रँचायझी (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'दर आयकर नियम, 2026 च्या परिशिष्ट I (Appendix I) मधून',
    'Written-down value on 1 April 2026':
        '1 एप्रिल 2026 रोजी लिखित मूल्य (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'वर्षाच्या सुरुवातीला ब्लॉकचे मूल्य: मागील वर्षाचे अखेरचे मूल्य, त्याच्या घसाऱ्यानंतर',
    'Bought during the year':
        'वर्षात खरेदी केलेले',
    'First asset bought: cost':
        'पहिली खरेदी केलेली मालमत्ता: किंमत',
    'What it cost, with freight and installation':
        'तिची किंमत, वाहतूक आणि बसवण्याच्या खर्चासह',
    'Date it was first put to use':
        'पहिल्यांदा वापर सुरू झाला ती तारीख',
    'Between 1 April 2026 and 31 March 2027':
        '1 एप्रिल 2026 ते 31 मार्च 2027 दरम्यान',
    'Second asset bought: cost':
        'दुसरी खरेदी केलेली मालमत्ता: किंमत',
    'Leave blank if none':
        'नसल्यास रिकामे ठेवा',
    'Date the second asset was first put to use':
        'दुसऱ्या मालमत्तेचा पहिल्यांदा वापर सुरू झाला ती तारीख',
    'Sold during the year':
        'वर्षात विकलेले',
    'Sale price':
        'विक्री किंमत',
    'What you got for the assets of this block you sold, with any scrap value':
        'या ब्लॉकमधील विकलेल्या मालमत्तेसाठी मिळालेली रक्कम, भंगार मूल्यासह',
    'Selling expenses':
        'विक्रीचा खर्च',
    'Brokerage, transport and other costs of the sale only':
        'दलाली, वाहतूक आणि फक्त विक्रीचे इतर खर्च',
    'Is anything left in the block after the sale?':
        'विक्रीनंतर ब्लॉकमध्ये काही शिल्लक आहे का?',
    'Yes, some assets remain':
        'होय, काही मालमत्ता शिल्लक आहे',
    'No, all were sold':
        'नाही, सर्व विकले',
    'Your block of assets':
        'तुमचा मालमत्तेचा ब्लॉक',
    'Enter the block’s value, an asset you bought or a sale.':
        'ब्लॉकचे मूल्य, खरेदी केलेली मालमत्ता किंवा विक्री भरा.',
    'Tax saved on new machinery':
        'नवीन यंत्रसामग्रीवर कर बचत',
    'Business expense calculator':
        'व्यवसाय खर्च कॅल्क्युलेटर',
    'Work out your advance tax':
        'तुमचा आगाऊ कर काढा',
    'Enter the date each asset you bought was first put to use.':
        'प्रत्येक खरेदी केलेल्या मालमत्तेचा पहिल्या वापराची तारीख भरा.',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'हे कर वर्ष 2026-27 चे गणित आहे: 1 एप्रिल 2026 ते 31 मार्च 2027 दरम्यानच्या तारखा भरा.',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ब्लॉकमधील सर्व मालमत्ता विकली गेली: विक्री किमतीतून खर्च आणि ब्लॉकचे मूल्य वजा करून उरते तो अल्पकालीन नफा, आणि या वर्षी घसारा नाही (कलम 74(3)).',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'विक्री किंमत ब्लॉकचे मूल्य आणि विक्रीचा खर्च मिळून त्यापेक्षा जास्त आहे: जेवढी जास्त, तो अल्पकालीन नफा, मालमत्ता कितीही काळ ठेवली असली तरी (कलम 74(2)).',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ब्लॉकमधील सर्व मालमत्ता तिचे मूल्य आणि खर्च यापेक्षा कमी किमतीत विकली गेली: फरक हा अल्पकालीन तोटा, आणि या वर्षी घसारा नाही (कलम 74(3)).',
    'No gain or loss: the block ends':
        'नफा नाही, तोटा नाही: ब्लॉक संपला',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ब्लॉकमधील सर्व मालमत्ता नेमकी तिचे मूल्य आणि खर्च इतक्याच किमतीत विकली गेली, म्हणून या वर्षी घसारा नाही (कलम 74(3)).',
    'No depreciation and no gain for 2026-27':
        '2026-27 मध्ये घसारा नाही आणि नफाही नाही',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'विक्री किमतीने ब्लॉकचे मूल्य पूर्ण संपवले, पण ब्लॉकचे मूल्य आणि विक्रीचा खर्च मिळून त्यापेक्षा पुढे गेली नाही.',
    'Rate for this block':
        'या ब्लॉकचा दर',
    'Depreciation for 2026-27':
        '2026-27 चा घसारा',
    'Written-down value on 31 March 2027':
        '31 मार्च 2027 रोजी लिखित मूल्य (WDV)',
    'Short-term capital gain':
        'अल्पकालीन भांडवली नफा',
    'Short-term capital loss':
        'अल्पकालीन भांडवली तोटा',
    'As you entered':
        'तुम्ही भरल्याप्रमाणे',
    'First asset bought':
        'पहिली खरेदी केलेली मालमत्ता',
    'Second asset bought':
        'दुसरी खरेदी केलेली मालमत्ता',
    'Less: sale price':
        'वजा: विक्री किंमत',
    'Section 41(1)(c)':
        'कलम 41(1)(c)',
    'Depreciation at the full rate':
        'पूर्ण दराने घसारा',
    'Depreciation at half the rate':
        'अर्ध्या दराने घसारा',
    'Less: selling expenses':
        'वजा: विक्रीचा खर्च',
    'Section 74(2)(a)':
        'कलम 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'वजा: खरेदी केलेल्या मालमत्तेसह ब्लॉकचे मूल्य',
    'Section 74(3)(a)':
        'कलम 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'कलम 74(2)(b) आणि (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'घसारा फक्त वर्षाच्या व्यवसाय नफ्यापर्यंत घेता येतो; उरलेला पुढे नेला जातो (कलम 33(11)).',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ब्लॉक शून्य मूल्यावर राहतो: या प्रकारची मालमत्ता पुन्हा खरेदी केल्यावरच त्यावर पुन्हा घसारा मिळतो.',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'घसारा मिळालेल्या मालमत्तेच्या ब्लॉकवरील नफा नेहमी अल्पकालीन असतो, मालमत्ता कितीही काळ ठेवली असली तरी, म्हणून त्यावर दीर्घकालीन दर लागत नाही (कलम 74(2) आणि (3)).',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'विक्रीचा खर्च ब्लॉकचे मूल्य कमी करत नाही; तो फक्त नफा असेल तेव्हाच मोजला जातो (कलम 74(2)(a)).',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 चा घसारा: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 मार्च 2027 रोजी ब्लॉकचे मूल्य $1 आहे, पुढील वर्षाची सुरुवात यावरून.'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अल्पकालीन भांडवली नफा: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अल्पकालीन भांडवली तोटा: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 दिवस वापर: अर्धा दर'),
    ('^(\\d+) days in use: full rate$',
     '$1 दिवस वापर: पूर्ण दर'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'विक्री किंमत आधी पूर्ण दराच्या मूल्यातून वजा केली आहे, मग $1 दिवसांपेक्षा कमी वापरलेल्या मालमत्तेतून, जसे विवरणपत्राच्या घसारा अनुसूचीत होत आले आहे.'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
