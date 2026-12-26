"""hi page hi/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='बोनस, राइट्स और डीमर्जर लागत कैलकुलेटर',
    title='बोनस शेयर, राइट्स इश्यू और डीमर्जर: लागत और होल्डिंग की तारीख़' + " | " + C.SITE_NAME,
    desc='बोनस इश्यू, राइट्स इश्यू या डीमर्जर के बाद हर लॉट की लागत और होल्डिंग की तारीख़, 2025 के अधिनियम की धारा 90(6), 73 और 2(101) के हिसाब से।',
    blurb='बोनस शेयर, राइट्स शेयर या डीमर्जर से शेयर मिले? हर लॉट की लागत और होल्डिंग की तारीख़ देखें।',
    h1='बोनस, राइट्स और डीमर्जर लागत कैलकुलेटर',
    lede='बोनस इश्यू, राइट्स इश्यू या डीमर्जर आपके शेयरों को अलग-अलग लॉट में बाँट देता है, हर एक की अपनी लागत और तारीख़। आपके पास जो शेयर थे और कंपनी की शर्तें डालें। आपको हर लॉट की लागत, प्रति शेयर लागत, किस तारीख़ से गिना जाएगा और कब लंबी अवधि का बनेगा, दिखेगा।',
    small='शेयर के टुकड़े (fraction) छोड़ दिए जाते हैं। कोई लॉट दिखाई गई तारीख़ से 12 महीने (सूचीबद्ध) या 24 महीने पूरे होने के अगले दिन लंबी अवधि का बनता है, इसलिए ठीक सालगिरह पर बेचना अब भी छोटी अवधि है। असली आँकड़े आपके कॉन्ट्रैक्ट नोट और कंपनी की सूचना से तय होते हैं। ' + SHORT,
    secs=[
        ('हर कॉर्पोरेट एक्शन के नियम', [
            'बोनस शेयर की लागत शून्य है और वे आवंटन (allotment) की तारीख़ से गिने जाते हैं (धारा 90(6)(d), पुरानी 55(2)(aa); धारा 2(101))। मूल शेयर अपनी लागत और तारीख़ रखते हैं। लिए गए राइट्स शेयर की लागत वही है जो आपने चुकाई (धारा 90(6)(c)), और वे आवंटन की तारीख़ से गिने जाते हैं। बेचा या छोड़ा गया राइट्स का हक़ (entitlement) शून्य लागत का है और ऑफ़र की तारीख़ से गिना जाता है (धारा 90(6)(b))।',
            'डीमर्जर में नई कंपनी के शेयरों की लागत आपकी मूल लागत का A × B ÷ C है, और बाक़ी मूल शेयरों के पास रहती है (धारा 73, तालिका: क्रम 14 और 15, पुरानी 49(2C) और (2D))। B डीमर्जर में गई संपत्तियों का शुद्ध बही मूल्य (net book value) है और C डीमर्जर से ठीक पहले कंपनी की नेटवर्थ: चुकता शेयर पूँजी और सामान्य रिज़र्व (धारा 73(2)(c))। नई कंपनी भारतीय हो तो उसके शेयर मूल शेयरों की ख़रीद की तारीख़ से गिने जाते हैं (धारा 2(101))।',
        ]),
        ('छोटी अवधि या लंबी अवधि', [
            'भारत के किसी स्टॉक एक्सचेंज पर सूचीबद्ध शेयर 12 महीने से ज़्यादा रखने पर लंबी अवधि के होते हैं; असूचीबद्ध या विदेशी शेयर 24 महीने से ज़्यादा पर (धारा 2(101), पुरानी 2(42A))। बोनस और राइट्स शेयर आवंटन की तारीख़ से अपनी अलग घड़ी शुरू करते हैं, इसलिए आपके मूल शेयर लंबी अवधि के हों तब भी वे छोटी अवधि के हो सकते हैं।',
            'शेयर मिलना बिक्री नहीं है। हमारी समझ में कर तभी बनता है जब आप बेचते हैं, और तब यही लागत और तारीख़ काम आती है।',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'कॉर्पोरेट एक्शन',
    'What did the company do?':
        'कंपनी ने क्या किया?',
    'Bonus issue':
        'बोनस इश्यू',
    'Rights issue':
        'राइट्स इश्यू',
    'Demerger':
        'डीमर्जर',
    'Are the shares listed on a stock exchange in India?':
        'क्या शेयर भारत के किसी स्टॉक एक्सचेंज पर सूचीबद्ध हैं?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'सूचीबद्ध: 12 महीने बाद लंबी अवधि। नहीं तो 24 महीने बाद (धारा 2(101))',
    'Your shares before it':
        'उससे पहले आपके शेयर',
    'Number of shares you held':
        'आपके पास कितने शेयर थे',
    'Before the bonus, rights or demerger':
        'बोनस, राइट्स या डीमर्जर से पहले',
    'What you paid for them, in all':
        'आपने उन पर कुल कितना चुकाया',
    '₹, with the charges of buying':
        '₹, ख़रीदने के ख़र्च समेत',
    'Date you bought them':
        'आपने उन्हें कब ख़रीदा',
    'Shares bought on different days: one purchase at a time':
        'अलग-अलग दिन ख़रीदे शेयर: एक बार में एक ख़रीद',
    'The company’s terms':
        'कंपनी की शर्तें',
    'New shares in the ratio':
        'अनुपात में नए शेयर',
    'The first number: 1 in a 1:2 ratio':
        'पहली संख्या: 1:2 के अनुपात में 1',
    'For every this many shares held':
        'हर इतने शेयरों पर',
    'The second number: 2 in a 1:2 ratio':
        'दूसरी संख्या: 1:2 के अनुपात में 2',
    'Date of allotment':
        'आवंटन (allotment) की तारीख़',
    'For rights you sold, the date of the offer':
        'बेचे गए राइट्स के लिए ऑफ़र की तारीख़',
    'Did you take the rights shares?':
        'क्या आपने राइट्स शेयर लिए?',
    'Yes, I paid for them':
        'हाँ, मैंने उनका पैसा चुकाया',
    'No, I sold or gave up the right':
        'नहीं, मैंने हक़ बेच दिया या छोड़ दिया',
    'Price paid per rights share':
        'हर राइट्स शेयर पर चुकाया दाम',
    '₹, as in the offer':
        '₹, जैसा ऑफ़र में था',
    'What did the company publish?':
        'कंपनी ने क्या प्रकाशित किया?',
    'Net book value and net worth':
        'शुद्ध बही मूल्य और नेटवर्थ',
    'A cost split percentage':
        'लागत बँटवारे का प्रतिशत',
    'Net book value of the assets transferred':
        'डीमर्जर में गई संपत्तियों का शुद्ध बही मूल्य (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'जैसा कंपनी ने प्रकाशित किया, किसी भी इकाई में, जैसे ₹ करोड़',
    'Net worth of the company before the demerger':
        'डीमर्जर से पहले कंपनी की नेटवर्थ',
    'Paid-up capital plus general reserves, in the same unit':
        'चुकता पूँजी और सामान्य रिज़र्व, उसी इकाई में',
    'Share of the cost for the new company, in %':
        'नई कंपनी के हिस्से की लागत, % में',
    'From the company’s note to shareholders':
        'शेयरधारकों के लिए कंपनी के नोट से',
    'Enter your shares and the company’s terms to see each lot.':
        'हर लॉट देखने के लिए अपने शेयर और कंपनी की शर्तें डालें।',
    'Your lots':
        'आपके लॉट',
    'Short-term or long-term on the sale date':
        'बिक्री की तारीख़ पर छोटी या लंबी अवधि',
    'Tax on the shares you sell':
        'बेचे गए शेयरों पर कर',
    'Check the dates.':
        'तारीख़ें जाँचें।',
    'Enter the number of shares you held and the date you bought them.':
        'आपके पास जितने शेयर थे और उन्हें ख़रीदने की तारीख़ डालें।',
    'Enter what you paid for the shares.':
        'शेयरों पर आपने जो चुकाया, वह डालें।',
    'Enter the ratio: new shares for every so many shares held.':
        'अनुपात डालें: हर इतने शेयरों पर कितने नए शेयर।',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'इस अनुपात पर आपको एक भी नया शेयर नहीं मिलता। अनुपात और शेयरों की संख्या जाँचें।',
    'Enter the date of the offer.':
        'ऑफ़र की तारीख़ डालें।',
    'Enter the date of allotment.':
        'आवंटन की तारीख़ डालें।',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'आवंटन की तारीख़ शेयर ख़रीदने की तारीख़ से पहले है। दोनों तारीख़ें जाँचें।',
    'Enter the price you paid per rights share.':
        'हर राइट्स शेयर पर चुकाया दाम डालें।',
    'Enter the net book value and the net worth the company published.':
        'कंपनी का प्रकाशित शुद्ध बही मूल्य और नेटवर्थ डालें।',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'शुद्ध बही मूल्य नेटवर्थ से ज़्यादा है: इससे नए शेयरों पर आपकी पूरी लागत से भी ज़्यादा चली जाएगी। कंपनी के आँकड़े जाँचें।',
    'Lot':
        'लॉट',
    'Shares':
        'शेयर',
    'Cost per share':
        'प्रति शेयर लागत',
    'Held from':
        'किस तारीख़ से',
    'Long-term if sold from':
        'इस तारीख़ से बेचें तो लंबी अवधि',
    'Original shares':
        'मूल शेयर',
    'Original shares, after the demerger':
        'मूल शेयर, डीमर्जर के बाद',
    'Bonus shares':
        'बोनस शेयर',
    'Rights shares':
        'राइट्स शेयर',
    'Rights entitlement sold':
        'बेचा गया राइट्स का हक़',
    'New company’s shares':
        'नई कंपनी के शेयर',
    'New shares':
        'नए शेयर',
    'Cost of the bonus shares':
        'बोनस शेयरों की लागत',
    'Nil (section 90(6)(d))':
        'शून्य (धारा 90(6)(d))',
    'Cost of the rights shares':
        'राइट्स शेयरों की लागत',
    'Cost of the rights entitlement':
        'राइट्स के हक़ की लागत',
    'Nil (section 90(6)(b))':
        'शून्य (धारा 90(6)(b))',
    'New company’s share of the cost':
        'नई कंपनी के हिस्से की लागत',
    'Left with the original shares':
        'मूल शेयरों के पास बची लागत',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'राइट्स का हक़ 12 महीने के नियम के लिए सूचीबद्ध माना जाता है या नहीं, यह यहाँ तय नहीं है। ज़्यादातर हक़ ऑफ़र के कुछ हफ़्तों में बिक जाते हैं, जो दोनों हालत में छोटी अवधि है।',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'हमारी समझ में नई कंपनी के शेयर आपकी ख़रीद की तारीख़ तभी रखते हैं जब वह भारतीय कंपनी हो (धारा 2(101))। नेटवर्थ का मतलब है डीमर्जर से ठीक पहले कंपनी की बही में चुकता शेयर पूँजी और सामान्य रिज़र्व (धारा 73(2)(c))। कंपनी के प्रकाशित आँकड़े ही लें।',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'शेयर के टुकड़े छोड़ दिए गए हैं; कंपनियाँ आम तौर पर उनके बदले नक़द देती हैं। अपने डीमैट खाते में शेयरों की संख्या जाँचें।',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 फ़रवरी 2018 से पहले ख़रीदे गए सूचीबद्ध शेयर, या उससे पहले आवंटित बोनस शेयर, ज़्यादा लागत ले सकते हैं: 31 जनवरी 2018 का दाम (धारा 90(7))। शेयर पूँजीगत लाभ कैलकुलेटर यह निकालता है।',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 अप्रैल 2001 से पहले से रखे शेयरों के लिए आप लागत की जगह 1 अप्रैल 2001 का मूल्य ले सकते हैं (धारा 90(9)(a))।',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'जानकारी, सलाह नहीं। असली लागत और तारीख़ें कंपनी की सूचना और आपके कॉन्ट्रैक्ट नोट से तय होती हैं। शेयर मिलना बिक्री नहीं है: लागत और तारीख़ बेचने के समय काम आती हैं।',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 बोनस शेयर, $4शून्य$5 लागत पर'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 राइट्स शेयर, $4$5$6 की लागत पर'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'बेचा गया राइट्स का हक़: लागत $1शून्य$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'आपकी लागत में से $1$2$3 नई कंपनी के शेयरों पर जाती है'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'आपके बोनस शेयर $1 से गिने जाते हैं, जो आवंटन की तारीख़ है (धारा 2(101))। मूल शेयर अपनी लागत और तारीख़ रखते हैं।'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'आपके राइट्स शेयर $1 से गिने जाते हैं, जो आवंटन की तारीख़ है (धारा 2(101))। मूल शेयर अपनी लागत और तारीख़ रखते हैं।'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'हक़ के बदले मिला पूरा दाम, बेचने का ख़र्च घटाकर, लाभ है। यह $1 से गिना जाता है, जो ऑफ़र की तारीख़ है (धारा 2(101))।'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'दोनों लॉट $1 से गिने जाते हैं, जब आपने मूल शेयर ख़रीदे थे (धारा 2(101))। दोनों की लागत मिलाकर आपके चुकाए $2 के बराबर है।'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, सिर्फ़ पूरे शेयर'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (धारा 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (धारा 73, तालिका: क्रम 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (धारा 73, तालिका: क्रम 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (क्रम 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'कंपनी का दिया प्रतिशत डालें, $1 से ज़्यादा और $2 तक।'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 शेयर, लागत $2, $3 से'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
