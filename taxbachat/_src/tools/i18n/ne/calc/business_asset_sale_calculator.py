"""ne page ne/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='व्यवसायिक सम्पत्तिको बिक्री र ह्रास',
    title='व्यवसायिक सम्पत्तिको बिक्री: ह्रास, अन्तिम मूल्य र अल्पकालीन लाभ' + " | " + C.SITE_NAME,
    desc='व्यवसायिक सम्पत्तिको ब्लकमा 2026-27 को ह्रास, वर्षान्तको लिखित मूल्य र बिक्रीमा अल्पकालीन पुँजीगत लाभ, धारा 74 अनुसार।',
    blurb='व्यवसायमा प्रयोग भएको मेसिन, कार वा कम्प्युटर बेच्दा वर्षको ह्रास, ब्लकको अन्तिम मूल्य र अल्पकालीन लाभ।',
    h1='व्यवसायिक सम्पत्तिको बिक्री र ह्रास',
    lede='वर्षको सुरुमा ब्लकको मूल्य, तपाईंले के किन्नुभयो र कहिलेदेखि प्रयोग गर्दै हुनुहुन्छ, र के बेच्नुभयो लेख्नुहोस्। वर्षको ह्रास, अर्को वर्ष जाने मूल्य र बिक्रीमा कुनै अल्पकालीन पुँजीगत लाभ वा हानि देख्नुहुनेछ।',
    small='एउटा ब्लक, कर वर्ष 2026-27, सामान्य ह्रास मात्र (थप ह्रास होइन), सम्पत्ति व्यवसायमा मात्र प्रयोग, र व्यवसाय हिसाब किताबमा चल्छ, अनुमानित कर (presumptive tax) मा होइन। ह्रास वर्षको नाफासम्म मात्र (धारा 33(11))।' + ' ' + SHORT,
    secs=[
        ('यो कसरी काम गर्छ', [
            'एउटै प्रकारका सम्पत्ति मिलेर एउटा ब्लक बन्छ, जसको लिखित मूल्यमा यसको दरले ह्रास पाइन्छ (धारा 33(3), नियम 25 र Appendix I)। वर्षमा किनेको र {d} दिनभन्दा कम प्रयोग भएको सम्पत्तिले त्यस वर्ष आधा दर पाउँछ (धारा 33(4))।'.format(d=_R['halfDays']),
            'बिक्री मूल्य, कबाडी मूल्य सहित, ब्लकको मूल्यबाट घट्छ, तर शून्यभन्दा तल होइन (धारा 41(1)(c))। हामी यसलाई पहिले पूरा दरको मूल्यबाट, त्यसपछि आधा दरका सम्पत्तिबाट घटाउँछौं, रिटर्नको ह्रास अनुसूचीमा हुँदै आएजस्तै; आफ्नो कर सल्लाहकारसँग जाँच गर्नुहोस्।',
            'बिक्री मूल्य सुरुको मूल्य, वर्षमा किनेका सम्पत्ति र बिक्रीका खर्च जोडेभन्दा बढी भए, जति बढी त्यो अल्पकालीन पुँजीगत लाभ हो, सम्पत्ति जति समय राखे पनि (धारा 74(2))।',
            'ब्लकका सबै सम्पत्ति बिके त्यस वर्ष ह्रास छैन: बिक्री मूल्यबाट बिक्रीका खर्च, सुरुको मूल्य र वर्षको खरिद घटाएर बाँकी रहेको अल्पकालीन पुँजीगत लाभ वा हानि हो (धारा 74(3))।',
        ]),
        ('प्रश्नहरू', [
            'दस वर्ष पुरानो मेसिन किन अल्पकालीन सम्पत्ति? धारा 74 ले ह्रास पाएका सम्पत्तिको ब्लकमा हरेक लाभलाई अल्पकालीन मान्छ, त्यसैले दीर्घकालीन दर छैन।',
            'के बिक्रीका खर्चले ब्लकको मूल्य घटाउँछ? घटाउँदैन। ब्लकबाट बिक्री मूल्य मात्र घट्छ (धारा 41(1)(c)); खर्च लाभ निकाल्दा मात्र गनिन्छ (धारा 74(2)(a))।',
            'उत्पादकहरूलाई नयाँ मेसिनरीमा मिल्ने थप ह्रास (धारा 33(8)) यहाँ समावेश छैन।',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'सम्पत्तिको ब्लक (block of assets)',
    'Kind of asset (its depreciation rate)':
        'सम्पत्तिको प्रकार (यसको ह्रास दर)',
    'Machinery and plant, general (15%)':
        'मेसिनरी र प्लान्ट, सामान्य (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'रबर र प्लास्टिकका सामान बनाउने कारखानाका साँचा (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'प्रदूषण नियन्त्रण, ऊर्जा बचत वा नवीकरणीय ऊर्जाको प्लान्ट (40%)',
    'Computers and computer software (40%)':
        'कम्प्युटर र कम्प्युटर सफ्टवेयर (40%)',
    'Motor cars not run on hire (15%)':
        'भाडामा नचल्ने मोटर कार (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'भाडामा चल्ने बस, लरी र ट्याक्सी (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'मुख्य रूपमा आवासीय नभएका भवन, जस्तै कारखाना, होटल वा गोदाम (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'मुख्य रूपमा आवासीय भवन, होटल वा बोर्डिङ हाउस होइन (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'पूर्ण रूपमा अस्थायी संरचना, जस्तै काठका (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'फर्निचर र फिटिङ, बिजुली फिटिङ सहित (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'नो-हाउ, पेटेन्ट, प्रतिलिपि अधिकार, ट्रेडमार्क, इजाजतपत्र, फ्रेन्चाइज (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'दरहरू आयकर नियम, 2026 को अनुसूची I (Appendix I) बाट',
    'Written-down value on 1 April 2026':
        '1 अप्रिल 2026 मा लिखित मूल्य (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'वर्षको सुरुमा ब्लकको मूल्य: गत वर्षको अन्तिम मूल्य, यसको ह्रासपछि',
    'Bought during the year':
        'वर्षमा किनेको',
    'First asset bought: cost':
        'पहिलो किनेको सम्पत्ति: लागत',
    'What it cost, with freight and installation':
        'यसको लागत, ढुवानी र जडान खर्च सहित',
    'Date it was first put to use':
        'पहिलो पटक प्रयोग सुरु भएको मिति',
    'Between 1 April 2026 and 31 March 2027':
        '1 अप्रिल 2026 र 31 मार्च 2027 बीच',
    'Second asset bought: cost':
        'दोस्रो किनेको सम्पत्ति: लागत',
    'Leave blank if none':
        'नभए खाली छोड्नुहोस्',
    'Date the second asset was first put to use':
        'दोस्रो सम्पत्तिको पहिलो पटक प्रयोग सुरु भएको मिति',
    'Sold during the year':
        'वर्षमा बेचेको',
    'Sale price':
        'बिक्री मूल्य',
    'What you got for the assets of this block you sold, with any scrap value':
        'यस ब्लकका बेचेका सम्पत्तिबापत पाएको रकम, कबाडी मूल्य सहित',
    'Selling expenses':
        'बिक्रीका खर्च',
    'Brokerage, transport and other costs of the sale only':
        'दलाली, ढुवानी र बिक्रीका मात्र अन्य खर्च',
    'Is anything left in the block after the sale?':
        'बिक्रीपछि ब्लकमा केही बाँकी छ?',
    'Yes, some assets remain':
        'हो, केही सम्पत्ति बाँकी छन्',
    'No, all were sold':
        'होइन, सबै बिक्यो',
    'Your block of assets':
        'तपाईंको सम्पत्तिको ब्लक',
    'Enter the block’s value, an asset you bought or a sale.':
        'ब्लकको मूल्य, किनेको सम्पत्ति वा बिक्री लेख्नुहोस्।',
    'Tax saved on new machinery':
        'नयाँ मेसिनरीमा कर बचत',
    'Business expense calculator':
        'व्यवसाय खर्च क्याल्कुलेटर',
    'Work out your advance tax':
        'आफ्नो अग्रिम कर निकाल्नुहोस्',
    'Enter the date each asset you bought was first put to use.':
        'प्रत्येक किनेको सम्पत्तिको पहिलो प्रयोगको मिति लेख्नुहोस्।',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'यो कर वर्ष 2026-27 को हिसाब हो: 1 अप्रिल 2026 देखि 31 मार्च 2027 बीचका मिति लेख्नुहोस्।',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ब्लकका सबै सम्पत्ति बिक्यो: बिक्री मूल्यबाट खर्च र ब्लकको मूल्य घटाएर बाँकी रहेको अल्पकालीन लाभ हो, र यस वर्ष ह्रास छैन (धारा 74(3))।',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'बिक्री मूल्य ब्लकको मूल्य र बिक्रीका खर्च जोडेभन्दा बढी छ: जति बढी, त्यो अल्पकालीन लाभ हो, सम्पत्ति जति समय राखे पनि (धारा 74(2))।',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ब्लकका सबै सम्पत्ति यसको मूल्य र खर्चभन्दा कममा बिक्यो: फरक अल्पकालीन हानि हो, र यस वर्ष ह्रास छैन (धारा 74(3))।',
    'No gain or loss: the block ends':
        'न लाभ, न हानि: ब्लक सकियो',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ब्लकका सबै सम्पत्ति ठ्याक्कै यसको मूल्य र खर्च बराबरमा बिक्यो, त्यसैले यस वर्ष ह्रास छैन (धारा 74(3))।',
    'No depreciation and no gain for 2026-27':
        '2026-27 मा न ह्रास, न लाभ',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'बिक्री मूल्यले ब्लकको मूल्य पूरै सक्यो, तर ब्लकको मूल्य र बिक्रीका खर्च जोडेभन्दा अघि गएन।',
    'Rate for this block':
        'यस ब्लकको दर',
    'Depreciation for 2026-27':
        '2026-27 को ह्रास',
    'Written-down value on 31 March 2027':
        '31 मार्च 2027 मा लिखित मूल्य (WDV)',
    'Short-term capital gain':
        'अल्पकालीन पुँजीगत लाभ',
    'Short-term capital loss':
        'अल्पकालीन पुँजीगत हानि',
    'As you entered':
        'तपाईंले लेखेजस्तै',
    'First asset bought':
        'पहिलो किनेको सम्पत्ति',
    'Second asset bought':
        'दोस्रो किनेको सम्पत्ति',
    'Less: sale price':
        'घटाउनुहोस्: बिक्री मूल्य',
    'Section 41(1)(c)':
        'धारा 41(1)(c)',
    'Depreciation at the full rate':
        'पूरा दरमा ह्रास',
    'Depreciation at half the rate':
        'आधा दरमा ह्रास',
    'Less: selling expenses':
        'घटाउनुहोस्: बिक्रीका खर्च',
    'Section 74(2)(a)':
        'धारा 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'घटाउनुहोस्: किनेका सम्पत्ति सहित ब्लकको मूल्य',
    'Section 74(3)(a)':
        'धारा 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'धारा 74(2)(b) र (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'ह्रास वर्षको व्यवसायिक नाफासम्म मात्र दाबी गर्न मिल्छ; बाँकी अर्को वर्षमा सर्छ (धारा 33(11))।',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ब्लक शून्य मूल्यमा रहन्छ: यस प्रकारका सम्पत्ति फेरि किनेपछि मात्र यसमा फेरि ह्रास पाइन्छ।',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'ह्रास पाएका सम्पत्तिको ब्लकमा लाभ सधैं अल्पकालीन हुन्छ, सम्पत्ति जति समय राखे पनि, त्यसैले यसमा दीर्घकालीन दर लाग्दैन (धारा 74(2) र (3))।',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'बिक्रीका खर्चले ब्लकको मूल्य घटाउँदैन; लाभ भए मात्र गनिन्छ (धारा 74(2)(a))।',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 को ह्रास: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 मार्च 2027 मा ब्लकको मूल्य $1 छ, अर्को वर्षको सुरु यहीँबाट।'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अल्पकालीन पुँजीगत लाभ: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अल्पकालीन पुँजीगत हानि: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 दिन प्रयोग: आधा दर'),
    ('^(\\d+) days in use: full rate$',
     '$1 दिन प्रयोग: पूरा दर'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'बिक्री मूल्य पहिले पूरा दरको मूल्यबाट, त्यसपछि $1 दिनभन्दा कम प्रयोग भएका सम्पत्तिबाट घटाइएको छ, रिटर्नको ह्रास अनुसूचीमा हुँदै आएजस्तै।'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
