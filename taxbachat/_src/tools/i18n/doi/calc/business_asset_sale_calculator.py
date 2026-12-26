"""doi page doi/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='कारोबारी संपत्ति दी बिक्री ते घसाई',
    title='कारोबारी संपत्ति दी बिक्री: घसाई, आखरी मुल्ल ते थोड़े समें दा लाह्' + " | " + C.SITE_NAME,
    desc='कारोबारी संपत्ति दे ब्लॉक पर 2026-27 दी घसाई, ब’रे दे अंत दा लिखत मुल्ल ते बिक्री पर थोड़े समें दा पूंजी लाह्, धारा 74 मताबक।',
    blurb='कारोबार च बरती दी मशीन, कार जां कंप्यूटर बेचने पर ब’रे दी घसाई, ब्लॉक दा आखरी मुल्ल ते थोड़े समें दा लाह्।',
    h1='कारोबारी संपत्ति दी बिक्री ते घसाई',
    lede='ब’रे दे शुरू च ब्लॉक दा मुल्ल, तुसें केह् खरीदेआ ते कदूं थमां बरता करदे ओ, ते केह् बेचेआ, भरो। ब’रे दी घसाई, अगले ब’रे जाने आह्\u200cला मुल्ल, ते बिक्री पर कोई थोड़े समें दा पूंजी लाह् जां घाटा दिक्खग।',
    small='इक ब्लॉक, टैक्स ब’रा 2026-27, सिर्फ आम घसाई (बाद्धू घसाई नेईं), संपत्ति सिर्फ कारोबार च बरती दी, ते कारोबार खातें पर चलदा ऐ, अंदाजी टैक्स (presumptive tax) पर नेईं। घसाई ब’रे दे मुनाफे तगर गै (धारा 33(11))।' + ' ' + SHORT,
    secs=[
        ('एह् कि’यां कम्म करदा ऐ', [
            'इक्कै किस्म दी संपत्ति रली-मिली इक ब्लॉक बनांदी ऐ, जिसदे लिखत मुल्ल पर उसदी दर कन्नै घसाई मिलदी ऐ (धारा 33(3), नियम 25 ते Appendix I)। ब’रे च खरीदी दी ते {d} दिनें थमां घट्ट बरती दी संपत्ति गी उस ब’रे अद्धी दर मिलदी ऐ (धारा 33(4))।'.format(d=_R['halfDays']),
            'बिक्री मुल्ल, कबाड़ मुल्ल समेत, ब्लॉक दे मुल्ल चा घटदा ऐ, पर सिफर थमां थल्लै नेईं (धारा 41(1)(c))। अस इसगी पैह्\u200cलें पूरी दर आह्\u200cले मुल्ल चा, फ्ही अद्धी दर आह्\u200cली संपत्ति चा घटांदे आं, जि’यां रिटर्न दी घसाई अनुसूची च होंदा आया ऐ; अपने टैक्स सलाहकार कोला जांच करवाई लैओ।',
            'जेकर बिक्री मुल्ल शुरुआती मुल्ल, ब’रे च खरीदी दी संपत्ति ते बिक्री दे खर्चें दे जोड़ थमां मता ऐ, तां जिन्ना मता ओह् थोड़े समें दा पूंजी लाह् ऐ, संपत्ति भाएं जिन्ना चिर रक्खी होऐ (धारा 74(2))।',
            'जेकर ब्लॉक दी हर संपत्ति बिकी जा, तां उस ब’रे घसाई नेईं: बिक्री मुल्ल चा बिक्री दे खर्चे, शुरुआती मुल्ल ते ब’रे दी खरीद घटाइयै जो बचै ओह् थोड़े समें दा पूंजी लाह् जां घाटा ऐ (धारा 74(3))।',
        ]),
        ('सुआल', [
            'दस ब’रे पराना मशीन थोड़े समें दी संपत्ति कीऽ? धारा 74 घसाई आह्\u200cली संपत्ति दे ब्लॉक पर हर लाह् गी थोड़े समें दा मनदी ऐ, इस करी इस पर लम्मे समें दी दर नेईं।',
            'केह् बिक्री दे खर्चे ब्लॉक दा मुल्ल घटांदे न? नेईं। ब्लॉक चा सिर्फ बिक्री मुल्ल घटदा ऐ (धारा 41(1)(c)); खर्चे सिर्फ लाह् कड्डने बेल्लै गिने जंदे न (धारा 74(2)(a))।',
            'निर्माताएं गी नमीं मशीनरी पर मिलने आह्\u200cली बाद्धू घसाई (धारा 33(8)) इत्थै शामल नेईं।',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'संपत्ति दा ब्लॉक (block of assets)',
    'Kind of asset (its depreciation rate)':
        'संपत्ति दी किस्म (उसदी घसाई दर)',
    'Machinery and plant, general (15%)':
        'मशीनरी ते प्लांट, आम (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'रबड़ ते प्लास्टिक दा समान बनाने आह्\u200cले कारखानें दे सांचे (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'प्रदूशण कंट्रोल, ऊर्जा बचत जां नमीं होने आह्\u200cली ऊर्जा दा प्लांट (40%)',
    'Computers and computer software (40%)':
        'कंप्यूटर ते कंप्यूटर सॉफ्टवेयर (40%)',
    'Motor cars not run on hire (15%)':
        'भाड़े पर नेईं चलने आह्\u200cली मोटर कारां (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'भाड़े पर चलने आह्\u200cलियां बस्सां, लारियां ते टैक्सियां (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'मुक्ख तौर पर रिहायशी नेईं होने आह्\u200cलियां इमारतां, जि’यां कारखाना, होटल जां गोदाम (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'मुक्ख तौर पर रिहायशी इमारतां, होटल जां बोर्डिंग हाउस नेईं (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'पूरी चाल्ली आरजी ढांचे, जि’यां लकड़ी दे (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'फर्नीचर ते फिटिंग, बिजली दी फिटिंग समेत (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'नो-हाउ, पेटेंट, कॉपीराइट, ट्रेडमार्क, लाइसेंस, फ्रेंचाइज (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'दरां आमदन कर नियम, 2026 दे परिशिश्ट I (Appendix I) थमां',
    'Written-down value on 1 April 2026':
        '1 अप्रैल 2026 गी लिखत मुल्ल (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'ब’रे दे शुरू च ब्लॉक दा मुल्ल: पिछले ब’रे दा आखरी मुल्ल, उसदी घसाई परैंत',
    'Bought during the year':
        'ब’रे च खरीदेआ',
    'First asset bought: cost':
        'पैह्\u200cली खरीदी संपत्ति: लागत',
    'What it cost, with freight and installation':
        'इसदी लागत, ढुआई ते लुआई समेत',
    'Date it was first put to use':
        'जिस तरीक थमां पैह्\u200cली बारी बरतोन शुरू होआ',
    'Between 1 April 2026 and 31 March 2027':
        '1 अप्रैल 2026 ते 31 मार्च 2027 बश्कार',
    'Second asset bought: cost':
        'दूई खरीदी संपत्ति: लागत',
    'Leave blank if none':
        'नेईं होऐ तां खाली छोड़ो',
    'Date the second asset was first put to use':
        'जिस तरीक थमां दूई संपत्ति पैह्\u200cली बारी बरतोन शुरू होई',
    'Sold during the year':
        'ब’रे च बेचेआ',
    'Sale price':
        'बिक्री मुल्ल',
    'What you got for the assets of this block you sold, with any scrap value':
        'इस ब्लॉक दी बेची दी संपत्ति आस्तै मिली दी रकम, कबाड़ मुल्ल समेत',
    'Selling expenses':
        'बिक्री दे खर्चे',
    'Brokerage, transport and other costs of the sale only':
        'दलाली, ढुआई ते सिर्फ बिक्री दे होर खर्चे',
    'Is anything left in the block after the sale?':
        'केह् बिक्री परैंत ब्लॉक च किश बचेआ ऐ?',
    'Yes, some assets remain':
        'हां, किश संपत्ति बची दी ऐ',
    'No, all were sold':
        'नेईं, सब बिकी गेआ',
    'Your block of assets':
        'तुंदा संपत्ति दा ब्लॉक',
    'Enter the block’s value, an asset you bought or a sale.':
        'ब्लॉक दा मुल्ल, कोई खरीदी दी संपत्ति जां कोई बिक्री भरो।',
    'Tax saved on new machinery':
        'नमीं मशीनरी पर टैक्स बचत',
    'Business expense calculator':
        'कारोबारी खर्च कैलकुलेटर',
    'Work out your advance tax':
        'अपना अग्रिम टैक्स कड्डो',
    'Enter the date each asset you bought was first put to use.':
        'हर खरीदी दी संपत्ति दे पैह्\u200cले बरतोन दी तरीक भरो।',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'एह् टैक्स ब’रा 2026-27 दा स्हाब ऐ: 1 अप्रैल 2026 थमां 31 मार्च 2027 बश्कार दियां तरीकां भरो।',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ब्लॉक दी हर संपत्ति बिकी गेई: बिक्री मुल्ल चा खर्चे ते ब्लॉक दा मुल्ल घटाइयै जो बचै ओह् थोड़े समें दा लाह् ऐ, ते इस ब’रे कोई घसाई नेईं (धारा 74(3))।',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'बिक्री मुल्ल ब्लॉक दे मुल्ल ते बिक्री दे खर्चें दे जोड़ थमां मता ऐ: जिन्ना मता, ओह् थोड़े समें दा लाह् ऐ, संपत्ति भाएं जिन्ना चिर रक्खी होऐ (धारा 74(2))।',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ब्लॉक दी हर संपत्ति उसदे मुल्ल ते खर्चें थमां घट्ट च बिकी: फर्क थोड़े समें दा घाटा ऐ, ते इस ब’रे कोई घसाई नेईं (धारा 74(3))।',
    'No gain or loss: the block ends':
        'ना लाह्, ना घाटा: ब्लॉक खत्म',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ब्लॉक दी हर संपत्ति ठीक उसदे मुल्ल ते खर्चें दे बराबर बिकी, इस करी इस ब’रे कोई घसाई नेईं (धारा 74(3))।',
    'No depreciation and no gain for 2026-27':
        '2026-27 च ना घसाई, ना लाह्',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'बिक्री मुल्ल ने ब्लॉक दा मुल्ल पूरा मुकाई दित्ता, पर ब्लॉक दे मुल्ल ते बिक्री दे खर्चें दे जोड़ थमां अग्गें नेईं गेआ।',
    'Rate for this block':
        'इस ब्लॉक दी दर',
    'Depreciation for 2026-27':
        '2026-27 दी घसाई',
    'Written-down value on 31 March 2027':
        '31 मार्च 2027 गी लिखत मुल्ल (WDV)',
    'Short-term capital gain':
        'थोड़े समें दा पूंजी लाह्',
    'Short-term capital loss':
        'थोड़े समें दा पूंजी घाटा',
    'As you entered':
        'जि’यां तुसें भरेआ',
    'First asset bought':
        'पैह्\u200cली खरीदी संपत्ति',
    'Second asset bought':
        'दूई खरीदी संपत्ति',
    'Less: sale price':
        'घटाओ: बिक्री मुल्ल',
    'Section 41(1)(c)':
        'धारा 41(1)(c)',
    'Depreciation at the full rate':
        'पूरी दर पर घसाई',
    'Depreciation at half the rate':
        'अद्धी दर पर घसाई',
    'Less: selling expenses':
        'घटाओ: बिक्री दे खर्चे',
    'Section 74(2)(a)':
        'धारा 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'घटाओ: खरीदी दी संपत्ति समेत ब्लॉक दा मुल्ल',
    'Section 74(3)(a)':
        'धारा 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'धारा 74(2)(b) ते (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'घसाई सिर्फ ब’रे दे कारोबारी मुनाफे तगर लैती जंदी ऐ; बाकी अग्गें जंदी ऐ (धारा 33(11))।',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ब्लॉक सिफर मुल्ल पर बने दा रौंह्\u200cदा ऐ: इस किस्म दी संपत्ति फ्ही खरीदने पर गै इस पर फ्ही घसाई मिलग।',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'घसाई आह्\u200cली संपत्ति दे ब्लॉक पर लाह् हमेशां थोड़े समें दा होंदा ऐ, संपत्ति भाएं जिन्ना चिर रक्खी होऐ, इस करी इस पर लम्मे समें दी दर नेईं लगदी (धारा 74(2) ते (3))।',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'बिक्री दे खर्चे ब्लॉक दा मुल्ल नेईं घटांदे; एह् सिर्फ लाह् होने पर गिने जंदे न (धारा 74(2)(a))।',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 दी घसाई: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 मार्च 2027 गी ब्लॉक दा मुल्ल $1 ऐ, अगले ब’रे दी शुरुआत इत्थूं।'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'थोड़े समें दा पूंजी लाह्: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'थोड़े समें दा पूंजी घाटा: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 दिन बरतोन: अद्धी दर'),
    ('^(\\d+) days in use: full rate$',
     '$1 दिन बरतोन: पूरी दर'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'बिक्री मुल्ल पैह्\u200cलें पूरी दर आह्\u200cले मुल्ल चा, फ्ही $1 दिनें थमां घट्ट बरती दी संपत्ति चा घटाया गेदा ऐ, जि’यां रिटर्न दी घसाई अनुसूची च होंदा आया ऐ।'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
