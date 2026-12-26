"""mr page mr/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='बोनस, राइट्स आणि डीमर्जर खर्च कॅल्क्युलेटर',
    title='बोनस शेअर, राइट्स इश्यू आणि डीमर्जर: खर्च आणि धारणेची तारीख' + " | " + C.SITE_NAME,
    desc='बोनस इश्यू, राइट्स इश्यू किंवा डीमर्जरनंतर प्रत्येक लॉटचा खर्च आणि धारणेची तारीख, 2025 च्या कायद्याच्या कलम 90(6), 73 आणि 2(101) नुसार.',
    blurb='बोनस शेअर, राइट्स शेअर किंवा डीमर्जरमधून शेअर मिळाले? प्रत्येक लॉटचा खर्च आणि धारणेची तारीख पाहा.',
    h1='बोनस, राइट्स आणि डीमर्जर खर्च कॅल्क्युलेटर',
    lede='बोनस इश्यू, राइट्स इश्यू किंवा डीमर्जर तुमचे शेअर वेगवेगळ्या लॉटमध्ये विभागतो, प्रत्येकाचा स्वतःचा खर्च आणि तारीख. तुमच्याकडे असलेले शेअर आणि कंपनीच्या अटी भरा. प्रत्येक लॉटचा खर्च, प्रति शेअर खर्च, कोणत्या तारखेपासून धरला जातो आणि तो दीर्घ मुदतीचा कधी होतो, हे दिसेल.',
    small='शेअरचे अपूर्णांक सोडले जातात. दाखवलेल्या तारखेपासून 12 महिने (सूचीबद्ध) किंवा 24 महिने पूर्ण झाल्याच्या दुसऱ्या दिवसापासून लॉट दीर्घ मुदतीचा होतो, म्हणून नेमक्या वर्षपूर्तीला विकणे अजूनही अल्प मुदतीचे आहे. खरे आकडे तुमच्या कॉन्ट्रॅक्ट नोट आणि कंपनीच्या सूचनेवरून ठरतात. ' + SHORT,
    secs=[
        ('प्रत्येक कॉर्पोरेट अॅक्शनचे नियम', [
            'बोनस शेअरचा खर्च शून्य असतो आणि ते वाटपाच्या (allotment) तारखेपासून धरले जातात (कलम 90(6)(d), जुने 55(2)(aa); कलम 2(101)). मूळ शेअर त्यांचा खर्च आणि तारीख ठेवतात. घेतलेल्या राइट्स शेअरचा खर्च म्हणजे तुम्ही दिलेली रक्कम (कलम 90(6)(c)), आणि ते वाटपाच्या तारखेपासून धरले जातात. विकलेला किंवा सोडलेला राइट्सचा हक्क शून्य खर्चाचा असतो आणि ऑफरच्या तारखेपासून धरला जातो (कलम 90(6)(b)).',
            'डीमर्जरमध्ये नवीन कंपनीच्या शेअरचा खर्च तुमच्या मूळ खर्चाच्या A × B ÷ C इतका असतो, उरलेला मूळ शेअरकडे राहतो (कलम 73, तक्ता: अनुक्रमांक 14 आणि 15, जुने 49(2C) आणि (2D)). B म्हणजे डीमर्जरमध्ये गेलेल्या मालमत्तेचे निव्वळ पुस्तकी मूल्य, C म्हणजे डीमर्जरच्या आधी कंपनीची नेटवर्थ: भरणा झालेले भागभांडवल आणि सर्वसाधारण राखीव निधी (कलम 73(2)(c)). नवीन कंपनी भारतीय असेल तर तिचे शेअर मूळ शेअर खरेदीच्या तारखेपासून धरले जातात (कलम 2(101)).',
        ]),
        ('अल्प मुदत की दीर्घ मुदत', [
            'भारतातील स्टॉक एक्सचेंजवर सूचीबद्ध शेअर 12 महिन्यांपेक्षा जास्त ठेवल्यास दीर्घ मुदतीचे; असूचीबद्ध किंवा परदेशी शेअर 24 महिन्यांपेक्षा जास्त ठेवल्यास (कलम 2(101), जुने 2(42A)). बोनस आणि राइट्स शेअरचे घड्याळ वाटपाच्या तारखेपासून वेगळे सुरू होते, म्हणून मूळ शेअर दीर्घ मुदतीचे असले तरी हे अल्प मुदतीचे असू शकतात.',
            'शेअर मिळणे म्हणजे विक्री नव्हे. आमच्या समजुतीनुसार कर फक्त विकताना लागतो, आणि तेव्हा हाच खर्च आणि तारीख वापरली जाते.',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'कॉर्पोरेट अॅक्शन',
    'What did the company do?':
        'कंपनीने काय केले?',
    'Bonus issue':
        'बोनस इश्यू',
    'Rights issue':
        'राइट्स इश्यू',
    'Demerger':
        'डीमर्जर',
    'Are the shares listed on a stock exchange in India?':
        'शेअर भारतातील एखाद्या स्टॉक एक्सचेंजवर सूचीबद्ध आहेत का?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'सूचीबद्ध: 12 महिन्यांनंतर दीर्घ मुदत. नाहीतर 24 महिन्यांनंतर (कलम 2(101))',
    'Your shares before it':
        'त्याआधी तुमचे शेअर',
    'Number of shares you held':
        'तुमच्याकडे किती शेअर होते',
    'Before the bonus, rights or demerger':
        'बोनस, राइट्स किंवा डीमर्जरच्या आधी',
    'What you paid for them, in all':
        'त्यांच्यासाठी एकूण किती दिले',
    '₹, with the charges of buying':
        '₹, खरेदीच्या खर्चासह',
    'Date you bought them':
        'तुम्ही ते कधी खरेदी केले',
    'Shares bought on different days: one purchase at a time':
        'वेगवेगळ्या दिवशी घेतलेले शेअर: एका वेळी एक खरेदी',
    'The company’s terms':
        'कंपनीच्या अटी',
    'New shares in the ratio':
        'प्रमाणातील नवीन शेअर',
    'The first number: 1 in a 1:2 ratio':
        'पहिली संख्या: 1:2 प्रमाणात 1',
    'For every this many shares held':
        'प्रत्येक इतक्या शेअरमागे',
    'The second number: 2 in a 1:2 ratio':
        'दुसरी संख्या: 1:2 प्रमाणात 2',
    'Date of allotment':
        'वाटपाची (allotment) तारीख',
    'For rights you sold, the date of the offer':
        'विकलेल्या राइट्ससाठी ऑफरची तारीख',
    'Did you take the rights shares?':
        'तुम्ही राइट्स शेअर घेतले का?',
    'Yes, I paid for them':
        'होय, मी त्यांचे पैसे भरले',
    'No, I sold or gave up the right':
        'नाही, मी हक्क विकला किंवा सोडला',
    'Price paid per rights share':
        'प्रत्येक राइट्स शेअरसाठी दिलेली किंमत',
    '₹, as in the offer':
        '₹, ऑफरमध्ये होती तशी',
    'What did the company publish?':
        'कंपनीने काय जाहीर केले?',
    'Net book value and net worth':
        'निव्वळ पुस्तकी मूल्य आणि नेटवर्थ',
    'A cost split percentage':
        'खर्च विभागणीची टक्केवारी',
    'Net book value of the assets transferred':
        'डीमर्जरमध्ये गेलेल्या मालमत्तेचे निव्वळ पुस्तकी मूल्य (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'कंपनीने जाहीर केले तसे, कोणत्याही एककात, उदा. ₹ कोटी',
    'Net worth of the company before the demerger':
        'डीमर्जरच्या आधी कंपनीची नेटवर्थ',
    'Paid-up capital plus general reserves, in the same unit':
        'भरणा झालेले भांडवल आणि सर्वसाधारण राखीव निधी, त्याच एककात',
    'Share of the cost for the new company, in %':
        'नवीन कंपनीच्या वाट्याचा खर्च, % मध्ये',
    'From the company’s note to shareholders':
        'भागधारकांसाठी कंपनीच्या नोटमधून',
    'Enter your shares and the company’s terms to see each lot.':
        'प्रत्येक लॉट पाहण्यासाठी तुमचे शेअर आणि कंपनीच्या अटी भरा.',
    'Your lots':
        'तुमचे लॉट',
    'Short-term or long-term on the sale date':
        'विक्रीच्या तारखेला अल्प की दीर्घ मुदत',
    'Tax on the shares you sell':
        'विकलेल्या शेअरवरील कर',
    'Check the dates.':
        'तारखा तपासा.',
    'Enter the number of shares you held and the date you bought them.':
        'तुमच्याकडे किती शेअर होते आणि ते कधी खरेदी केले, ते भरा.',
    'Enter what you paid for the shares.':
        'शेअरसाठी तुम्ही दिलेली रक्कम भरा.',
    'Enter the ratio: new shares for every so many shares held.':
        'प्रमाण भरा: प्रत्येक इतक्या शेअरमागे किती नवीन शेअर.',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'या प्रमाणात तुम्हाला एकही नवीन शेअर मिळत नाही. प्रमाण आणि शेअरची संख्या तपासा.',
    'Enter the date of the offer.':
        'ऑफरची तारीख भरा.',
    'Enter the date of allotment.':
        'वाटपाची तारीख भरा.',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'वाटपाची तारीख शेअर खरेदीच्या तारखेच्या आधीची आहे. दोन्ही तारखा तपासा.',
    'Enter the price you paid per rights share.':
        'प्रत्येक राइट्स शेअरसाठी दिलेली किंमत भरा.',
    'Enter the net book value and the net worth the company published.':
        'कंपनीने जाहीर केलेले निव्वळ पुस्तकी मूल्य आणि नेटवर्थ भरा.',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'निव्वळ पुस्तकी मूल्य नेटवर्थपेक्षा जास्त आहे: त्यामुळे नवीन शेअरवर तुमच्या संपूर्ण खर्चापेक्षाही जास्त जाईल. कंपनीचे आकडे तपासा.',
    'Lot':
        'लॉट',
    'Shares':
        'शेअर',
    'Cost per share':
        'प्रति शेअर खर्च',
    'Held from':
        'कोणत्या तारखेपासून',
    'Long-term if sold from':
        'या तारखेपासून विकल्यास दीर्घ मुदत',
    'Original shares':
        'मूळ शेअर',
    'Original shares, after the demerger':
        'मूळ शेअर, डीमर्जरनंतर',
    'Bonus shares':
        'बोनस शेअर',
    'Rights shares':
        'राइट्स शेअर',
    'Rights entitlement sold':
        'विकलेला राइट्सचा हक्क',
    'New company’s shares':
        'नवीन कंपनीचे शेअर',
    'New shares':
        'नवीन शेअर',
    'Cost of the bonus shares':
        'बोनस शेअरचा खर्च',
    'Nil (section 90(6)(d))':
        'शून्य (कलम 90(6)(d))',
    'Cost of the rights shares':
        'राइट्स शेअरचा खर्च',
    'Cost of the rights entitlement':
        'राइट्सच्या हक्काचा खर्च',
    'Nil (section 90(6)(b))':
        'शून्य (कलम 90(6)(b))',
    'New company’s share of the cost':
        'नवीन कंपनीच्या वाट्याचा खर्च',
    'Left with the original shares':
        'मूळ शेअरकडे उरलेला खर्च',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'राइट्सचा हक्क 12 महिन्यांच्या नियमासाठी सूचीबद्ध मानला जातो का, हे इथे ठरवलेले नाही. बहुतेक हक्क ऑफरनंतर काही आठवड्यांत विकले जातात, जे दोन्ही बाबतीत अल्प मुदतीचे आहे.',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'आमच्या समजुतीनुसार नवीन कंपनीचे शेअर तुमची खरेदीची तारीख तेव्हाच ठेवतात जेव्हा ती भारतीय कंपनी असते (कलम 2(101)). नेटवर्थ म्हणजे डीमर्जरच्या आधी कंपनीच्या पुस्तकांतील भरणा झालेले भागभांडवल आणि सर्वसाधारण राखीव निधी (कलम 73(2)(c)). कंपनीने जाहीर केलेले आकडेच वापरा.',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'शेअरचे अपूर्णांक सोडले आहेत; कंपन्या सहसा त्यांच्या बदल्यात रोख देतात. तुमच्या डीमॅट खात्यातील शेअरची संख्या तपासा.',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 फेब्रुवारी 2018 आधी खरेदी केलेले सूचीबद्ध शेअर, किंवा त्याआधी वाटप झालेले बोनस शेअर, जास्त खर्च घेऊ शकतात: 31 जानेवारी 2018 ची किंमत (कलम 90(7)). शेअर भांडवली नफा कॅल्क्युलेटर ते काढतो.',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 एप्रिल 2001 आधीपासून असलेल्या शेअरसाठी खर्चाऐवजी 1 एप्रिल 2001 चे मूल्य घेता येऊ शकते (कलम 90(9)(a)).',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'ही माहिती आहे, सल्ला नाही. खरा खर्च आणि तारखा कंपनीची सूचना आणि तुमच्या कॉन्ट्रॅक्ट नोटवरून ठरतात. शेअर मिळणे विक्री नाही: खर्च आणि तारीख विकताना वापरली जाते.',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 बोनस शेअर, $4शून्य$5 खर्चात'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 राइट्स शेअर, खर्च $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'विकलेला राइट्सचा हक्क: खर्च $1शून्य$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'तुमच्या खर्चापैकी $1$2$3 नवीन कंपनीच्या शेअरकडे जातो'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'तुमचे बोनस शेअर $1 पासून धरले जातात, ही वाटपाची तारीख आहे (कलम 2(101)). मूळ शेअर त्यांचा खर्च आणि तारीख ठेवतात.'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'तुमचे राइट्स शेअर $1 पासून धरले जातात, ही वाटपाची तारीख आहे (कलम 2(101)). मूळ शेअर त्यांचा खर्च आणि तारीख ठेवतात.'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'हक्कासाठी मिळालेली पूर्ण किंमत, विक्रीचा खर्च वजा करून, हा नफा आहे. तो $1 पासून धरला जातो, ही ऑफरची तारीख आहे (कलम 2(101)).'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'दोन्ही लॉट $1 पासून धरले जातात, ज्या दिवशी तुम्ही मूळ शेअर खरेदी केले (कलम 2(101)). दोघांचा खर्च मिळून तुम्ही दिलेले $2 होतात.'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, फक्त पूर्ण शेअर'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (कलम 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (कलम 73, तक्ता: अनुक्रमांक 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (कलम 73, तक्ता: अनुक्रमांक 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (अनुक्रमांक 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'कंपनीने दिलेली टक्केवारी भरा, $1 पेक्षा जास्त आणि $2 पर्यंत.'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 शेअर, खर्च $2, $3 पासून'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
