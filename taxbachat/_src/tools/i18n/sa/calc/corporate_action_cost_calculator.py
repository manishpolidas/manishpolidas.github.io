"""sa page sa/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='बोनस-राइट्स-विभाजन-व्यय-गणकम्',
    title='बोनस-शेयर, राइट्स-इश्यू, विभाजनं (demerger) च: व्ययः धारणतिथिः च' + " | " + C.SITE_NAME,
    desc='बोनस-इश्यू, राइट्स-इश्यू अथवा विभाजनस्य (demerger) अनन्तरं प्रत्येकस्य समूहस्य व्ययः धारणतिथिः च, 2025 अधिनियमस्य धारा 90(6), 73, 2(101) अनुसारम्।',
    blurb='बोनस-शेयर, राइट्स-शेयर अथवा विभाजनात् शेयर प्राप्तानि? प्रत्येकस्य समूहस्य व्ययं धारणतिथिं च पश्यतु।',
    h1='बोनस-राइट्स-विभाजन-व्यय-गणकम्',
    lede='बोनस-इश्यू, राइट्स-इश्यू अथवा विभाजनं भवतः शेयर-पत्राणि पृथक् समूहेषु (lot) विभजति, प्रत्येकस्य स्वः व्ययः तिथिः च। भवतः समीपे यानि शेयर-पत्राणि आसन्, कम्पन्याः नियमान् च लिखतु। प्रत्येकस्य समूहस्य व्ययः, प्रतिशेयरं व्ययः, कस्याः तिथेः गण्यते, कदा दीर्घकालिकः भवति इति द्रक्ष्यति।',
    small='शेयरस्य भिन्नांशाः त्यज्यन्ते। दर्शितायाः तिथेः 12 मासाः (सूचीबद्धम्) अथवा 24 मासाः पूर्णाः भवन्ति, तस्य परदिनात् समूहः दीर्घकालिकः भवति; अतः ठीकं वार्षिकदिने विक्रयः अद्यापि अल्पकालिकः। वास्तविकाः अङ्काः भवतः कॉन्ट्रैक्ट-नोट् कम्पन्याः सूचना च निश्चिन्वन्ति। ' + SHORT,
    secs=[
        ('प्रत्येकस्य कॉर्पोरेट-कार्यस्य नियमाः', [
            'बोनस-शेयरस्य व्ययः शून्यम्, तानि आवण्टन- (allotment) तिथेः गण्यन्ते (धारा 90(6)(d), पुरातनम् 55(2)(aa); धारा 2(101))। मूलशेयराणि स्वं व्ययं तिथिं च धारयन्ति। गृहीतानां राइट्स-शेयराणां व्ययः भवता दत्तं धनम् (धारा 90(6)(c)), तानि आवण्टनतिथेः गण्यन्ते। विक्रीतस्य त्यक्तस्य वा राइट्स-अधिकारस्य व्ययः शून्यम्, प्रस्तावतिथेः गण्यते (धारा 90(6)(b))।',
            'विभाजने नूतनकम्पन्याः शेयराणां व्ययः भवतः मूलव्ययस्य A × B ÷ C, शेषः मूलशेयराणां पार्श्वे तिष्ठति (धारा 73, सारणी: क्रमः 14, 15, पुरातनम् 49(2C), (2D))। B विभाजने स्थानान्तरितानां सम्पत्तीनां शुद्धं पुस्तकमूल्यम्, C विभाजनात् पूर्वं कम्पन्याः नेटवर्थ: प्रदत्त-शेयरपूँजी सामान्य-आरक्षितनिधिः च (धारा 73(2)(c))। नूतनकम्पनी भारतीया चेत् तस्याः शेयराणि मूलशेयरक्रयतिथेः गण्यन्ते (धारा 2(101))।',
        ]),
        ('अल्पकालिकः दीर्घकालिकः वा', [
            'भारतस्य स्टॉक-एक्सचेंज-मध्ये सूचीबद्धानि शेयराणि 12 मासेभ्यः अधिकं धृतानि चेत् दीर्घकालिकानि; असूचीबद्धानि विदेशीयानि वा 24 मासेभ्यः अधिकम् (धारा 2(101), पुरातनम् 2(42A))। बोनस-राइट्स-शेयराणां गणना आवण्टनतिथेः पृथक् आरभते, अतः मूलशेयराणि दीर्घकालिकानि सन्ति चेदपि एतानि अल्पकालिकानि भवितुम् अर्हन्ति।',
            'शेयरप्राप्तिः विक्रयः न। अस्माकं बोधे करः विक्रयसमये एव भवति, तदा एषः व्ययः तिथिः च उपयुज्येते।',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'कॉर्पोरेट-कार्यम्',
    'What did the company do?':
        'कम्पनी किम् अकरोत्?',
    'Bonus issue':
        'बोनस-इश्यू',
    'Rights issue':
        'राइट्स-इश्यू',
    'Demerger':
        'विभाजनम् (demerger)',
    'Are the shares listed on a stock exchange in India?':
        'किं शेयराणि भारतस्य कस्मिंश्चित् स्टॉक-एक्सचेंज-मध्ये सूचीबद्धानि?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'सूचीबद्धम्: 12 मासानन्तरं दीर्घकालिकम्। अन्यथा 24 मासानन्तरम् (धारा 2(101))',
    'Your shares before it':
        'ततः पूर्वं भवतः शेयराणि',
    'Number of shares you held':
        'भवतः समीपे कति शेयराणि आसन्',
    'Before the bonus, rights or demerger':
        'बोनस-राइट्स-विभाजनात् पूर्वम्',
    'What you paid for them, in all':
        'तेषां कृते आहत्य कियत् दत्तम्',
    '₹, with the charges of buying':
        '₹, क्रयव्ययसहितम्',
    'Date you bought them':
        'भवता तानि कदा क्रीतानि',
    'Shares bought on different days: one purchase at a time':
        'भिन्नदिनेषु क्रीतानि शेयराणि: एकवारम् एकः क्रयः',
    'The company’s terms':
        'कम्पन्याः नियमाः',
    'New shares in the ratio':
        'अनुपाते नूतनशेयराणि',
    'The first number: 1 in a 1:2 ratio':
        'प्रथमः अङ्कः: 1:2 अनुपाते 1',
    'For every this many shares held':
        'प्रति एतावत् शेयराणाम्',
    'The second number: 2 in a 1:2 ratio':
        'द्वितीयः अङ्कः: 1:2 अनुपाते 2',
    'Date of allotment':
        'आवण्टन- (allotment) तिथिः',
    'For rights you sold, the date of the offer':
        'विक्रीतानां राइट्स-अधिकाराणां कृते प्रस्तावतिथिः',
    'Did you take the rights shares?':
        'किं भवता राइट्स-शेयराणि गृहीतानि?',
    'Yes, I paid for them':
        'आम्, मया तेषां धनं दत्तम्',
    'No, I sold or gave up the right':
        'न, मया अधिकारः विक्रीतः त्यक्तः वा',
    'Price paid per rights share':
        'प्रति राइट्स-शेयरं दत्तं मूल्यम्',
    '₹, as in the offer':
        '₹, प्रस्तावे यथा',
    'What did the company publish?':
        'कम्पनी किं प्रकाशितवती?',
    'Net book value and net worth':
        'शुद्धं पुस्तकमूल्यं नेटवर्थ च',
    'A cost split percentage':
        'व्ययविभाजनस्य प्रतिशतम्',
    'Net book value of the assets transferred':
        'विभाजने स्थानान्तरितानां सम्पत्तीनां शुद्धं पुस्तकमूल्यम् (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'कम्पनी यथा प्रकाशितवती, कस्यामपि इकाय्याम्, यथा ₹ कोटिः',
    'Net worth of the company before the demerger':
        'विभाजनात् पूर्वं कम्पन्याः नेटवर्थ',
    'Paid-up capital plus general reserves, in the same unit':
        'प्रदत्तपूँजी सामान्य-आरक्षितनिधिः च, तस्याम् एव इकाय्याम्',
    'Share of the cost for the new company, in %':
        'नूतनकम्पन्याः भागस्य व्ययः, %-मध्ये',
    'From the company’s note to shareholders':
        'शेयरधारकेभ्यः कम्पन्याः टिप्पण्याः',
    'Enter your shares and the company’s terms to see each lot.':
        'प्रत्येकं समूहं द्रष्टुं स्वशेयराणि कम्पन्याः नियमान् च लिखतु।',
    'Your lots':
        'भवतः समूहाः',
    'Short-term or long-term on the sale date':
        'विक्रयतिथौ अल्पकालिकः दीर्घकालिकः वा',
    'Tax on the shares you sell':
        'विक्रीतशेयरेषु करः',
    'Check the dates.':
        'तिथीः परीक्षताम्।',
    'Enter the number of shares you held and the date you bought them.':
        'भवतः समीपे कति शेयराणि आसन्, तानि कदा क्रीतानि इति लिखतु।',
    'Enter what you paid for the shares.':
        'शेयराणां कृते भवता यत् दत्तं तत् लिखतु।',
    'Enter the ratio: new shares for every so many shares held.':
        'अनुपातं लिखतु: प्रति एतावत् शेयराणां कति नूतनशेयराणि।',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'अस्मिन् अनुपाते भवान् एकम् अपि नूतनशेयरं न प्राप्नोति। अनुपातं शेयरसङ्ख्यां च परीक्षताम्।',
    'Enter the date of the offer.':
        'प्रस्तावतिथिं लिखतु।',
    'Enter the date of allotment.':
        'आवण्टनतिथिं लिखतु।',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'आवण्टनतिथिः शेयरक्रयतिथेः पूर्वम् अस्ति। उभे तिथी परीक्षताम्।',
    'Enter the price you paid per rights share.':
        'प्रति राइट्स-शेयरं दत्तं मूल्यं लिखतु।',
    'Enter the net book value and the net worth the company published.':
        'कम्पन्या प्रकाशितं शुद्धं पुस्तकमूल्यं नेटवर्थ च लिखतु।',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'शुद्धं पुस्तकमूल्यं नेटवर्थतः अधिकम्: तेन नूतनशेयरेषु भवतः सम्पूर्णव्ययात् अपि अधिकं गच्छेत्। कम्पन्याः अङ्कान् परीक्षताम्।',
    'Lot':
        'समूहः (lot)',
    'Shares':
        'शेयराणि',
    'Cost per share':
        'प्रतिशेयरं व्ययः',
    'Held from':
        'कस्याः तिथेः',
    'Long-term if sold from':
        'अस्याः तिथेः विक्रये दीर्घकालिकम्',
    'Original shares':
        'मूलशेयराणि',
    'Original shares, after the demerger':
        'मूलशेयराणि, विभाजनानन्तरम्',
    'Bonus shares':
        'बोनस-शेयराणि',
    'Rights shares':
        'राइट्स-शेयराणि',
    'Rights entitlement sold':
        'विक्रीतः राइट्स-अधिकारः',
    'New company’s shares':
        'नूतनकम्पन्याः शेयराणि',
    'New shares':
        'नूतनशेयराणि',
    'Cost of the bonus shares':
        'बोनस-शेयराणां व्ययः',
    'Nil (section 90(6)(d))':
        'शून्यम् (धारा 90(6)(d))',
    'Cost of the rights shares':
        'राइट्स-शेयराणां व्ययः',
    'Cost of the rights entitlement':
        'राइट्स-अधिकारस्य व्ययः',
    'Nil (section 90(6)(b))':
        'शून्यम् (धारा 90(6)(b))',
    'New company’s share of the cost':
        'नूतनकम्पन्याः भागस्य व्ययः',
    'Left with the original shares':
        'मूलशेयराणां पार्श्वे शिष्टः व्ययः',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'राइट्स-अधिकारः 12 मासनियमाय सूचीबद्धः मन्यते न वा इति अत्र न निश्चितम्। अधिकाः अधिकाराः प्रस्तावात् कतिपयसप्ताहेषु विक्रीयन्ते, तत् उभयथा अल्पकालिकम्।',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'अस्माकं बोधे नूतनकम्पन्याः शेयराणि भवतः क्रयतिथिं तदा एव धारयन्ति यदा सा भारतीया कम्पनी (धारा 2(101))। नेटवर्थ नाम विभाजनात् किञ्चित् पूर्वं कम्पन्याः लेखपुस्तकेषु प्रदत्त-शेयरपूँजी सामान्य-आरक्षितनिधिः च (धारा 73(2)(c))। कम्पन्या प्रकाशितान् अङ्कान् एव उपयुङ्क्ताम्।',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'शेयरस्य भिन्नांशाः त्यक्ताः; कम्पन्यः प्रायः तेषां स्थाने नगदं ददति। स्वस्य डीमैट-खाते शेयरसङ्ख्यां परीक्षताम्।',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 फरवरी 2018 तः पूर्वं क्रीतानि सूचीबद्धशेयराणि, ततः पूर्वम् आवण्टितानि बोनस-शेयराणि वा अधिकं व्ययं ग्रहीतुं शक्नुवन्ति: 31 जनवरी 2018 दिनाङ्कस्य मूल्यम् (धारा 90(7))। शेयर-मूलधनलाभ-गणकं तत् गणयति।',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 अप्रैल 2001 तः पूर्वतः धृतानां शेयराणां कृते व्ययस्य स्थाने 1 अप्रैल 2001 दिनाङ्कस्य मूल्यं ग्रहीतुं शक्यते (धारा 90(9)(a))।',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'सूचना, परामर्शः न। वास्तविकं व्ययं तिथीः च कम्पन्याः सूचना भवतः कॉन्ट्रैक्ट-नोट् च निश्चिन्वन्ति। शेयरप्राप्तिः विक्रयः न: व्ययः तिथिः च विक्रयसमये उपयुज्येते।',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 बोनस-शेयराणि, $4शून्य$5-व्ययेन'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 राइट्स-शेयराणि, व्ययः $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'विक्रीतः राइट्स-अधिकारः: व्ययः $1शून्यम्$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'भवतः व्ययात् $1$2$3 नूतनकम्पन्याः शेयरेषु गच्छति'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'भवतः बोनस-शेयराणि $1 तः गण्यन्ते, सा आवण्टनतिथिः (धारा 2(101))। मूलशेयराणि स्वं व्ययं तिथिं च धारयन्ति।'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'भवतः राइट्स-शेयराणि $1 तः गण्यन्ते, सा आवण्टनतिथिः (धारा 2(101))। मूलशेयराणि स्वं व्ययं तिथिं च धारयन्ति।'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'अधिकाराय प्राप्तं सम्पूर्णं मूल्यं, विक्रयव्ययं न्यूनीकृत्य, लाभः। सः $1 तः गण्यते, सा प्रस्तावतिथिः (धारा 2(101))।'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'उभौ समूहौ $1 तः गण्येते, यदा भवता मूलशेयराणि क्रीतानि (धारा 2(101))। उभयोः व्ययः मिलित्वा भवता दत्तं $2।'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, केवलं पूर्णशेयराणि'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (धारा 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (धारा 73, सारणी: क्रमः 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (धारा 73, सारणी: क्रमः 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (क्रमः 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'कम्पन्या दत्तं प्रतिशतं लिखतु, $1 तः अधिकं $2 पर्यन्तं च।'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 शेयराणि, व्ययः $2, $3 तः'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
