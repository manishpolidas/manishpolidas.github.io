"""kok page kok/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='बोनस, राइट्स आनी डीमर्जर खर्च कॅल्क्युलेटर',
    title='बोनस शेअर, राइट्स इश्यू आनी डीमर्जर: खर्च आनी दवरपाची तारीक' + " | " + C.SITE_NAME,
    desc='बोनस इश्यू, राइट्स इश्यू वा डीमर्जरा उपरांत दर एका लॉटाचो खर्च आनी दवरपाची तारीक, 2025 च्या कायद्याच्या कलम 90(6), 73 आनी 2(101) प्रमाण.',
    blurb='बोनस शेअर, राइट्स शेअर वा डीमर्जरांतल्यान शेअर मेळ्ळे? दर एका लॉटाचो खर्च आनी दवरपाची तारीक पळयात.',
    h1='बोनस, राइट्स आनी डीमर्जर खर्च कॅल्क्युलेटर',
    lede='बोनस इश्यू, राइट्स इश्यू वा डीमर्जर तुमचे शेअर वेगवेगळ्या लॉटांनी वांटता, दरेकाचो आपलो खर्च आनी तारीक. तुमचे कडेन आशिल्ले शेअर आनी कंपनीच्यो अटी भरात. दर एका लॉटाचो खर्च, दर शेअराचो खर्च, खंयच्या तारखे सावन मेजतात आनी तो केन्ना दीर्घ मुदतीचो जाता, तें दिसतलें.',
    small='शेअराचे अपूर्णांक सोडटात. दाखयिल्ल्या तारखे सावन 12 म्हयने (वळेरेंतलो) वा 24 म्हयने पुराय जाल्ल्या दुसऱ्या दिसा सावन लॉट दीर्घ मुदतीचो जाता, देखून नेमक्या वर्सुकी दिसा विकप अजून अल्प मुदतीचें. खरे आंकडे तुमच्या कॉन्ट्रॅक्ट नोटीं आनी कंपनीच्या सुचोवण्यांवयल्यान थारतात. ' + SHORT,
    secs=[
        ('दर एका कॉर्पोरेट अॅक्शनाचे नेम', [
            'बोनस शेअरांचो खर्च शून्य आनी ते वांटपाच्या (allotment) तारखे सावन मेजतात (कलम 90(6)(d), पोरणें 55(2)(aa); कलम 2(101)). मूळ शेअर आपलो खर्च आनी तारीक दवरतात. घेतिल्ल्या राइट्स शेअरांचो खर्च म्हळ्यार तुमी भरिल्ले पयशे (कलम 90(6)(c)), आनी ते वांटपाच्या तारखे सावन मेजतात. विकिल्लो वा सोडिल्लो राइट्साचो हक्क शून्य खर्चाचो आनी ऑफराच्या तारखे सावन मेजतात (कलम 90(6)(b)).',
            'डीमर्जरांत नव्या कंपनीच्या शेअरांचो खर्च तुमच्या मूळ खर्चाच्या A × B ÷ C इतलो, उरिल्लो मूळ शेअरां कडेन उरता (कलम 73, कोष्टक: क्रमांक 14 आनी 15, पोरणें 49(2C) आनी (2D)). B म्हळ्यार डीमर्जरांत गेल्ल्या मालमत्तेचें निव्वळ बुक मोल, C म्हळ्यार डीमर्जराच्या आदीं कंपनीची नेटवर्थ: भरिल्लें शेअर भांडवल आनी सर्वसादारण राखीव (कलम 73(2)(c)). नवी कंपनी भारतीय जाल्यार तिचे शेअर मूळ शेअर विकतें घेतिल्ल्या तारखे सावन मेजतात (कलम 2(101)).',
        ]),
        ('अल्प मुदत वा दीर्घ मुदत', [
            'भारतांतल्या स्टॉक एक्सचेंजार वळेरेंतले शेअर 12 म्हयन्यां परस चड दवरल्यार दीर्घ मुदतीचे; वळेरे भायले वा परदेशी शेअर 24 म्हयन्यां परस चड (कलम 2(101), पोरणें 2(42A)). बोनस आनी राइट्स शेअरांची मेजणी वांटपाच्या तारखे सावन वेगळी सुरू जाता, देखून मूळ शेअर दीर्घ मुदतीचे आसले तरी हे अल्प मुदतीचे आसूं येतात.',
            'शेअर मेळप म्हळ्यार विक्री न्हय. आमच्या समजणे प्रमाण कर फकत विकतना लागता, आनी तेन्ना होच खर्च आनी तारीक वापरतात.',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'कॉर्पोरेट अॅक्शन',
    'What did the company do?':
        'कंपनीन कितें केलें?',
    'Bonus issue':
        'बोनस इश्यू',
    'Rights issue':
        'राइट्स इश्यू',
    'Demerger':
        'डीमर्जर',
    'Are the shares listed on a stock exchange in India?':
        'शेअर भारतांतल्या खंयच्याय स्टॉक एक्सचेंजार वळेरेंत आसात?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'वळेरेंतले: 12 म्हयन्यां उपरांत दीर्घ मुदत. नाजाल्यार 24 म्हयन्यां उपरांत (कलम 2(101))',
    'Your shares before it':
        'ताच्या आदले तुमचे शेअर',
    'Number of shares you held':
        'तुमचे कडेन कितले शेअर आशिल्ले',
    'Before the bonus, rights or demerger':
        'बोनस, राइट्स वा डीमर्जराच्या आदीं',
    'What you paid for them, in all':
        'तांचे खातीर एकूण कितले भरले',
    '₹, with the charges of buying':
        '₹, विकतें घेवपाच्या खर्चा सयत',
    'Date you bought them':
        'तुमी ते केन्ना विकतें घेतले',
    'Shares bought on different days: one purchase at a time':
        'वेगवेगळ्या दिसा घेतिल्ले शेअर: एका वेळार एक खरेदी',
    'The company’s terms':
        'कंपनीच्यो अटी',
    'New shares in the ratio':
        'प्रमाणांतले नवे शेअर',
    'The first number: 1 in a 1:2 ratio':
        'पयलो आंकडो: 1:2 प्रमाणांत 1',
    'For every this many shares held':
        'दर इतल्या शेअरां फाटल्यान',
    'The second number: 2 in a 1:2 ratio':
        'दुसरो आंकडो: 1:2 प्रमाणांत 2',
    'Date of allotment':
        'वांटपाची (allotment) तारीक',
    'For rights you sold, the date of the offer':
        'विकिल्ल्या राइट्सा खातीर ऑफराची तारीक',
    'Did you take the rights shares?':
        'तुमी राइट्स शेअर घेतले?',
    'Yes, I paid for them':
        'हय, हांवें तांचे पयशे भरले',
    'No, I sold or gave up the right':
        'ना, हांवें हक्क विकलो वा सोडलो',
    'Price paid per rights share':
        'दर राइट्स शेअराक भरिल्लें मोल',
    '₹, as in the offer':
        '₹, ऑफरांत आशिल्ले भशेन',
    'What did the company publish?':
        'कंपनीन कितें उजवाडाक हाडलें?',
    'Net book value and net worth':
        'निव्वळ बुक मोल आनी नेटवर्थ',
    'A cost split percentage':
        'खर्च वांटपाचो टक्को',
    'Net book value of the assets transferred':
        'डीमर्जरांत गेल्ल्या मालमत्तेचें निव्वळ बुक मोल (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'कंपनीन उजवाडाक हाडलां तशें, खंयच्याय एककांत, देखीक ₹ कोटी',
    'Net worth of the company before the demerger':
        'डीमर्जराच्या आदीं कंपनीची नेटवर्थ',
    'Paid-up capital plus general reserves, in the same unit':
        'भरिल्लें भांडवल आनी सर्वसादारण राखीव, त्याच एककांत',
    'Share of the cost for the new company, in %':
        'नव्या कंपनीच्या वांट्याचो खर्च, % त',
    'From the company’s note to shareholders':
        'शेअरधारकां खातीर कंपनीच्या नोटींतल्यान',
    'Enter your shares and the company’s terms to see each lot.':
        'दर एक लॉट पळोवंक तुमचे शेअर आनी कंपनीच्यो अटी भरात.',
    'Your lots':
        'तुमचे लॉट',
    'Short-term or long-term on the sale date':
        'विक्रेच्या तारखेक अल्प वा दीर्घ मुदत',
    'Tax on the shares you sell':
        'विकिल्ल्या शेअरांचेर कर',
    'Check the dates.':
        'तारखो तपासात.',
    'Enter the number of shares you held and the date you bought them.':
        'तुमचे कडेन कितले शेअर आशिल्ले आनी ते केन्ना घेतले, तें भरात.',
    'Enter what you paid for the shares.':
        'शेअरां खातीर तुमी भरिल्लें तें भरात.',
    'Enter the ratio: new shares for every so many shares held.':
        'प्रमाण भरात: दर इतल्या शेअरां फाटल्यान कितले नवे शेअर.',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'ह्या प्रमाणान तुमकां एकूय नवो शेअर मेळना. प्रमाण आनी शेअरांची संख्या तपासात.',
    'Enter the date of the offer.':
        'ऑफराची तारीक भरात.',
    'Enter the date of allotment.':
        'वांटपाची तारीक भरात.',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'वांटपाची तारीक शेअर विकतें घेतिल्ल्या तारखे आदलीं आसा. दोनूय तारखो तपासात.',
    'Enter the price you paid per rights share.':
        'दर राइट्स शेअराक भरिल्लें मोल भरात.',
    'Enter the net book value and the net worth the company published.':
        'कंपनीन उजवाडाक हाडिल्लें निव्वळ बुक मोल आनी नेटवर्थ भरात.',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'निव्वळ बुक मोल नेटवर्थी परस चड आसा: हाका लागून नव्या शेअरांचेर तुमच्या पुराय खर्चा परसूय चड वतलें. कंपनीचे आंकडे तपासात.',
    'Lot':
        'लॉट',
    'Shares':
        'शेअर',
    'Cost per share':
        'दर शेअराचो खर्च',
    'Held from':
        'खंयच्या तारखे सावन',
    'Long-term if sold from':
        'ह्या तारखे सावन विकल्यार दीर्घ मुदत',
    'Original shares':
        'मूळ शेअर',
    'Original shares, after the demerger':
        'मूळ शेअर, डीमर्जरा उपरांत',
    'Bonus shares':
        'बोनस शेअर',
    'Rights shares':
        'राइट्स शेअर',
    'Rights entitlement sold':
        'विकिल्लो राइट्साचो हक्क',
    'New company’s shares':
        'नव्या कंपनीचे शेअर',
    'New shares':
        'नवे शेअर',
    'Cost of the bonus shares':
        'बोनस शेअरांचो खर्च',
    'Nil (section 90(6)(d))':
        'शून्य (कलम 90(6)(d))',
    'Cost of the rights shares':
        'राइट्स शेअरांचो खर्च',
    'Cost of the rights entitlement':
        'राइट्साच्या हक्काचो खर्च',
    'Nil (section 90(6)(b))':
        'शून्य (कलम 90(6)(b))',
    'New company’s share of the cost':
        'नव्या कंपनीच्या वांट्याचो खर्च',
    'Left with the original shares':
        'मूळ शेअरां कडेन उरिल्लो खर्च',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'राइट्साचो हक्क 12 म्हयन्यांच्या नेमा खातीर वळेरेंतलो मानतात वा ना, तें हांगा थारायिल्लें ना. चडशे हक्क ऑफरा उपरांत थोड्या सप्तकांनी विकतात, जें दोनूय तरेन अल्प मुदतीचें.',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'आमच्या समजणे प्रमाण नव्या कंपनीचे शेअर तुमची खरेदीची तारीक तेन्नाच दवरतात जेन्ना ती भारतीय कंपनी आसता (कलम 2(101)). नेटवर्थ म्हळ्यार डीमर्जराच्या आदीं कंपनीच्या बुकांतलें भरिल्लें शेअर भांडवल आनी सर्वसादारण राखीव (कलम 73(2)(c)). कंपनीन उजवाडाक हाडिल्ले आंकडेच वापरात.',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'शेअराचे अपूर्णांक सोडल्यात; कंपन्यो सादारणपणान तांचे बदला रोख दितात. तुमच्या डीमॅट खात्यांतली शेअरांची संख्या तपासात.',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 फेब्रुवारी 2018 आदीं विकतें घेतिल्ले वळेरेंतले शेअर, वा ताचे आदीं वांटिल्ले बोनस शेअर, चड खर्च घेवंक शकतात: 31 जानेवारी 2018 चें मोल (कलम 90(7)). शेअर भांडवली फायदो कॅल्क्युलेटर तें काडटा.',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 एप्रील 2001 आदीं सावन दवरिल्ल्या शेअरां खातीर तुमी खर्चा बदला 1 एप्रील 2001 चें मोल घेवंक शकतात (कलम 90(9)(a)).',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'ही म्हायती, सल्लो न्हय. खरो खर्च आनी तारखो कंपनीची सुचोवणी आनी तुमच्या कॉन्ट्रॅक्ट नोटींवयल्यान थारतात. शेअर मेळप विक्री न्हय: खर्च आनी तारीक विकतना वापरतात.',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 बोनस शेअर, $4शून्य$5 खर्चान'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 राइट्स शेअर, खर्च $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'विकिल्लो राइट्साचो हक्क: खर्च $1शून्य$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'तुमच्या खर्चांतलो $1$2$3 नव्या कंपनीच्या शेअरां कडेन वता'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'तुमचे बोनस शेअर $1 सावन मेजतात, ही वांटपाची तारीक (कलम 2(101)). मूळ शेअर आपलो खर्च आनी तारीक दवरतात.'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'तुमचे राइट्स शेअर $1 सावन मेजतात, ही वांटपाची तारीक (कलम 2(101)). मूळ शेअर आपलो खर्च आनी तारीक दवरतात.'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'हक्का खातीर मेळिल्लें पुराय मोल, विक्रेचो खर्च वजा करून, फायदो. तो $1 सावन मेजतात, ही ऑफराची तारीक (कलम 2(101)).'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'दोनूय लॉट $1 सावन मेजतात, जेन्ना तुमी मूळ शेअर घेतले (कलम 2(101)). दोगांयचो खर्च मेळून तुमी भरिल्ले $2 जातात.'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, फकत पुराय शेअर'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (कलम 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (कलम 73, कोष्टक: क्रमांक 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (कलम 73, कोष्टक: क्रमांक 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (क्रमांक 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'कंपनीन दिल्लो टक्को भरात, $1 परस चड आनी $2 मेरेन.'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 शेअर, खर्च $2, $3 सावन'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
