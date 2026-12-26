"""ne page ne/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='बोनस, राइट्स र डिमर्जर लागत क्याल्कुलेटर',
    title='बोनस सेयर, राइट्स इस्यु र डिमर्जर: लागत र धारण मिति' + " | " + C.SITE_NAME,
    desc='बोनस इस्यु, राइट्स इस्यु वा डिमर्जरपछि हरेक लटको लागत र धारण मिति, 2025 को ऐनको धारा 90(6), 73 र 2(101) अनुसार।',
    blurb='बोनस सेयर, राइट्स सेयर वा डिमर्जरबाट सेयर पाउनुभयो? हरेक लटको लागत र धारण मिति हेर्नुहोस्।',
    h1='बोनस, राइट्स र डिमर्जर लागत क्याल्कुलेटर',
    lede='बोनस इस्यु, राइट्स इस्यु वा डिमर्जरले तपाईंका सेयरलाई छुट्टाछुट्टै लटमा बाँड्छ, हरेकको आफ्नै लागत र मिति। तपाईंसँग भएका सेयर र कम्पनीका सर्त राख्नुहोस्। हरेक लटको लागत, प्रति सेयर लागत, कुन मितिदेखि गनिन्छ र कहिले दीर्घकालीन हुन्छ, देखिन्छ।',
    small='सेयरका भिन्न भाग छाडिन्छन्। देखाइएको मितिदेखि 12 महिना (सूचीकृत) वा 24 महिना पुगेको भोलिपल्टदेखि लट दीर्घकालीन हुन्छ, त्यसैले ठ्याक्कै वार्षिक दिन बेच्दा अझै अल्पकालीन हुन्छ। वास्तविक अङ्क तपाईंको कन्ट्र्याक्ट नोट र कम्पनीको सूचनाले तय गर्छन्। ' + SHORT,
    secs=[
        ('हरेक कर्पोरेट एक्सनका नियम', [
            'बोनस सेयरको लागत शून्य हो र ती बाँडफाँट (allotment) मितिदेखि गनिन्छन् (धारा 90(6)(d), पुरानो 55(2)(aa); धारा 2(101))। मूल सेयरले आफ्नो लागत र मिति राख्छन्। लिइएका राइट्स सेयरको लागत तपाईंले तिरेकै रकम हो (धारा 90(6)(c)), र ती बाँडफाँट मितिदेखि गनिन्छन्। बेचेको वा छाडेको राइट्सको हकको लागत शून्य हो, र अफर मितिदेखि गनिन्छ (धारा 90(6)(b))।',
            'डिमर्जरमा नयाँ कम्पनीका सेयरको लागत तपाईंको मूल लागतको A × B ÷ C हो, बाँकी मूल सेयरसँग रहन्छ (धारा 73, तालिका: क्रम 14 र 15, पुरानो 49(2C) र (2D))। B डिमर्जरमा सरेका सम्पत्तिको खुद बुक मूल्य हो, C डिमर्जरभन्दा ठीक अघि कम्पनीको नेटवर्थ: चुक्ता सेयर पुँजी र साधारण जगेडा (धारा 73(2)(c))। नयाँ कम्पनी भारतीय भए त्यसका सेयर मूल सेयर किनेको मितिदेखि गनिन्छन् (धारा 2(101))।',
        ]),
        ('अल्पकालीन कि दीर्घकालीन', [
            'भारतको स्टक एक्सचेन्जमा सूचीकृत सेयर 12 महिनाभन्दा बढी राखे दीर्घकालीन; असूचीकृत वा विदेशी सेयर 24 महिनाभन्दा बढी राखे (धारा 2(101), पुरानो 2(42A))। बोनस र राइट्स सेयरको गणना बाँडफाँट मितिदेखि छुट्टै सुरु हुन्छ, त्यसैले मूल सेयर दीर्घकालीन भए पनि यी अल्पकालीन हुन सक्छन्।',
            'सेयर पाउनु बिक्री होइन। हाम्रो बुझाइमा कर बेच्दा मात्र लाग्छ, र त्यतिबेला यही लागत र मिति काम लाग्छ।',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'कर्पोरेट एक्सन',
    'What did the company do?':
        'कम्पनीले के गर्\u200dयो?',
    'Bonus issue':
        'बोनस इस्यु',
    'Rights issue':
        'राइट्स इस्यु',
    'Demerger':
        'डिमर्जर',
    'Are the shares listed on a stock exchange in India?':
        'के सेयर भारतको कुनै स्टक एक्सचेन्जमा सूचीकृत छन्?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'सूचीकृत: 12 महिनापछि दीर्घकालीन। नत्र 24 महिनापछि (धारा 2(101))',
    'Your shares before it':
        'त्योभन्दा अघिका तपाईंका सेयर',
    'Number of shares you held':
        'तपाईंसँग कति सेयर थिए',
    'Before the bonus, rights or demerger':
        'बोनस, राइट्स वा डिमर्जरभन्दा अघि',
    'What you paid for them, in all':
        'तिनका लागि जम्मा कति तिर्नुभयो',
    '₹, with the charges of buying':
        '₹, किन्ने खर्चसहित',
    'Date you bought them':
        'तपाईंले ती कहिले किन्नुभयो',
    'Shares bought on different days: one purchase at a time':
        'फरक दिनमा किनेका सेयर: एक पटकमा एउटा खरिद',
    'The company’s terms':
        'कम्पनीका सर्त',
    'New shares in the ratio':
        'अनुपातमा नयाँ सेयर',
    'The first number: 1 in a 1:2 ratio':
        'पहिलो अङ्क: 1:2 अनुपातमा 1',
    'For every this many shares held':
        'हरेक यति सेयरमा',
    'The second number: 2 in a 1:2 ratio':
        'दोस्रो अङ्क: 1:2 अनुपातमा 2',
    'Date of allotment':
        'बाँडफाँट (allotment) मिति',
    'For rights you sold, the date of the offer':
        'बेचेको राइट्सका लागि अफर मिति',
    'Did you take the rights shares?':
        'के तपाईंले राइट्स सेयर लिनुभयो?',
    'Yes, I paid for them':
        'हो, मैले तिनको रकम तिरेँ',
    'No, I sold or gave up the right':
        'होइन, मैले हक बेचेँ वा छाडेँ',
    'Price paid per rights share':
        'हरेक राइट्स सेयरमा तिरेको मूल्य',
    '₹, as in the offer':
        '₹, अफरमा भएजस्तै',
    'What did the company publish?':
        'कम्पनीले के प्रकाशित गर्\u200dयो?',
    'Net book value and net worth':
        'खुद बुक मूल्य र नेटवर्थ',
    'A cost split percentage':
        'लागत बाँडफाँटको प्रतिशत',
    'Net book value of the assets transferred':
        'डिमर्जरमा सरेका सम्पत्तिको खुद बुक मूल्य (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'कम्पनीले प्रकाशित गरेजस्तै, जुनसुकै एकाइमा, जस्तै ₹ करोड',
    'Net worth of the company before the demerger':
        'डिमर्जरभन्दा अघि कम्पनीको नेटवर्थ',
    'Paid-up capital plus general reserves, in the same unit':
        'चुक्ता पुँजी र साधारण जगेडा, उही एकाइमा',
    'Share of the cost for the new company, in %':
        'नयाँ कम्पनीको भागको लागत, % मा',
    'From the company’s note to shareholders':
        'सेयरधनीका लागि कम्पनीको नोटबाट',
    'Enter your shares and the company’s terms to see each lot.':
        'हरेक लट हेर्न आफ्ना सेयर र कम्पनीका सर्त राख्नुहोस्।',
    'Your lots':
        'तपाईंका लट',
    'Short-term or long-term on the sale date':
        'बिक्री मितिमा अल्पकालीन कि दीर्घकालीन',
    'Tax on the shares you sell':
        'बेचेका सेयरमा कर',
    'Check the dates.':
        'मितिहरू जाँच्नुहोस्।',
    'Enter the number of shares you held and the date you bought them.':
        'तपाईंसँग कति सेयर थिए र ती कहिले किन्नुभयो, राख्नुहोस्।',
    'Enter what you paid for the shares.':
        'सेयरका लागि तपाईंले तिरेको रकम राख्नुहोस्।',
    'Enter the ratio: new shares for every so many shares held.':
        'अनुपात राख्नुहोस्: हरेक यति सेयरमा कति नयाँ सेयर।',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'यो अनुपातमा तपाईंले एउटा पनि नयाँ सेयर पाउनुहुन्न। अनुपात र सेयरको सङ्ख्या जाँच्नुहोस्।',
    'Enter the date of the offer.':
        'अफर मिति राख्नुहोस्।',
    'Enter the date of allotment.':
        'बाँडफाँट मिति राख्नुहोस्।',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'बाँडफाँट मिति सेयर किनेको मितिभन्दा अघि छ। दुवै मिति जाँच्नुहोस्।',
    'Enter the price you paid per rights share.':
        'हरेक राइट्स सेयरमा तिरेको मूल्य राख्नुहोस्।',
    'Enter the net book value and the net worth the company published.':
        'कम्पनीले प्रकाशित गरेको खुद बुक मूल्य र नेटवर्थ राख्नुहोस्।',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'खुद बुक मूल्य नेटवर्थभन्दा बढी छ: यसले नयाँ सेयरमा तपाईंको पूरै लागतभन्दा पनि बढी जान्छ। कम्पनीका अङ्क जाँच्नुहोस्।',
    'Lot':
        'लट',
    'Shares':
        'सेयर',
    'Cost per share':
        'प्रति सेयर लागत',
    'Held from':
        'कुन मितिदेखि',
    'Long-term if sold from':
        'यो मितिदेखि बेचे दीर्घकालीन',
    'Original shares':
        'मूल सेयर',
    'Original shares, after the demerger':
        'मूल सेयर, डिमर्जरपछि',
    'Bonus shares':
        'बोनस सेयर',
    'Rights shares':
        'राइट्स सेयर',
    'Rights entitlement sold':
        'बेचेको राइट्सको हक',
    'New company’s shares':
        'नयाँ कम्पनीका सेयर',
    'New shares':
        'नयाँ सेयर',
    'Cost of the bonus shares':
        'बोनस सेयरको लागत',
    'Nil (section 90(6)(d))':
        'शून्य (धारा 90(6)(d))',
    'Cost of the rights shares':
        'राइट्स सेयरको लागत',
    'Cost of the rights entitlement':
        'राइट्सको हकको लागत',
    'Nil (section 90(6)(b))':
        'शून्य (धारा 90(6)(b))',
    'New company’s share of the cost':
        'नयाँ कम्पनीको भागको लागत',
    'Left with the original shares':
        'मूल सेयरसँग बाँकी लागत',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'राइट्सको हक 12 महिनाको नियमका लागि सूचीकृत मानिन्छ कि मानिँदैन, यहाँ तय गरिएको छैन। धेरैजसो हक अफरको केही हप्ताभित्रै बिक्छन्, जुन दुवै अवस्थामा अल्पकालीन हुन्छ।',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'हाम्रो बुझाइमा नयाँ कम्पनीका सेयरले तपाईंको खरिद मिति त्यो भारतीय कम्पनी भए मात्र राख्छन् (धारा 2(101))। नेटवर्थ भनेको डिमर्जरभन्दा ठीक अघि कम्पनीको खातामा रहेको चुक्ता सेयर पुँजी र साधारण जगेडा हो (धारा 73(2)(c))। कम्पनीले प्रकाशित गरेका अङ्क नै प्रयोग गर्नुहोस्।',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'सेयरका भिन्न भाग छाडिएका छन्; कम्पनीहरूले प्रायः तिनको सट्टा नगद दिन्छन्। आफ्नो डिम्याट खातामा सेयरको सङ्ख्या जाँच्नुहोस्।',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 फेब्रुअरी 2018 अघि किनेका सूचीकृत सेयर, वा त्योभन्दा अघि बाँडिएका बोनस सेयरले बढी लागत लिन सक्छन्: 31 जनवरी 2018 को मूल्य (धारा 90(7))। सेयर पुँजीगत लाभ क्याल्कुलेटरले त्यो निकाल्छ।',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 अप्रिल 2001 भन्दा अघिदेखि राखेका सेयरका लागि लागतको सट्टा 1 अप्रिल 2001 को मूल्य लिन सकिन्छ (धारा 90(9)(a))।',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'जानकारी, सल्लाह होइन। वास्तविक लागत र मिति कम्पनीको सूचना र तपाईंको कन्ट्र्याक्ट नोटले तय गर्छन्। सेयर पाउनु बिक्री होइन: लागत र मिति बेच्दा काम लाग्छ।',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 बोनस सेयर, $4शून्य$5 लागतमा'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 राइट्स सेयर, लागत $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'बेचेको राइट्सको हक: लागत $1शून्य$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'तपाईंको लागतबाट $1$2$3 नयाँ कम्पनीका सेयरमा जान्छ'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'तपाईंका बोनस सेयर $1 देखि गनिन्छन्, जुन बाँडफाँट मिति हो (धारा 2(101))। मूल सेयरले आफ्नो लागत र मिति राख्छन्।'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'तपाईंका राइट्स सेयर $1 देखि गनिन्छन्, जुन बाँडफाँट मिति हो (धारा 2(101))। मूल सेयरले आफ्नो लागत र मिति राख्छन्।'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'हकका लागि पाएको पूरै मूल्य, बिक्री खर्च घटाएर, लाभ हो। यो $1 देखि गनिन्छ, जुन अफर मिति हो (धारा 2(101))।'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'दुवै लट $1 देखि गनिन्छन्, जुन दिन तपाईंले मूल सेयर किन्नुभयो (धारा 2(101))। दुवैको लागत मिलेर तपाईंले तिरेको $2 हुन्छ।'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, पूरा सेयर मात्र'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (धारा 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (धारा 73, तालिका: क्रम 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (धारा 73, तालिका: क्रम 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (क्रम 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'कम्पनीले दिएको प्रतिशत राख्नुहोस्, $1 भन्दा बढी र $2 सम्म।'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 सेयर, लागत $2, $3 देखि'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
