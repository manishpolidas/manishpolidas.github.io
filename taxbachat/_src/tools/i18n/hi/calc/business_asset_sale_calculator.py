"""hi page hi/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='कारोबारी एसेट की बिक्री और मूल्यह्रास',
    title='कारोबारी एसेट की बिक्री: मूल्यह्रास, अंतिम मूल्य और अल्पकालिक लाभ' + " | " + C.SITE_NAME,
    desc='कारोबार के एसेट ब्लॉक पर 2026-27 का मूल्यह्रास, साल के अंत का लिखित मूल्य और बिक्री पर अल्पकालिक पूँजीगत लाभ, धारा 74 के हिसाब से।',
    blurb='कारोबार में इस्तेमाल मशीन, कार या कंप्यूटर बेचने पर साल का मूल्यह्रास, ब्लॉक का अंतिम मूल्य और अल्पकालिक लाभ।',
    h1='कारोबारी एसेट की बिक्री और मूल्यह्रास',
    lede='साल की शुरुआत में ब्लॉक का मूल्य, आपने क्या ख़रीदा और कब से इस्तेमाल शुरू किया, और क्या बेचा, डालें। आपको साल का मूल्यह्रास, अगले साल जाने वाला मूल्य, और बिक्री पर कोई अल्पकालिक पूँजीगत लाभ या हानि दिखेगी।',
    small='एक ब्लॉक, कर वर्ष 2026-27, सिर्फ़ सामान्य मूल्यह्रास (अतिरिक्त मूल्यह्रास नहीं), एसेट सिर्फ़ कारोबार में इस्तेमाल, और कारोबार खातों पर चलता है, अनुमानित कर (presumptive tax) पर नहीं। मूल्यह्रास साल के मुनाफ़े तक ही लिया जाता है (धारा 33(11))।' + ' ' + SHORT,
    secs=[
        ('यह कैसे काम करता है', [
            'एक तरह के एसेट मिलकर एक ब्लॉक बनाते हैं, जिसके लिखित मूल्य पर उसकी दर से मूल्यह्रास मिलता है (धारा 33(3), नियम 25 और Appendix I)। साल में ख़रीदा और {d} दिन से कम इस्तेमाल हुआ एसेट उस साल आधी दर पाता है (धारा 33(4))।'.format(d=_R['halfDays']),
            'बिक्री मूल्य, कबाड़ मूल्य समेत, ब्लॉक के मूल्य से घटता है, पर शून्य से नीचे नहीं (धारा 41(1)(c))। हम इसे पहले पूरी दर वाले मूल्य से घटाते हैं, फिर आधी दर वाले एसेट से, जैसा रिटर्न की मूल्यह्रास अनुसूची में होता आया है; इसे अपने कर सलाहकार से जाँच लें।',
            'अगर बिक्री मूल्य शुरुआती मूल्य, साल में ख़रीदे एसेट और बिक्री के ख़र्च के जोड़ से ज़्यादा है, तो जितना ज़्यादा है वह अल्पकालिक पूँजीगत लाभ है, एसेट चाहे जितने समय रखे हों (धारा 74(2))।',
            'अगर ब्लॉक का हर एसेट बिक जाए, तो उस साल मूल्यह्रास नहीं मिलता: बिक्री मूल्य में से बिक्री के ख़र्च, शुरुआती मूल्य और साल की ख़रीद घटाकर जो बचे, वह अल्पकालिक पूँजीगत लाभ या हानि है (धारा 74(3))।',
        ]),
        ('सवाल', [
            'दस साल पुरानी मशीन अल्पकालिक एसेट क्यों? धारा 74 मूल्यह्रास वाले एसेट के ब्लॉक पर हर लाभ को अल्पकालिक मानती है, इसलिए इस पर दीर्घकालिक दर नहीं लगती।',
            'क्या बिक्री के ख़र्च ब्लॉक का मूल्य घटाते हैं? नहीं। ब्लॉक से सिर्फ़ बिक्री मूल्य घटता है (धारा 41(1)(c)); ख़र्च सिर्फ़ लाभ निकालते समय गिने जाते हैं (धारा 74(2)(a))।',
            'विनिर्माताओं को नई मशीनरी पर मिलने वाला अतिरिक्त मूल्यह्रास (धारा 33(8)) यहाँ शामिल नहीं है।',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'एसेट ब्लॉक (block of assets)',
    'Kind of asset (its depreciation rate)':
        'एसेट का प्रकार (उसकी मूल्यह्रास दर)',
    'Machinery and plant, general (15%)':
        'मशीनरी और प्लांट, सामान्य (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'रबर और प्लास्टिक का सामान बनाने वाले कारख़ानों के साँचे (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'प्रदूषण-नियंत्रण, ऊर्जा बचाने या नवीकरणीय ऊर्जा का प्लांट (40%)',
    'Computers and computer software (40%)':
        'कंप्यूटर और कंप्यूटर सॉफ़्टवेयर (40%)',
    'Motor cars not run on hire (15%)':
        'किराये पर न चलने वाली मोटर कारें (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'किराये पर चलने वाली बसें, लॉरियाँ और टैक्सियाँ (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'मुख्य रूप से रिहायशी न होने वाली इमारतें, जैसे कारख़ाना, होटल या गोदाम (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'मुख्य रूप से रिहायशी इमारतें, होटल या बोर्डिंग हाउस नहीं (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'पूरी तरह अस्थायी ढाँचे, जैसे लकड़ी के (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'फ़र्नीचर और फ़िटिंग, बिजली की फ़िटिंग समेत (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'नो-हाउ, पेटेंट, कॉपीराइट, ट्रेडमार्क, लाइसेंस, फ़्रैंचाइज़ (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'दरें आयकर नियम, 2026 के परिशिष्ट I (Appendix I) से',
    'Written-down value on 1 April 2026':
        '1 अप्रैल 2026 को लिखित मूल्य (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'साल की शुरुआत में ब्लॉक का मूल्य: पिछले साल का अंतिम मूल्य, उसके मूल्यह्रास के बाद',
    'Bought during the year':
        'साल में ख़रीदा',
    'First asset bought: cost':
        'पहला ख़रीदा एसेट: लागत',
    'What it cost, with freight and installation':
        'इसकी लागत, ढुलाई और लगवाई समेत',
    'Date it was first put to use':
        'जिस तारीख़ से पहली बार इस्तेमाल हुआ',
    'Between 1 April 2026 and 31 March 2027':
        '1 अप्रैल 2026 से 31 मार्च 2027 के बीच',
    'Second asset bought: cost':
        'दूसरा ख़रीदा एसेट: लागत',
    'Leave blank if none':
        'न हो तो खाली छोड़ें',
    'Date the second asset was first put to use':
        'जिस तारीख़ से दूसरा एसेट पहली बार इस्तेमाल हुआ',
    'Sold during the year':
        'साल में बेचा',
    'Sale price':
        'बिक्री मूल्य',
    'What you got for the assets of this block you sold, with any scrap value':
        'इस ब्लॉक के बेचे गए एसेट से मिली रक़म, कबाड़ (scrap) मूल्य समेत',
    'Selling expenses':
        'बिक्री के ख़र्च',
    'Brokerage, transport and other costs of the sale only':
        'दलाली, ढुलाई और सिर्फ़ बिक्री से जुड़े दूसरे ख़र्च',
    'Is anything left in the block after the sale?':
        'क्या बिक्री के बाद ब्लॉक में कुछ बचा है?',
    'Yes, some assets remain':
        'हाँ, कुछ एसेट बचे हैं',
    'No, all were sold':
        'नहीं, सब बिक गए',
    'Your block of assets':
        'आपका एसेट ब्लॉक',
    'Enter the block’s value, an asset you bought or a sale.':
        'ब्लॉक का मूल्य, कोई ख़रीदा एसेट या कोई बिक्री डालें।',
    'Tax saved on new machinery':
        'नई मशीनरी पर कर बचत',
    'Business expense calculator':
        'कारोबारी ख़र्च कैलकुलेटर',
    'Work out your advance tax':
        'अपना अग्रिम कर निकालें',
    'Enter the date each asset you bought was first put to use.':
        'हर ख़रीदे एसेट के पहली बार इस्तेमाल की तारीख़ डालें।',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'यह कर वर्ष 2026-27 का हिसाब है: 1 अप्रैल 2026 से 31 मार्च 2027 के बीच की तारीख़ें डालें।',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ब्लॉक का हर एसेट बिक गया: बिक्री मूल्य में से ख़र्च और ब्लॉक का मूल्य घटाकर जो बचे, वह अल्पकालिक लाभ है, और इस साल कोई मूल्यह्रास नहीं (धारा 74(3))।',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'बिक्री मूल्य ब्लॉक के मूल्य और बिक्री के ख़र्च, दोनों के जोड़ से ज़्यादा है: जितना ज़्यादा है, वह अल्पकालिक लाभ है, एसेट चाहे जितने समय रखे हों (धारा 74(2))।',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ब्लॉक का हर एसेट उसके मूल्य और ख़र्च से कम में बिका: अंतर अल्पकालिक हानि है, और इस साल कोई मूल्यह्रास नहीं (धारा 74(3))।',
    'No gain or loss: the block ends':
        'न लाभ, न हानि: ब्लॉक ख़त्म',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ब्लॉक का हर एसेट ठीक उसके मूल्य और ख़र्च के बराबर में बिका, इसलिए इस साल कोई मूल्यह्रास नहीं (धारा 74(3))।',
    'No depreciation and no gain for 2026-27':
        '2026-27 में न मूल्यह्रास, न लाभ',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'बिक्री मूल्य ने ब्लॉक का मूल्य पूरा घटा दिया, पर ब्लॉक के मूल्य और बिक्री के ख़र्च के जोड़ से आगे नहीं गया।',
    'Rate for this block':
        'इस ब्लॉक की दर',
    'Depreciation for 2026-27':
        '2026-27 का मूल्यह्रास',
    'Written-down value on 31 March 2027':
        '31 मार्च 2027 को लिखित मूल्य (WDV)',
    'Short-term capital gain':
        'अल्पकालिक पूँजीगत लाभ',
    'Short-term capital loss':
        'अल्पकालिक पूँजीगत हानि',
    'As you entered':
        'जैसा आपने डाला',
    'First asset bought':
        'पहला ख़रीदा एसेट',
    'Second asset bought':
        'दूसरा ख़रीदा एसेट',
    'Less: sale price':
        'घटा: बिक्री मूल्य',
    'Section 41(1)(c)':
        'धारा 41(1)(c)',
    'Depreciation at the full rate':
        'पूरी दर पर मूल्यह्रास',
    'Depreciation at half the rate':
        'आधी दर पर मूल्यह्रास',
    'Less: selling expenses':
        'घटा: बिक्री के ख़र्च',
    'Section 74(2)(a)':
        'धारा 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'घटा: ख़रीदे एसेट समेत ब्लॉक का मूल्य',
    'Section 74(3)(a)':
        'धारा 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'धारा 74(2)(b) और (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'मूल्यह्रास सिर्फ़ साल के कारोबारी मुनाफ़े तक लिया जाता है; बाक़ी आगे ले जाया जाता है (धारा 33(11))।',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ब्लॉक शून्य मूल्य पर बना रहता है: इस तरह के एसेट फिर ख़रीदने पर ही इस पर दोबारा मूल्यह्रास मिलेगा।',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'मूल्यह्रास वाले एसेट के ब्लॉक पर लाभ हमेशा अल्पकालिक होता है, एसेट चाहे जितने समय रखे हों, इसलिए इस पर दीर्घकालिक दर नहीं लगती (धारा 74(2) और (3))।',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'बिक्री के ख़र्च ब्लॉक का मूल्य नहीं घटाते; ये सिर्फ़ लाभ होने पर गिने जाते हैं (धारा 74(2)(a))।',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 का मूल्यह्रास: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 मार्च 2027 को ब्लॉक का मूल्य $1 है, अगले साल की शुरुआत इसी से।'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अल्पकालिक पूँजीगत लाभ: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अल्पकालिक पूँजीगत हानि: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 दिन इस्तेमाल: आधी दर'),
    ('^(\\d+) days in use: full rate$',
     '$1 दिन इस्तेमाल: पूरी दर'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'बिक्री मूल्य पहले पूरी दर वाले मूल्य से घटाया गया है, फिर $1 दिन से कम इस्तेमाल हुए एसेट से, जैसा रिटर्न की मूल्यह्रास अनुसूची में होता आया है।'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
