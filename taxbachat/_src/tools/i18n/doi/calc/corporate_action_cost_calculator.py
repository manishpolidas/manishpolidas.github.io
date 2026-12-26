"""doi page doi/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='बोनस, राइट्स ते डीमर्जर लागत कैलकुलेटर',
    title='बोनस शेयर, राइट्स इश्यू ते डीमर्जर: लागत ते रक्खने दी तरीक' + " | " + C.SITE_NAME,
    desc='बोनस इश्यू, राइट्स इश्यू जां डीमर्जर दे बाद हर लॉट दी लागत ते रक्खने दी तरीक, 2025 दे एक्ट दी धारा 90(6), 73 ते 2(101) मताबक।',
    blurb='बोनस शेयर, राइट्स शेयर जां डीमर्जर थमां शेयर थ्होए? हर लॉट दी लागत ते रक्खने दी तरीक दिक्खो।',
    h1='बोनस, राइट्स ते डीमर्जर लागत कैलकुलेटर',
    lede='बोनस इश्यू, राइट्स इश्यू जां डीमर्जर तुंदे शेयरें गी बक्ख-बक्ख लॉटें च बंडी दिंदा ऐ, हर इक दी अपनी लागत ते तरीक। तुंदे कोल जेह्ड़े शेयर हे ते कंपनी दियां शर्तां भरो। हर लॉट दी लागत, फी शेयर लागत, कोह्ड़ी तरीक थमां गिने जांगन ते कदूं लम्मी मेआद दा बनग, दिक्खग।',
    small='शेयर दे टुकड़े छोड़ी दित्ते जंदे न। दस्सी दी तरीक थमां 12 म्हीने (सूचीबद्ध) जां 24 म्हीने पूरे होने दे अगले दिन थमां लॉट लम्मी मेआद दा बनदा ऐ, इस करी ठीक बरसी आह्ले दिन बेचना हुनै बी निक्की मेआद ऐ। असली अंकड़े तुंदे कॉन्ट्रैक्ट नोट ते कंपनी दी सूचना थमां तैह् होंदे न। ' + SHORT,
    secs=[
        ('हर कॉर्पोरेट एक्शन दे नियम', [
            'बोनस शेयरें दी लागत शून्य ऐ ते ओह् अलॉटमैंट (allotment) दी तरीक थमां गिने जंदे न (धारा 90(6)(d), पराना 55(2)(aa); धारा 2(101))। मूल शेयर अपनी लागत ते तरीक रखदे न। लैते गेदे राइट्स शेयरें दी लागत उऐ ऐ जेह्ड़ी तुसें चुकाई (धारा 90(6)(c)), ते ओह् अलॉटमैंट दी तरीक थमां गिने जंदे न। बेचेआ जां छोड़ेआ राइट्स दा हक्क शून्य लागत दा ऐ ते पेशकश दी तरीक थमां गिनेआ जंदा ऐ (धारा 90(6)(b))।',
            'डीमर्जर च नमीं कंपनी दे शेयरें दी लागत तुंदी मूल लागत दा A × B ÷ C ऐ, बाकी मूल शेयरें कोल रौंह्दी ऐ (धारा 73, तालिका: क्रम 14 ते 15, पराना 49(2C) ते (2D))। B डीमर्जर च गेदी जायदाद दी शुद्ध बही कीमत ऐ ते C डीमर्जर थमां ठीक पैह्लें कंपनी दी नेटवर्थ: चुकता शेयर पूंजी ते आम रिजर्व (धारा 73(2)(c))। नमीं कंपनी भारती होऐ तां उसदे शेयर मूल शेयर खरीदने दी तरीक थमां गिने जंदे न (धारा 2(101))।',
        ]),
        ('निक्की मेआद जां लम्मी मेआद', [
            'भारत दे स्टॉक एक्सचेंज पर सूचीबद्ध शेयर 12 म्हीनें थमां मते रक्खने पर लम्मी मेआद दे; असूचीबद्ध जां बदेसी शेयर 24 म्हीनें थमां मते पर (धारा 2(101), पराना 2(42A))। बोनस ते राइट्स शेयरें दी गिनती अलॉटमैंट दी तरीक थमां बक्खरी शुरू होंदी ऐ, इस करी मूल शेयर लम्मी मेआद दे होन तां बी एह् निक्की मेआद दे होई सकदे न।',
            'शेयर थ्होना बिक्री नेईं ऐ। साढ़ी समझ च टैक्स तां गै बनदा ऐ जदूं तुस बेचदे ओ, ते उसलै एह्ई लागत ते तरीक कम्म औंदी ऐ।',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'कॉर्पोरेट एक्शन',
    'What did the company do?':
        'कंपनी ने केह् कीता?',
    'Bonus issue':
        'बोनस इश्यू',
    'Rights issue':
        'राइट्स इश्यू',
    'Demerger':
        'डीमर्जर',
    'Are the shares listed on a stock exchange in India?':
        'केह् शेयर भारत दे कुसै स्टॉक एक्सचेंज पर सूचीबद्ध न?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'सूचीबद्ध: 12 म्हीनें बाद लम्मी मेआद। नेईं तां 24 म्हीनें बाद (धारा 2(101))',
    'Your shares before it':
        'उस थमां पैह्लें तुंदे शेयर',
    'Number of shares you held':
        'तुंदे कोल किन्ने शेयर हे',
    'Before the bonus, rights or demerger':
        'बोनस, राइट्स जां डीमर्जर थमां पैह्लें',
    'What you paid for them, in all':
        'उंदे आस्तै कुल किन्ना चुकाया',
    '₹, with the charges of buying':
        '₹, खरीदने दे खर्चे समेत',
    'Date you bought them':
        'तुसें ओह् कदूं खरीदे',
    'Shares bought on different days: one purchase at a time':
        'बक्ख-बक्ख दिन खरीदे शेयर: इक बारी च इक खरीद',
    'The company’s terms':
        'कंपनी दियां शर्तां',
    'New shares in the ratio':
        'अनुपात च नमें शेयर',
    'The first number: 1 in a 1:2 ratio':
        'पैह्ली संख्या: 1:2 अनुपात च 1',
    'For every this many shares held':
        'हर इन्ने शेयरें पर',
    'The second number: 2 in a 1:2 ratio':
        'दूई संख्या: 1:2 अनुपात च 2',
    'Date of allotment':
        'अलॉटमैंट (allotment) दी तरीक',
    'For rights you sold, the date of the offer':
        'बेचे दे राइट्स आस्तै पेशकश दी तरीक',
    'Did you take the rights shares?':
        'केह् तुसें राइट्स शेयर लैते?',
    'Yes, I paid for them':
        'हां, में उंदे पैसे दित्ते',
    'No, I sold or gave up the right':
        'नेईं, में हक्क बेची दित्ता जां छोड़ी दित्ता',
    'Price paid per rights share':
        'हर राइट्स शेयर पर दित्ता दाम',
    '₹, as in the offer':
        '₹, जि’यां पेशकश च हा',
    'What did the company publish?':
        'कंपनी ने केह् छापेआ?',
    'Net book value and net worth':
        'शुद्ध बही कीमत ते नेटवर्थ',
    'A cost split percentage':
        'लागत बंड दा प्रतिशत',
    'Net book value of the assets transferred':
        'डीमर्जर च गेदी जायदाद दी शुद्ध बही कीमत (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'जि’यां कंपनी ने छापेआ, कुसै बी इकाई च, जि’यां ₹ करोड़',
    'Net worth of the company before the demerger':
        'डीमर्जर थमां पैह्लें कंपनी दी नेटवर्थ',
    'Paid-up capital plus general reserves, in the same unit':
        'चुकता पूंजी ते आम रिजर्व, उस्सै इकाई च',
    'Share of the cost for the new company, in %':
        'नमीं कंपनी दे हिस्से दी लागत, % च',
    'From the company’s note to shareholders':
        'शेयरधारकें आस्तै कंपनी दे नोट थमां',
    'Enter your shares and the company’s terms to see each lot.':
        'हर लॉट दिक्खने आस्तै अपने शेयर ते कंपनी दियां शर्तां भरो।',
    'Your lots':
        'तुंदे लॉट',
    'Short-term or long-term on the sale date':
        'बिक्री दी तरीक पर निक्की जां लम्मी मेआद',
    'Tax on the shares you sell':
        'बेचे दे शेयरें पर टैक्स',
    'Check the dates.':
        'तरीकां जांचो।',
    'Enter the number of shares you held and the date you bought them.':
        'तुंदे कोल किन्ने शेयर हे ते ओह् कदूं खरीदे, भरो।',
    'Enter what you paid for the shares.':
        'शेयरें आस्तै तुसें जेह्ड़ा चुकाया, भरो।',
    'Enter the ratio: new shares for every so many shares held.':
        'अनुपात भरो: हर इन्ने शेयरें पर किन्ने नमें शेयर।',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'इस अनुपात पर तुसेंगी इक बी नमां शेयर नेईं थ्होंदा। अनुपात ते शेयरें दी गिनती जांचो।',
    'Enter the date of the offer.':
        'पेशकश दी तरीक भरो।',
    'Enter the date of allotment.':
        'अलॉटमैंट दी तरीक भरो।',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'अलॉटमैंट दी तरीक शेयर खरीदने दी तरीक थमां पैह्लें ऐ। दोऐ तरीकां जांचो।',
    'Enter the price you paid per rights share.':
        'हर राइट्स शेयर पर दित्ता दाम भरो।',
    'Enter the net book value and the net worth the company published.':
        'कंपनी दी छापी दी शुद्ध बही कीमत ते नेटवर्थ भरो।',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'शुद्ध बही कीमत नेटवर्थ थमां मती ऐ: इस कन्नै नमें शेयरें पर तुंदी पूरी लागत थमां बी मती चली जाग। कंपनी दे अंकड़े जांचो।',
    'Lot':
        'लॉट',
    'Shares':
        'शेयर',
    'Cost per share':
        'फी शेयर लागत',
    'Held from':
        'कोह्ड़ी तरीक थमां',
    'Long-term if sold from':
        'इस तरीक थमां बेचो तां लम्मी मेआद',
    'Original shares':
        'मूल शेयर',
    'Original shares, after the demerger':
        'मूल शेयर, डीमर्जर दे बाद',
    'Bonus shares':
        'बोनस शेयर',
    'Rights shares':
        'राइट्स शेयर',
    'Rights entitlement sold':
        'बेचेआ राइट्स दा हक्क',
    'New company’s shares':
        'नमीं कंपनी दे शेयर',
    'New shares':
        'नमें शेयर',
    'Cost of the bonus shares':
        'बोनस शेयरें दी लागत',
    'Nil (section 90(6)(d))':
        'शून्य (धारा 90(6)(d))',
    'Cost of the rights shares':
        'राइट्स शेयरें दी लागत',
    'Cost of the rights entitlement':
        'राइट्स दे हक्क दी लागत',
    'Nil (section 90(6)(b))':
        'शून्य (धारा 90(6)(b))',
    'New company’s share of the cost':
        'नमीं कंपनी दे हिस्से दी लागत',
    'Left with the original shares':
        'मूल शेयरें कोल बचदी लागत',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'राइट्स दा हक्क 12 म्हीनें दे नियम आस्तै सूचीबद्ध मन्नेआ जंदा ऐ जां नेईं, एह् इत्थें तैह् नेईं। मते हक्क पेशकश दे किश हफ्तें च बिकी जंदे न, जेह्ड़ा दौनें हालतें च निक्की मेआद ऐ।',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'साढ़ी समझ च नमीं कंपनी दे शेयर तुंदी खरीद दी तरीक तां गै रखदे न जेकर ओह् भारती कंपनी होऐ (धारा 2(101))। नेटवर्थ दा मतलब ऐ डीमर्जर थमां ठीक पैह्लें कंपनी दियें किताबें च चुकता शेयर पूंजी ते आम रिजर्व (धारा 73(2)(c))। कंपनी दे छापे दे अंकड़े गै बरतो।',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'शेयर दे टुकड़े छोड़ी दित्ते गेदे न; कंपनियां आमतौर पर उंदे बदले नकद दिंदियां न। अपने डीमैट खाते च शेयरें दी गिनती जांचो।',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 फरवरी 2018 थमां पैह्लें खरीदे दे सूचीबद्ध शेयर, जां उस थमां पैह्लें अलॉट होए दे बोनस शेयर, मती लागत लेई सकदे न: 31 जनवरी 2018 दा दाम (धारा 90(7))। शेयर पूंजीगत लाभ कैलकुलेटर एह् कढदा ऐ।',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 अप्रैल 2001 थमां पैह्लें दे रक्खे दे शेयरें आस्तै तुस लागत दी जगह 1 अप्रैल 2001 दी कीमत लेई सकदे ओ (धारा 90(9)(a))।',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'जानकारी, सलाह् नेईं। असली लागत ते तरीकां कंपनी दी सूचना ते तुंदे कॉन्ट्रैक्ट नोट थमां तैह् होंदियां न। शेयर थ्होना बिक्री नेईं: लागत ते तरीक बेचने बेल्लै कम्म औंदियां न।',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 बोनस शेयर, $4शून्य$5 लागत पर'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 राइट्स शेयर, लागत $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'बेचेआ राइट्स दा हक्क: लागत $1शून्य$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'तुंदी लागत चा $1$2$3 नमीं कंपनी दे शेयरें पर जंदी ऐ'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'तुंदे बोनस शेयर $1 थमां गिने जंदे न, जेह्ड़ी अलॉटमैंट दी तरीक ऐ (धारा 2(101))। मूल शेयर अपनी लागत ते तरीक रखदे न।'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'तुंदे राइट्स शेयर $1 थमां गिने जंदे न, जेह्ड़ी अलॉटमैंट दी तरीक ऐ (धारा 2(101))। मूल शेयर अपनी लागत ते तरीक रखदे न।'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'हक्क दे बदले थ्होआ पूरा दाम, बेचने दा खर्चा घटाइयै, लाभ ऐ। एह् $1 थमां गिनेआ जंदा ऐ, जेह्ड़ी पेशकश दी तरीक ऐ (धारा 2(101))।'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'दोऐ लॉट $1 थमां गिने जंदे न, जदूं तुसें मूल शेयर खरीदे (धारा 2(101))। दौनें दी लागत मिलाइयै तुंदे चुकाए दे $2 बनदी ऐ।'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, सिर्फ पूरे शेयर'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (धारा 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (धारा 73, तालिका: क्रम 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (धारा 73, तालिका: क्रम 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (क्रम 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'कंपनी दा दित्ता प्रतिशत भरो, $1 थमां मता ते $2 तक।'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 शेयर, लागत $2, $3 थमां'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
