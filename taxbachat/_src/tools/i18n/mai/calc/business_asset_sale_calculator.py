"""mai page mai/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='कारोबारी संपत्तिक बिक्री आ मूल्यह्रास',
    title='कारोबारी संपत्तिक बिक्री: मूल्यह्रास, अंतिम मूल्य आ अल्पकालिक लाभ' + " | " + C.SITE_NAME,
    desc='कारोबारी संपत्तिक ब्लॉक पर 2026-27 क मूल्यह्रास, सालक अंतक लिखित मूल्य आ बिक्री पर अल्पकालिक पूँजीगत लाभ, धारा 74 क अनुसार।',
    blurb='कारोबार मे इस्तेमाल मशीन, कार वा कंप्यूटर बेचला पर सालक मूल्यह्रास, ब्लॉकक अंतिम मूल्य आ अल्पकालिक लाभ।',
    h1='कारोबारी संपत्तिक बिक्री आ मूल्यह्रास',
    lede='सालक शुरुआत मे ब्लॉकक मूल्य, अहाँ की कीनलहुँ आ कहिया सँ इस्तेमाल करैत छी, आ की बेचलहुँ, लिखू। सालक मूल्यह्रास, अगिला साल जाय वला मूल्य, आ बिक्री पर कोनो अल्पकालिक पूँजीगत लाभ वा हानि देखब।',
    small='एकटा ब्लॉक, कर वर्ष 2026-27, मात्र सामान्य मूल्यह्रास (अतिरिक्त मूल्यह्रास नहि), संपत्ति मात्र कारोबार मे इस्तेमाल, आ कारोबार खाता पर चलैत अछि, अनुमानित कर (presumptive tax) पर नहि। मूल्यह्रास सालक मुनाफा धरि मात्र (धारा 33(11))।' + ' ' + SHORT,
    secs=[
        ('ई कोना काज करैत अछि', [
            'एक प्रकारक संपत्ति मिलि कऽ एकटा ब्लॉक बनबैत अछि, जकर लिखित मूल्य पर ओकर दर सँ मूल्यह्रास भेटैत अछि (धारा 33(3), नियम 25 आ Appendix I)। साल मे कीनल आ {d} दिन सँ कम इस्तेमाल भेल संपत्ति ओहि साल आधा दर पबैत अछि (धारा 33(4))।'.format(d=_R['halfDays']),
            'बिक्री मूल्य, कबाड़ मूल्य सहित, ब्लॉकक मूल्य सँ घटैत अछि, मुदा शून्य सँ नीचाँ नहि (धारा 41(1)(c))। हम एकरा पहिने पूरा दर वला मूल्य सँ, फेर आधा दर वला संपत्ति सँ घटबैत छी, जेना रिटर्नक मूल्यह्रास अनुसूची मे होइत आयल अछि; अपन कर सलाहकार सँ जाँचि लिअ।',
            'जँ बिक्री मूल्य शुरुआती मूल्य, साल मे कीनल संपत्ति आ बिक्रीक खर्चक जोड़ सँ बेसी अछि, तँ जतेक बेसी से अल्पकालिक पूँजीगत लाभ अछि, संपत्ति कतबो दिन राखल हो (धारा 74(2))।',
            'जँ ब्लॉकक सभ संपत्ति बिका जाय, तँ ओहि साल मूल्यह्रास नहि: बिक्री मूल्य मे सँ बिक्रीक खर्च, शुरुआती मूल्य आ सालक खरीद घटा कऽ जे बचय से अल्पकालिक पूँजीगत लाभ वा हानि अछि (धारा 74(3))।',
        ]),
        ('प्रश्न', [
            'दस साल पुरान मशीन अल्पकालिक संपत्ति किएक? धारा 74 मूल्यह्रास वला संपत्तिक ब्लॉक पर सभ लाभ केँ अल्पकालिक मानैत अछि, तेँ एहि पर दीर्घकालिक दर नहि।',
            'की बिक्रीक खर्च ब्लॉकक मूल्य घटबैत अछि? नहि। ब्लॉक सँ मात्र बिक्री मूल्य घटैत अछि (धारा 41(1)(c)); खर्च मात्र लाभ निकालैत काल गनल जाइत अछि (धारा 74(2)(a))।',
            'विनिर्माता सभ केँ नव मशीनरी पर भेटऽ वला अतिरिक्त मूल्यह्रास (धारा 33(8)) एतय शामिल नहि अछि।',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'संपत्तिक ब्लॉक (block of assets)',
    'Kind of asset (its depreciation rate)':
        'संपत्तिक प्रकार (एकर मूल्यह्रास दर)',
    'Machinery and plant, general (15%)':
        'मशीनरी आ प्लांट, सामान्य (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'रबर आ प्लास्टिकक सामान बनाबऽ वला कारखानाक साँचा (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'प्रदूषण नियंत्रण, ऊर्जा बचत वा नवीकरणीय ऊर्जाक प्लांट (40%)',
    'Computers and computer software (40%)':
        'कंप्यूटर आ कंप्यूटर सॉफ्टवेयर (40%)',
    'Motor cars not run on hire (15%)':
        'भाड़ा पर नहि चलऽ वला मोटर कार (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'भाड़ा पर चलऽ वला बस, लॉरी आ टैक्सी (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'मुख्य रूप सँ रिहायशी नहि रहऽ वला भवन, जेना कारखाना, होटल वा गोदाम (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'मुख्य रूप सँ रिहायशी भवन, होटल वा बोर्डिंग हाउस नहि (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'पूर्ण रूप सँ अस्थायी ढाँचा, जेना काठक (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'फर्नीचर आ फिटिंग, बिजलीक फिटिंग सहित (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'नो-हाउ, पेटेंट, कॉपीराइट, ट्रेडमार्क, लाइसेंस, फ्रेंचाइज (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'दर आयकर नियम, 2026 क परिशिष्ट I (Appendix I) सँ',
    'Written-down value on 1 April 2026':
        '1 अप्रैल 2026 केँ लिखित मूल्य (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'सालक शुरुआत मे ब्लॉकक मूल्य: पछिला सालक अंतिम मूल्य, ओकर मूल्यह्रासक बाद',
    'Bought during the year':
        'साल मे कीनल',
    'First asset bought: cost':
        'पहिल कीनल संपत्ति: लागत',
    'What it cost, with freight and installation':
        'एकर लागत, ढुलाई आ लगबाइ सहित',
    'Date it was first put to use':
        'जाहि तारीख सँ पहिल बेर इस्तेमाल भेल',
    'Between 1 April 2026 and 31 March 2027':
        '1 अप्रैल 2026 सँ 31 मार्च 2027 क बीच',
    'Second asset bought: cost':
        'दोसर कीनल संपत्ति: लागत',
    'Leave blank if none':
        'नहि हो तँ खाली छोड़ू',
    'Date the second asset was first put to use':
        'जाहि तारीख सँ दोसर संपत्ति पहिल बेर इस्तेमाल भेल',
    'Sold during the year':
        'साल मे बेचल',
    'Sale price':
        'बिक्री मूल्य',
    'What you got for the assets of this block you sold, with any scrap value':
        'एहि ब्लॉकक बेचल संपत्तिक लेल भेटल रकम, कबाड़ मूल्य सहित',
    'Selling expenses':
        'बिक्रीक खर्च',
    'Brokerage, transport and other costs of the sale only':
        'दलाली, ढुलाई आ मात्र बिक्रीक आन खर्च',
    'Is anything left in the block after the sale?':
        'की बिक्रीक बाद ब्लॉक मे किछु बाँचल अछि?',
    'Yes, some assets remain':
        'हँ, किछु संपत्ति बाँचल अछि',
    'No, all were sold':
        'नहि, सभ बिका गेल',
    'Your block of assets':
        'अहाँक संपत्तिक ब्लॉक',
    'Enter the block’s value, an asset you bought or a sale.':
        'ब्लॉकक मूल्य, कोनो कीनल संपत्ति वा कोनो बिक्री लिखू।',
    'Tax saved on new machinery':
        'नव मशीनरी पर कर बचत',
    'Business expense calculator':
        'कारोबारी खर्च कैलकुलेटर',
    'Work out your advance tax':
        'अपन अग्रिम कर निकालू',
    'Enter the date each asset you bought was first put to use.':
        'प्रत्येक कीनल संपत्तिक पहिल इस्तेमालक तारीख लिखू।',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'ई कर वर्ष 2026-27 क हिसाब अछि: 1 अप्रैल 2026 सँ 31 मार्च 2027 क बीचक तारीख लिखू।',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ब्लॉकक सभ संपत्ति बिका गेल: बिक्री मूल्य मे सँ खर्च आ ब्लॉकक मूल्य घटा कऽ जे बचय से अल्पकालिक लाभ अछि, आ एहि साल कोनो मूल्यह्रास नहि (धारा 74(3))।',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'बिक्री मूल्य ब्लॉकक मूल्य आ बिक्रीक खर्च दुनूक जोड़ सँ बेसी अछि: जतेक बेसी, से अल्पकालिक लाभ अछि, संपत्ति कतबो दिन राखल हो (धारा 74(2))।',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ब्लॉकक सभ संपत्ति ओकर मूल्य आ खर्च सँ कम मे बिकायल: अंतर अल्पकालिक हानि अछि, आ एहि साल कोनो मूल्यह्रास नहि (धारा 74(3))।',
    'No gain or loss: the block ends':
        'ने लाभ, ने हानि: ब्लॉक खतम',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ब्लॉकक सभ संपत्ति ठीक ओकर मूल्य आ खर्चक बराबर मे बिकायल, तेँ एहि साल कोनो मूल्यह्रास नहि (धारा 74(3))।',
    'No depreciation and no gain for 2026-27':
        '2026-27 मे ने मूल्यह्रास, ने लाभ',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'बिक्री मूल्य ब्लॉकक मूल्य पूरा घटा देलक, मुदा ब्लॉकक मूल्य आ बिक्रीक खर्चक जोड़ सँ आगाँ नहि गेल।',
    'Rate for this block':
        'एहि ब्लॉकक दर',
    'Depreciation for 2026-27':
        '2026-27 क मूल्यह्रास',
    'Written-down value on 31 March 2027':
        '31 मार्च 2027 केँ लिखित मूल्य (WDV)',
    'Short-term capital gain':
        'अल्पकालिक पूँजीगत लाभ',
    'Short-term capital loss':
        'अल्पकालिक पूँजीगत हानि',
    'As you entered':
        'जेना अहाँ लिखलहुँ',
    'First asset bought':
        'पहिल कीनल संपत्ति',
    'Second asset bought':
        'दोसर कीनल संपत्ति',
    'Less: sale price':
        'घटाउ: बिक्री मूल्य',
    'Section 41(1)(c)':
        'धारा 41(1)(c)',
    'Depreciation at the full rate':
        'पूरा दर पर मूल्यह्रास',
    'Depreciation at half the rate':
        'आधा दर पर मूल्यह्रास',
    'Less: selling expenses':
        'घटाउ: बिक्रीक खर्च',
    'Section 74(2)(a)':
        'धारा 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'घटाउ: कीनल संपत्ति सहित ब्लॉकक मूल्य',
    'Section 74(3)(a)':
        'धारा 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'धारा 74(2)(b) आ (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'मूल्यह्रास मात्र सालक कारोबारी मुनाफा धरि लेल जाइत अछि; बाँकी आगाँ जाइत अछि (धारा 33(11))।',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ब्लॉक शून्य मूल्य पर बनल रहैत अछि: एहि प्रकारक संपत्ति फेर कीनला पर मात्र एहि पर फेर मूल्यह्रास भेटत।',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'मूल्यह्रास वला संपत्तिक ब्लॉक पर लाभ सदिखन अल्पकालिक होइत अछि, संपत्ति कतबो दिन राखल हो, तेँ एहि पर दीर्घकालिक दर नहि लगैत अछि (धारा 74(2) आ (3))।',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'बिक्रीक खर्च ब्लॉकक मूल्य नहि घटबैत अछि; ई मात्र लाभ भेला पर गनल जाइत अछि (धारा 74(2)(a))।',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 क मूल्यह्रास: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 मार्च 2027 केँ ब्लॉकक मूल्य $1 अछि, अगिला सालक शुरुआत एतहि सँ।'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अल्पकालिक पूँजीगत लाभ: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अल्पकालिक पूँजीगत हानि: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 दिन इस्तेमाल: आधा दर'),
    ('^(\\d+) days in use: full rate$',
     '$1 दिन इस्तेमाल: पूरा दर'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'बिक्री मूल्य पहिने पूरा दर वला मूल्य सँ, फेर $1 दिन सँ कम इस्तेमाल भेल संपत्ति सँ घटाओल गेल अछि, जेना रिटर्नक मूल्यह्रास अनुसूची मे होइत आयल अछि।'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
