"""mr page mr/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 चे रिटर्न: मार्ग, फी आणि व्याज',
    title='2026-27 चे रिटर्न चुकले किंवा चुकीचे? मार्ग, फी आणि व्याज' + " | " + C.SITE_NAME,
    desc='2026-27 चे रिटर्न चुकले किंवा चुकीचे आहे? एखाद्या तारखेला पाहा: शेवटची तारीख, विलंबित, सुधारित आणि अद्ययावत रिटर्नची मुदत, लेट फी आणि व्याज.',
    blurb='2026-27 चे रिटर्न भरायचे राहिले किंवा त्यात चूक सापडली? एप्रिल 2027 पासून एखाद्या तारखेला खुले मार्ग: विलंबित, सुधारित किंवा अद्ययावत रिटर्न, फी आणि व्याज.',
    h1='2026-27 चे रिटर्न चुकले किंवा चुकीचे? तुमचे मार्ग, फी आणि व्याज',
    lede='कर वर्ष 2026-27 हे आयकर अधिनियम, 2025 खालील पहिले वर्ष आहे, आणि त्याचे रिटर्न एप्रिल 2027 पासून भरता येईल. तुमचे उत्पन्न कोणत्या प्रकारचे आहे, रिटर्न भरले आहे का, आणि त्यात बदल हवा आहे का ते सांगा. त्या तारखेला खुला मार्ग, त्याची शेवटची तारीख, फी आणि न भरलेल्या करावरील व्याज दिसेल.',
    small='फक्त कर वर्ष 2026-27 आणि नेहमीच्या प्रकरणांसाठी: ज्या वर्षाचे निर्धारण (assessment), झडती किंवा सर्वे चालू आहे ते नाही, आणि ट्रान्सफर प्रायसिंग अहवालाचे प्रकरण नाही. ' + SHORT,
    secs=[
        ('2026-27 चे मार्ग आणि तारखा', [
            'मूळ रिटर्न (कलम 263(1)): 31 जुलै 2027 पर्यंत; ऑडिट नसलेले व्यवसायाचे उत्पन्न असल्यास 31 ऑगस्ट 2027, ऑडिट असल्यास 31 ऑक्टोबर 2027. फी नाही.',
            'विलंबित रिटर्न (कलम 263(4)): 31 डिसेंबर 2027 पर्यंत, म्हणजे कर वर्ष संपल्यापासून नऊ महिन्यांत. लेट फी: एकूण उत्पन्न ₹5 लाख पर्यंत असल्यास ₹1,000, त्याहून जास्त असल्यास ₹5,000 (कलम 428(a)), सोबत न भरलेल्या करावर महिना 1% व्याज (कलम 423).',
            'सुधारित रिटर्न (कलम 263(5), वित्त अधिनियम, 2026 ने बदललेले): 31 मार्च 2028 पर्यंत, म्हणजे कर वर्ष संपल्यापासून बारा महिन्यांत. 31 डिसेंबर 2027 नंतर तीच फी लागते (कलम 428(b)).',
            'अद्ययावत रिटर्न (कलम 263(6)): 31 मार्च 2032 पर्यंत, पुढच्या आर्थिक वर्षाच्या शेवटापासून 48 महिने, कर आणि व्याजाच्या 25% ते 70% जादा करासह.',
        ]),
        ('कसे वापरावे', [
            'तुमच्या उत्पन्नाचा प्रकार निवडा, रिटर्न भरले आहे का आणि त्यात बदल हवा आहे का ते सांगा.',
            'हवे असल्यास एकूण उत्पन्न आणि न भरलेला कर द्या: उत्पन्नावरून फी ठरते, बाकी करावरून व्याज.',
            'तारीख रिकामी ठेवल्यास भारताची आजची तारीख घेतली जाते; 31 मार्च 2027 नंतरची तारीख निवडून तेव्हा काय खुले असेल ते पाहा.',
        ]),
        ('लक्षात ठेवा', [
            '2026-27 चे रिटर्न कर वर्ष संपल्यावरच (31 मार्च 2027) भरता येते. 25 डिसेंबर 2026 पर्यंत पोर्टलवर 2026-27 चे फॉर्म आले नव्हते: भरण्यापूर्वी तारखा आणि फी तिथे तपासा.',
            'या तारखा आणि रकमा अधिनियम आमच्या समजुतीने वाचून दिल्या आहेत. कोणतेही रिटर्न 30 दिवसांत ई-व्हेरिफाय झाले तरच गणले जाते.',
            'हे पान काहीही भरत नाही, विलंब माफीचा निर्णय घेत नाही, आणि 30 नोव्हेंबरची ट्रान्सफर प्रायसिंग प्रकरणे पाहत नाही.',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'तुमचे 2026-27 चे रिटर्न',
    'Your income':
        'तुमचे उत्पन्न',
    'Salary, pension or other income':
        'पगार, पेन्शन किंवा इतर उत्पन्न',
    'Business, no audit':
        'व्यवसाय, ऑडिट नाही',
    'Accounts audited':
        'हिशोबांचे ऑडिट होते',
    'Filed your 2026-27 return?':
        '2026-27 चे रिटर्न भरले आहे का?',
    'Not yet':
        'अजून नाही',
    'If filed: need to change something?':
        'भरले असल्यास: काही बदलायचे आहे का?',
    'Correct a mistake or add income':
        'चूक सुधारायची किंवा उत्पन्न जोडायचे',
    'Fee and interest':
        'फी आणि व्याज',
    'Total income for 2026-27':
        '2026-27 चे एकूण उत्पन्न',
    'Tax unpaid at the due date':
        'शेवटच्या तारखेला न भरलेला कर',
    'Your tax less TDS and advance tax':
        'तुमचा कर, TDS आणि अग्रिम कर वजा करून',
    'Check another date':
        'दुसरी तारीख तपासा',
    'Blank is today; pick a date to plan ahead':
        'रिकामे ठेवल्यास आजची तारीख; पुढचे नियोजन करण्यासाठी तारीख निवडा',
    'Your routes':
        'तुमचे मार्ग',
    'Choose whether you filed your 2026-27 return.':
        'तुम्ही 2026-27 चे रिटर्न भरले आहे का ते निवडा.',
    'Work out the late fee and interest':
        'लेट फी आणि व्याज काढा',
    'Work out the tax on an updated return':
        'अद्ययावत रिटर्नवरील कर काढा',
    '1 day left':
        '1 दिवस उरला',
    'today is the last day':
        'आज शेवटचा दिवस आहे',
    'Every window for 2026-27 has closed.':
        '2026-27 चे सर्व मार्ग बंद झाले आहेत.',
    'Enter the tax unpaid at the due date to see the interest.':
        'व्याज पाहण्यासाठी शेवटच्या तारखेला न भरलेला कर द्या.',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'अद्ययावत रिटर्न फक्त उत्पन्न किंवा कर वाढवू शकते. ज्या चुकीने तुमचा कर कमी झाला असता, ती अशा प्रकारे सुधारता येत नाही.',
    'Route':
        'मार्ग',
    'On this date':
        'या तारखेला',
    'Cost':
        'खर्च',
    'Original return':
        'मूळ रिटर्न',
    'Belated return (not filed)':
        'विलंबित रिटर्न (न भरलेले)',
    'Revised return (filed)':
        'सुधारित रिटर्न (भरलेले)',
    'Updated return':
        'अद्ययावत रिटर्न',
    'No fee':
        'फी नाही',
    'Fee by income':
        'फी उत्पन्नानुसार',
    'Fee by income, plus interest':
        'फी उत्पन्नानुसार, सोबत व्याज',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'यावरून फी $1 की $2 ते ठरते'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 पर्यंतच्या उत्पन्नावर $1 आणि त्याहून जास्त असल्यास $3 (रिटर्न भरणे बंधनकारक नसल्यास फी नाही)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 पर्यंतच्या उत्पन्नावर $1 आणि त्याहून जास्त असल्यास $3'),
    ('^(\\d+) days left$',
     '$1 दिवस उरले'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'काही भरायचे नाही: $1तुमचे रिटर्न तसेच राहील$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 चे सर्व मार्ग बंद झाले आहेत: $1चार्टर्ड अकाउंटंटशी बोला$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'कर वर्ष 2026-27 $1 रोजी संपते: $2तुमचे रिटर्न $3 पर्यंत भरायचे आहे$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'तुमचे रिटर्न $1 पर्यंत भरायचे आहे: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'विलंबित रिटर्न $1 पर्यंत खुले आहे: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'विलंबित रिटर्नची मुदत $1 रोजी संपली: $2अद्ययावत रिटर्न किंवा विलंब माफी$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'तुमचे रिटर्न सुधारा: $1$2 पर्यंत खुले$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'सुधारणेची मुदत $1 रोजी संपली: $2अद्ययावत रिटर्न$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 चे रिटर्न कर वर्ष संपल्यावरच भरता येते, ई-फायलिंग पोर्टलवर त्याचे फॉर्म आल्यावर. $1 पर्यंत भरल्यास लेट फी नाही आणि उशिराचे व्याजही नाही.'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 पर्यंत भरल्यास लेट फी नाही आणि उशिराचे व्याजही नाही.'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'शेवटची तारीख $1 होती. आता भरलेल्या रिटर्नवर $2 लेट फी (कलम 428(a)) लागते, आणि शेवटच्या तारखेला न भरलेल्या करावर प्रत्येक महिन्याला किंवा त्याच्या भागाला $3 व्याज (कलम 423). $4लेट फायलिंग फी कॅल्क्युलेटर$5 पाहा.'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 चे अद्ययावत रिटर्न (कलम 263(6)) $1 पर्यंत खुले आहे. त्यात कर वाढला पाहिजे: ते तुमचा कर कमी किंवा परतावा जास्त करू शकत नाही, आणि वर्षाला एकच असते. $2 पर्यंत भरल्यास कर आणि व्याजाच्या $3 जादा कर लागतो (कलम 267(5)). $4अद्ययावत रिटर्न कॅल्क्युलेटर$5 पाहा.'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'विलंब माफीनंतर रिटर्न: परतावा घ्यायचा असेल किंवा तोटा पुढे न्यायचा असेल, आणि खरी अडचण असेल, तर तुम्ही विलंब माफी (condonation) मागू शकता आणि मंजुरी मिळाल्यावरच रिटर्न भरू शकता. रिटर्न फायलिंग मार्गदर्शकात $1विलंब माफीनंतर फायलिंग$2 पाहा.'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 पर्यंत सुधारल्यास फी नाही; ही कर वर्ष संपल्यानंतर नऊ महिन्यांची तारीख आहे. त्यानंतर फी $2 आहे (कलम 428(b)).'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 नंतर, म्हणजे कर वर्ष संपल्यानंतर नऊ महिन्यांनी, सुधारित रिटर्नवर $2 फी लागते (कलम 428(b)).'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'सुधारित रिटर्न तुम्ही भरलेल्या रिटर्नची जागा घेते: उत्पन्न, वजावटी, TDS क्रेडिट किंवा तपशील. $1सुधारित रिटर्न तपासणी$2 पाहा.'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'एखादी चूक सापडल्यास सुधारित रिटर्न $1 पर्यंत खुले आहे. $2सुधारित रिटर्न तपासणी$3 पाहा.'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'सुधारणेची मुदत $1 रोजी संपली. सुटलेले उत्पन्न सापडल्यास अद्ययावत रिटर्न $2 पर्यंत खुले आहे.'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'अद्ययावत रिटर्नची मुदत $1 पर्यंत होती. त्यानंतरही विभाग पुन्हा निर्धारण करू शकतो.'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'तारीख चुकल्यास विलंबित रिटर्न $1 पर्यंत खुले आहे, $2 लेट फी (कलम 428(a)) आणि न भरलेल्या करावर महिना $3 व्याजासह (कलम 423).'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 बाकी करावर व्याज: $4 पर्यंत $3 महिन्यांचे $2, आणि $6 रोजी भरल्यास $5.'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 पर्यंत खुले (भरलेल्या रिटर्ननंतर कदाचित $2 च्या दुसऱ्या दिवसापासूनच: पोर्टलवर तपासा)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 पर्यंत खुले'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 पासून बंद'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 च्या दुसऱ्या दिवसापासून'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 फी, सोबत व्याज'),
    ('^(₹[\\d,]+) fee$',
     '$1 फी'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 पर्यंत फी नाही'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 ते $2 जादा कर'),
    ('^(\\d+%) more tax$',
     '$1 जादा कर'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 या तारखेला तपासले. कोणतेही रिटर्न $2 दिवसांत ई-व्हेरिफाय करा, नाहीतर ते न भरलेले मानले जाते. ही माहिती आहे, सल्ला नाही: ज्या वर्षाचे निर्धारण चालू आहे, त्यासाठी चार्टर्ड अकाउंटंटला विचारा.'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 च्या रिटर्नसाठी माझे मार्ग: $1'),
]
